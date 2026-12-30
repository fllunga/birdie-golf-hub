"""Internal linking: link the first mention of every topic that has its own page,
and audit incoming in-text links. House rules (niche-site-builder skill):
  - first mention of a topic with its own page is linked, once per page
  - every page gets in-text links from >= MIN_IN other pages; money pages ("best-") >= MIN_IN_MONEY
  - no orphans
"""
import re

# target slug -> pattern for natural anchor text (case-insensitive, whole words)
TERMS = {
    "best-golf-clubs-for-women": r"women's golf clubs|women's clubs|women's sets?|clubs for women|ladies flex|female golfers?|women golfers?",
    "best-golf-simulator-for-home": r"home golf simulators?|golf simulators?|simulators?|indoor golf",
    "how-to-practice-golf-at-home": r"practi[sc]e golf at home|practi[sc]ing golf at home|practi[sc]e at home|practi[sc]ing at home|home practice",
    "how-to-stop-topping-the-golf-ball": r"topping the (?:golf )?ball|topped shots?|top the ball|topping",
    "golf-etiquette-for-beginners": r"golf etiquette|etiquette|unwritten rules",
    "how-to-fix-a-slice": r"slices?|slicing",
    "how-to-hold-a-golf-club": r"golf grip|your grip|grip the club|hold the club|hold a golf club|grip pressure",
    "how-to-swing-a-golf-club": r"golf swing|your swing",
    "golf-handicap": r"handicaps?",
    "what-is-par": r"par(?![-\w])",
    "what-is-a-bogey": r"(?:double )?bogeys?",
    "what-is-a-birdie": r"birdies?(?! Golf)",
    "what-is-an-eagle": r"eagles?",
    "what-is-an-albatross": r"albatross(?:es)?",
    "scratch-golfer": r"scratch golfers?",
    "golf-scramble": r"scrambles?",
    "golf-majors": r"the majors|major championships?|majors",
    "golf-terms": r"golf terms|golf jargon|golf glossary",
    "good-golf-score": r"good (?:golf )?scores?",
    "how-long-does-golf-take": r"pace of play|round of golf takes|how long (?:a round|golf) takes",
    "how-to-start-playing-golf": r"new to golf|start(?:ing)? playing golf|start(?:ing)? golf|take up golf",
    "how-many-clubs-in-a-golf-bag": r"14 clubs",
    "what-to-wear-golfing": r"dress codes?|what to wear",
    "best-golf-clubs-for-beginners": r"beginner golf clubs|beginner sets?|starter sets?|complete sets?",
    "best-golf-clubs-for-seniors": r"senior golfers?|older golfers?",
    "best-driver-for-beginners": r"drivers?",
    "best-golf-balls-for-beginners": r"golf balls",
    "best-golf-balls-for-seniors": r"low-compression balls?|balls for seniors",
    "best-golf-shoes-for-beginners": r"golf shoes|spikeless shoes",
    "best-lightweight-golf-bags": r"stand bags?|carry bags?|lightweight (?:golf )?bags?",
    "best-golf-bags-for-men": r"cart bags?",
    "best-golf-nets": r"golf nets?|hitting nets?|practice nets?|backyard nets?",
    "best-budget-launch-monitors": r"launch monitors?",
}

LINK_RE = re.compile(r"\]\(([^)]+)\)")

def target_of(href, slugs):
    m = re.search(r"([a-z0-9-]+)/index\.html", href)
    return m.group(1) if m and m.group(1) in slugs else None

def relpath(src, dst):
    return f"../{dst['slug']}/index.html" if src["sec"] == dst["sec"] else f"../../{dst['sec']}/{dst['slug']}/index.html"

def _protected_spans(line):
    """spans we must not link inside: existing links, inline code, bold markers kept intact"""
    spans = [m.span() for m in re.finditer(r"\[[^\]]*\]\([^)]*\)", line)]
    spans += [m.span() for m in re.finditer(r"`[^`]*`", line)]
    return spans

def autolink(pages):
    by = {p["slug"]: p for p in pages}
    added = 0
    for p in pages:
        body = p["body"]
        linked = {target_of(h, by) for h in LINK_RE.findall(body)}
        lines = body.split("\n")
        for tgt, pat in TERMS.items():
            if tgt == p["slug"] or tgt not in by or tgt in linked:
                continue
            rx = re.compile(r"(?<![\w-])(" + pat + r")(?![\w])", re.I)
            done = False
            for i, ln in enumerate(lines):
                s = ln.lstrip()
                if not s or s.startswith(("#", "|", "{{", ">")):
                    continue
                prot = _protected_spans(ln)
                for m in rx.finditer(ln):
                    a, b = m.span(1)
                    if any(x <= a < y for x, y in prot):
                        continue
                    # don't link inside a bolded label like **Driver**: (keeps bold intact either way)
                    lines[i] = ln[:a] + f"[{ln[a:b]}]({relpath(p, by[tgt])})" + ln[b:]
                    done = True
                    break
                if done:
                    break
            if done:
                linked.add(tgt); added += 1
        p["body"] = "\n".join(lines)
    return added

def minimums(n):
    """Skill table (niche-site-builder Phase 2): minimums grow with the site."""
    if n > 100:
        return 10, max(20, n // 10)
    if n > 30:
        return 8, 15
    return 5, 8


def audit(pages, min_in=None, min_in_money=None):
    by = {p["slug"]: p for p in pages}
    auto_in, auto_money = minimums(len(pages))
    min_in = min_in or auto_in
    min_in_money = min_in_money or auto_money
    inc = {s: set() for s in by}
    out = {}
    for p in pages:
        t = {target_of(h, by) for h in LINK_RE.findall(p["body"])} - {None, p["slug"]}
        out[p["slug"]] = t
        for x in t:
            inc[x].add(p["slug"])
    problems = []
    for s, srcs in inc.items():
        need = min_in_money if s.startswith("best-") else min_in
        if len(srcs) < need:
            problems.append(f"/{by[s]['sec']}/{s}/ has in-text links from {len(srcs)} pages (minimum {need})")
    return inc, out, problems
