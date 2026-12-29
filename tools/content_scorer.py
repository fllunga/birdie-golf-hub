#!/usr/bin/env python3
"""Content Scorer: our own PageOptimizer-style on-page check.

Two steps:
  build  - read competitor pages (JSON from extract_page.js), work out the word-count
           target and the term targets per zone (title, H1, sub-headings, body).
  score  - judge a draft (Markdown or HTML) against those targets and print a report.

Limits (Owner's rule):
  * The low end of every range is a hard minimum. Below it = FAIL, the page can't ship.
  * The high end is soft: up to 25% over (at least +1 use) passes; beyond that is a
    WARN to trim, and far beyond (over double) is flagged as stuffing. No hard cap.
  * Word count: the target is the minimum; up to 25% over passes, more is a WARN.

Usage:
  python3 content_scorer.py build --keyword "longevity tips" --pages competitors/ --out targets.json
  python3 content_scorer.py score --targets targets.json --draft draft.md [--slug /longevity-tips/]
                                  [--title "..."] [--meta "..."] [--report report.md]
Exit code 0 = pass (no FAIL), 1 = fail.
"""
import argparse, glob, json, math, os, re, sys
from collections import Counter

STOP = set("""a about above after again against all also am an and any are as at be because been
before being below between both but by can could did do does doing down during each few for from
further had has have having he her here hers herself him himself his how i if in into is it its
itself just let me more most my myself no nor not of off on once only or other our ours ourselves
out over own same she should so some such than that the their theirs them themselves then there
these they this those through to too under until up very was we were what when where which while
who whom why will with would you your yours yourself yourselves can't won't isn't aren't don't
doesn't didn't it's you're we're they're i'm that's there's here's what's let's via per etc
may might must shall us one's also yet ever even much many well like get got make made way
http https www com org net html amp nbsp""".split())
# A few verbs/negations make real phrases ("don't smoke", "get moving"): allowed inside phrases,
# never alone, never at the start/end of a phrase except these:
EDGE_OK = {"don't", "get", "make", "one"}

AI_TELLS = ["delve", "in today's fast-paced world", "tapestry", "embark on", "unlock the secret",
            "it's important to note", "it is important to note", "elevate", "seamless", "vibrant",
            "furthermore", "moreover", "in conclusion", "navigate the", "realm", "testament to",
            "game-changer", "paramount", "holistic", "plethora", "in the ever-evolving",
            "whether you're", "look no further", "dive into", "journey toward", "journey towards"]

TOKEN = re.compile(r"[a-z0-9]+(?:['\-][a-z0-9]+)*")


def norm(text):
    t = (text or "").lower().replace("’", "'").replace("‘", "'")
    return re.sub(r"(https?://|www\.)\S+", " ", t)


def tokens(text):
    return TOKEN.findall(norm(text))


def word_count(text):
    return len(tokens(text))


def ngrams(toks, n_max=3):
    out = []
    for n in range(1, n_max + 1):
        for i in range(len(toks) - n + 1):
            g = toks[i:i + n]
            first, last = g[0], g[-1]
            if n == 1:
                if first in STOP or len(first) < 3 or first.isdigit():
                    continue
            else:
                if (first in STOP and first not in EDGE_OK) or (last in STOP and last not in EDGE_OK):
                    continue
                if all(t in STOP or t.isdigit() for t in g):
                    continue
            out.append(" ".join(g))
    return out


def count_term(term, text):
    """Whole-phrase, case-insensitive count on normalised text."""
    pat = r"(?<![a-z0-9'])" + r"[\s\-]+".join(re.escape(t) for t in term.split()) + r"(?![a-z0-9])"
    return len(re.findall(pat, norm(text)))


def pct(vals, p):
    v = sorted(vals)
    if not v:
        return 0
    k = (len(v) - 1) * p
    lo, hi = math.floor(k), math.ceil(k)
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


def zones_of(page):
    return {
        "title": page.get("title", ""),
        "h1": " \n ".join(page.get("h1", []) if isinstance(page.get("h1"), list) else [page.get("h1", "")]),
        "subheadings": " \n ".join(page.get("headings", [])),
        "body": page.get("body", ""),
    }


