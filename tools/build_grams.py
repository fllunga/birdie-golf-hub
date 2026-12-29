"""Build content_scorer targets from compact per-page phrase counts (grams) collected in the browser."""
import sys, json, glob, math, os
sys.path.insert(0, os.path.dirname(__file__))
from content_scorer import norm, tokens, ngrams, count_term, pct, STOP
from collections import Counter
kw, folder, out = sys.argv[1], sys.argv[2], sys.argv[3]
pages = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(folder, "*.json")))]
n = len(pages); kw = norm(kw).strip()
wcs = [p["wc"] for p in pages]; target_wc = int(round(pct(wcs, 0.5)))
Z = lambda p: {"title": p["title"], "h1": " \n ".join(p["h1"]), "subheadings": " \n ".join(p["headings"])}
df = Counter()
for p in pages:
    seen = set(p["grams"])
    for t in Z(p).values(): seen.update(ngrams(tokens(t)))
    df.update(seen)
min_df = max(2, math.ceil(0.3 * n))
cands = [t for t, d in df.items() if d >= min_df]
for m in [kw] + [w for w in kw.split() if w not in STOP]:
    if m not in cands: cands.append(m)
body = {t: [p["grams"].get(t, 0) * target_wc / max(1, p["wc"]) for p in pages] for t in cands}
imp = {t: df[t] * (sum(c) / n) for t, c in body.items()}
chosen = [t for t in sorted(cands, key=lambda t: -imp[t]) if imp[t] > 0 or t == kw][:150]
if kw not in chosen: chosen.insert(0, kw)
rng = lambda v: [int(math.floor(pct(v, .25))), int(math.ceil(pct(v, .8)))]
T = {"keyword": kw, "competitors": [p["url"] for p in pages], "word_counts": wcs, "word_count_target": target_wc,
     "zones": {"title": {}, "h1": {}, "subheadings": {}, "body": {}}, "zone_totals": {}, "importance": {t: round(imp[t], 2) for t in chosen}}
for t in chosen:
    T["zones"]["body"][t] = rng(body[t])
    for z in ("title", "h1", "subheadings"):
        r = rng([count_term(t, Z(p)[z]) for p in pages])
        if r[1] > 0 or z != "subheadings" or t == kw: T["zones"][z][t] = r
for z in ("title", "h1", "body"):
    lo, hi = T["zones"][z].get(kw, [0, 1]); T["zones"][z][kw] = [max(1, lo), max(1, hi)]
for z in ("title", "h1"): T["zones"][z] = {t: r for t, r in T["zones"][z].items() if r[1] > 0}
for z in ("title", "h1", "subheadings"):
    terms = list(T["zones"][z]); T["zone_totals"][z] = rng([sum(count_term(t, Z(p)[z]) for t in terms) for p in pages])
terms = list(T["zones"]["body"]); T["zone_totals"]["body"] = rng([sum(p["grams"].get(t, 0) for t in terms) * target_wc / max(1, p["wc"]) for p in pages])
json.dump(T, open(out, "w"), indent=1)
print(f"{n} pages, word count target {target_wc} (competitors {sorted(wcs)}), {len(chosen)} terms")
b = T["zones"]["body"]; print("body:", "; ".join(f"{t} {r[0]}-{r[1]}" for t, r in list(b.items())[:90]))
print("subheadings:", "; ".join(f"{t} {r[0]}-{r[1]}" for t, r in T["zones"]["subheadings"].items() if r[0] > 0))
