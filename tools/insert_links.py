import re, sys, json
sys.path.insert(0, '.')
import content_rules, content_howto, content_gear
from content_rules import PAGES
from linking import relpath
by = {p['slug']: p for p in PAGES}
FILES = ['content_rules.py', 'content_howto.py', 'content_gear.py']
ins = json.load(open(sys.argv[1]))
srcs = {f: open('./' + f).read() for f in FILES}
for src_slug, heading, text in ins:
    p = by[src_slug]
    text = re.sub(r'\]\(@([a-z0-9-]+)\)', lambda m: f']({relpath(p, by[m.group(1)])})', text)
    f = next(f for f in FILES if f'slug="{src_slug}"' in srcs[f])
    s = srcs[f]
    start = s.index(f'slug="{src_slug}"'); bstart = s.index('body="""', start); bend = s.index('"""', bstart + 8)
    body = s[bstart + 8:bend]
    h = body.index('\n## ' + heading + '\n') if heading else None
    if h is None:
        body = body.rstrip() + '\n\n' + text + '\n'
    else:
        k = h + 4 + len(heading)
        while body[k] == '\n': k += 1
        para = body.find('\n\n', k)
        if para == -1: para = len(body.rstrip())
        body = body[:para] + '\n\n' + text + body[para:]
    srcs[f] = s[:bstart + 8] + body + s[bend:]
for f, s in srcs.items(): open('./' + f, 'w').write(s)
print('inserted', len(ins))