# ---------------------------------------------------------------- build
def build(args):
    files = sorted(glob.glob(os.path.join(args.pages, "*.json")))
    pages = []
    for f in files:
        with open(f, encoding="utf-8") as fh:
            p = json.load(fh)
        if word_count(p.get("body", "")) >= args.min_words:
            pages.append(p)
        else:
            print(f"skip (too short): {f}", file=sys.stderr)
    n = len(pages)
    if n < 3:
        sys.exit(f"Need at least 3 usable competitor pages, got {n}.")
    kw = norm(args.keyword).strip()
    zs = [zones_of(p) for p in pages]
    wcs = [word_count(z["body"]) for z in zs]
    target_wc = int(round(pct(wcs, 0.5)))

    # candidate terms: appear on enough pages
    df = Counter()
    for z in zs:
        seen = set()
        for text in z.values():
            seen.update(ngrams(tokens(text)))
        df.update(seen)
    min_df = max(2, math.ceil(args.min_share * n))
    cands = [t for t, d in df.items() if d >= min_df]
    for must in [kw] + [w for w in kw.split() if w not in STOP]:
        if must not in cands:
            cands.append(must)

    # body ranges normalised to the target length
    body_counts = {}
    for t in cands:
        body_counts[t] = [count_term(t, z["body"]) * target_wc / max(1, wc) for z, wc in zip(zs, wcs)]
    importance = {t: df[t] * (sum(c) / n) for t, c in body_counts.items()}
    ranked = sorted(cands, key=lambda t: -importance[t])
    # drop a shorter term when a longer phrase containing it has almost the same counts (redundant)
    chosen = []
    for t in ranked:
        if len(chosen) >= args.max_terms:
            break
        if importance[t] <= 0 and t != kw:
            continue
        chosen.append(t)
    if kw not in chosen:
        chosen.insert(0, kw)

    def rng(values):
        return [int(math.floor(pct(values, args.low_pct))), int(math.ceil(pct(values, args.high_pct)))]

    targets = {"keyword": kw, "competitors": [p.get("url", "") for p in pages],
               "word_counts": wcs, "word_count_target": target_wc,
               "zones": {"title": {}, "h1": {}, "subheadings": {}, "body": {}},
               "zone_totals": {}, "importance": {t: round(importance[t], 2) for t in chosen}}
    for t in chosen:
        targets["zones"]["body"][t] = rng(body_counts[t])
        for zname in ("title", "h1", "subheadings"):
            vals = [count_term(t, z[zname]) for z in zs]
            r = rng(vals)
            if r[1] > 0 or zname != "subheadings" or t == kw:
                targets["zones"][zname][t] = r
    # keyword placement minimums (Owner's standing rule): exact keyword at least once in each
    for zname in ("title", "h1", "body"):
        lo, hi = targets["zones"][zname].get(kw, [0, 1])
        targets["zones"][zname][kw] = [max(1, lo), max(1, hi)]
    # trim title/h1 tables to terms that actually show up there
    for zname in ("title", "h1"):
        targets["zones"][zname] = {t: r for t, r in targets["zones"][zname].items() if r[1] > 0}
    for zname in ("title", "h1", "subheadings", "body"):
        terms = list(targets["zones"][zname])
        totals = [sum(count_term(t, z[zname]) for t in terms) for z in zs]
        if zname == "body":
            totals = [v * target_wc / max(1, wc) for v, wc in zip(totals, wcs)]
        targets["zone_totals"][zname] = rng(totals)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(targets, fh, indent=1)
    print(f"Built targets from {n} pages: word count target {target_wc} "
          f"(competitors {sorted(wcs)}), {len(chosen)} body terms -> {args.out}")


