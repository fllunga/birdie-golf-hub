import sys, json
folder, name = sys.argv[1], sys.argv[2]
raw = sys.stdin.read()
head, grams = raw.split("\n", 1)
d = json.loads(head)
d["grams"] = {k: int(v) for k, v in (x.rsplit(":", 1) for x in grams.strip().split("|") if ":" in x)}
import os; os.makedirs(f"briefs/{folder}", exist_ok=True); json.dump(d, open(f"briefs/{folder}/{name}.json", "w"))
print(d["url"], d["wc"], len(d["grams"]))
