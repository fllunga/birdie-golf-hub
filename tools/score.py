import sys, re, subprocess, glob
src, targets, kw = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src).read()
g = lambda k: re.search(k + r'="((?:[^"\\]|\\.)*)"', s).group(1)
title = (re.search(r"full_title=\"((?:[^\"\\\\]|\\\\.)*)\"", s) or re.search(r" title=\"((?:[^\"\\\\]|\\\\.)*)\"", s)).group(1); desc, slug, answer = g("desc"), g("slug"), g("answer")
h1 = g(" title")
body = s.split('body="""')[1].split('"""')[0]
body = re.sub(r"\{\{fig:[^}]+\}\}", "", body)
faqs = re.findall(r'\("([^"]+)","([^"]+)"\)', s)
md = f"# {h1}\n\n{answer.replace('**','')}\n\n{body}\n\n## Frequently asked questions\n\n" + "".join(f"### {q}\n\n{a}\n\n" for q, a in faqs)
open("/tmp/draft.md", "w").write(md)
S = "tools/content_scorer.py"
print("words:", len(re.findall(r"[A-Za-z0-9']+", md)))
subprocess.run(["python3", S, "score", "--targets", targets, "--draft", "/tmp/draft.md", "--slug", f"/{slug}/", "--title", title, "--meta", desc])