# ---------------------------------------------------------------- draft parsing
def parse_draft(path, title=None, meta=None):
    raw = open(path, encoding="utf-8").read()
    d = {"title": title or "", "meta": meta or "", "h1": [], "headings": [], "paragraphs": []}
    if path.lower().endswith((".html", ".htm")):
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(raw, "html.parser")
        if not d["title"] and soup.title:
            d["title"] = soup.title.get_text(" ", strip=True)
        m = soup.find("meta", attrs={"name": "description"})
        if not d["meta"] and m:
            d["meta"] = m.get("content", "")
        main = soup.find("article") or soup.find("main") or soup.body or soup
        for bad in main.find_all(["nav", "header", "footer", "aside", "script", "style", "form"]):
            bad.decompose()
        d["h1"] = [h.get_text(" ", strip=True) for h in main.find_all("h1")]
        d["headings"] = [h.get_text(" ", strip=True) for h in main.find_all(re.compile("^h[2-6]$"))]
        for el in main.find_all(["p", "li", "td", "th", "blockquote", "figcaption", "dd", "dt"]):
            if el.find(["p", "li"]):
                continue
            txt = el.get_text(" ", strip=True)
            if txt:
                d["paragraphs"].append(txt)
    else:
        body = raw
        fm = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        if fm:
            body = raw[fm.end():]
            for line in fm.group(1).splitlines():
                k, _, v = line.partition(":")
                v = v.strip().strip('"').strip("'")
                if k.strip() == "title" and not d["title"]:
                    d["title"] = v
                if k.strip() in ("meta", "description", "meta_description") and not d["meta"]:
                    d["meta"] = v
                if k.strip() == "slug":
                    d["slug"] = v
        for block in re.split(r"\n\s*\n", body):
            for line in block.strip().splitlines():
                s = line.strip()
                if not s:
                    continue
                if re.match(r"^#\s", s):
                    d["h1"].append(s[2:].strip())
                elif re.match(r"^#{2,6}\s", s):
                    d["headings"].append(s.lstrip("#").strip())
                else:
                    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
                    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
                    s = re.sub(r"^[-*+]\s+|^\d+\.\s+|[*_`>|]", " ", s).strip()
                    if s:
                        d["paragraphs"].append(s)
    return d


# ---------------------------------------------------------------- score
def judge(cur, lo, hi):
    soft = max(math.ceil(hi * 1.25), hi + 1)
    if cur < lo:
        return "FAIL", f"add {lo - cur}"
    if cur <= hi:
        return "OK", ""
    if cur <= soft:
        return "OK", "slightly over (fine)"
    if hi > 0 and cur > 2 * hi + 2:
        return "WARN", f"stuffing: trim toward {hi}"
    return "WARN", f"over: trim toward {hi}"


def score(args):
    t = json.load(open(args.targets, encoding="utf-8"))
    d = parse_draft(args.draft, args.title, args.meta)
    slug = args.slug or d.get("slug", "")
    kw = t["keyword"]
    body = "\n".join(d["paragraphs"])
    zones = {"title": d["title"], "h1": "\n".join(d["h1"]),
             "subheadings": "\n".join(d["headings"]), "body": body}
    lines, fails, warns = [], 0, 0

    def add(status, msg):
        nonlocal fails, warns
        fails += status == "FAIL"
        warns += status == "WARN"
        lines.append(f"- **{status}** {msg}")

    # word count
    wc, tgt = word_count(body), t["word_count_target"]
    if wc < tgt:
        add("FAIL", f"Word count {wc} is under the minimum {tgt} (add {tgt - wc}+ words of substance)")
    elif wc <= tgt * 1.25:
        add("OK", f"Word count {wc} (minimum {tgt}, comfortable up to ~{int(tgt * 1.25)})")
    else:
        add("WARN", f"Word count {wc} is over {int(tgt * 1.25)} (minimum {tgt}); fine if every section earns its place")

    # placement rule
    first_para = d["paragraphs"][0] if d["paragraphs"] else ""
    checks = [("title tag", d["title"]), ("H1", zones["h1"]), ("first paragraph", first_para)]
    for name, text in checks:
        add("OK" if count_term(kw, text) else "FAIL",
            f"Keyword \"{kw}\" in {name}")
    if slug:
        add("OK" if "-".join(kw.split()) in slug.lower() else "FAIL", f"Keyword in URL slug ({slug})")
    else:
        add("WARN", "No slug given; pass --slug to check the URL")
    if len(d["h1"]) != 1:
        add("FAIL", f"Page needs exactly one H1 (found {len(d['h1'])})")
    if len(d["title"]) > 60:
        add("WARN", f"Title tag is {len(d['title'])} characters (keep under 60)")
    ml = len(d["meta"])
    if not d["meta"]:
        add("FAIL", "No meta description")
    elif ml > 160:
        add("WARN", f"Meta description {ml} characters: will be cut off (aim 140-160)")
    elif ml < 120:
        add("WARN", f"Meta description {ml} characters: room to sell the click (aim 140-160)")
    else:
        add("OK", f"Meta description {ml} characters")
    if d["meta"] and kw not in norm(d["meta"]):
        add("WARN", "Meta description doesn't contain the keyword")

    # term tables
    weights = {"title": 10, "h1": 10, "subheadings": 15, "body": 60}
    total_score = 5 if wc >= tgt else 5 * wc / max(1, tgt)
    tables = []
    for zname in ("title", "h1", "subheadings", "body"):
        terms = t["zones"][zname]
        if not terms:
            total_score += weights[zname]
            continue
        rows, met = [], 0
        for term, (lo, hi) in sorted(terms.items(), key=lambda kv: -t["importance"].get(kv[0], 0)):
            cur = count_term(term, zones[zname])
            st, note = judge(cur, lo, hi)
            met += st != "FAIL" and "stuffing" not in note
            if st != "OK" or zname != "body" or args.full:
                rows.append(f"| {term} | {cur} | {lo}-{hi} | {st} {note} |")
            fails += st == "FAIL"
            warns += st == "WARN"
        ztot = sum(count_term(term, zones[zname]) for term in terms)
        zlo, zhi = t["zone_totals"][zname]
        zst, znote = judge(ztot, zlo, zhi)
        fails += zst == "FAIL"
        warns += zst == "WARN"
        total_score += weights[zname] * met / len(terms)
        head = (f"\n### {zname.title()}: {met}/{len(terms)} terms meet their minimum; "
                f"total term uses {ztot} (range {zlo}-{zhi}) {zst} {znote}\n")
        tables.append(head + ("| Term | Now | Target | Status |\n|---|---|---|---|\n" + "\n".join(rows)
                              if rows else "All terms in range.") + "\n")

    # human-voice lint
    tells = [(p, count_term(p, body) if " " in p or "'" in p else len(re.findall(r"\b" + re.escape(p), norm(body))))
             for p in AI_TELLS]
    tells = [(p, c) for p, c in tells if c]
    sent = [s for s in re.split(r"(?<=[.!?])\s+", body) if s.strip()]
    lens = [word_count(s) for s in sent]
    if lens:
        mean = sum(lens) / len(lens)
        sd = (sum((x - mean) ** 2 for x in lens) / len(lens)) ** 0.5
    else:
        mean = sd = 0
    voice = [f"- Average sentence {mean:.1f} words, variation (SD) {sd:.1f} "
             f"{'(flat rhythm: mix short and long sentences)' if sd < 6 else '(good variety)'}"]
    long_paras = sum(1 for p in d["paragraphs"] if word_count(p) > 120)
    if long_paras:
        voice.append(f"- {long_paras} paragraph(s) over 120 words: split for mobile")
    if tells:
        voice.append("- AI tells to rewrite: " + ", ".join(f"\"{p}\" x{c}" for p, c in tells))
        warns += 1

    verdict = "PASS" if fails == 0 else "FAIL"
    out = [f"# Content score: {round(total_score)}/100 - {verdict}",
           f"Keyword: **{kw}** | {fails} must-fix, {warns} to review | "
           f"targets from {len(t['competitors'])} competitor pages\n",
           "## Basics"] + lines + ["\n## Terms (shown: anything not OK; --full for all)"] + tables + \
          ["\n## Human voice"] + voice
    report = "\n".join(out)
    if args.report:
        open(args.report, "w", encoding="utf-8").write(report)
    print(report)
    sys.exit(0 if fails == 0 else 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--keyword", required=True)
    b.add_argument("--pages", required=True, help="folder of competitor JSON files")
    b.add_argument("--out", default="targets.json")
    b.add_argument("--max-terms", type=int, default=150)
    b.add_argument("--min-share", type=float, default=0.3, help="share of pages a term must appear on")
    b.add_argument("--min-words", type=int, default=250)
    b.add_argument("--low-pct", type=float, default=0.25)
    b.add_argument("--high-pct", type=float, default=0.8)
    s = sub.add_parser("score")
    s.add_argument("--targets", required=True)
    s.add_argument("--draft", required=True)
    s.add_argument("--slug")
    s.add_argument("--title")
    s.add_argument("--meta")
    s.add_argument("--report")
    s.add_argument("--full", action="store_true")
    a = ap.parse_args()
    build(a) if a.cmd == "build" else score(a)


if __name__ == "__main__":
    main()
