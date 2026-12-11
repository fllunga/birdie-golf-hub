import os, re, json, html, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
import markdown
from content_rules import PAGES
import content_howto, content_gear  # noqa: registers pages
import glob
from photos import figure, P as PHOTOS
RES = {}
for _f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'research', '*.json')):
    try:
        _d = json.load(open(_f)); RES[_d['slug']] = _d
    except Exception as _e:
        print('skipped research file', _f, _e)
CHECKED = 'Dec 8, 2026'

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
DOMAIN = "https://birdiegolfhub.com"
UPDATED = "Dec 8, 2026"
UPDATED_ISO = "2026-12-08"
SITE = "Birdie Golf Hub"
SECTIONS = {"rules": ("Rules & terms", "Scoring, rules and golf language explained in plain English."),
            "how-to": ("How-to", "Your first steps in golf: starting out, swing basics, etiquette and your first round."),
            "gear": ("Gear guides", "Honest buying guides for beginner-friendly clubs, balls, bags, shoes and practice gear.")}
P = {p["id"]: p for p in PAGES}
assert len(P) == 30, len(P)

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)

def esc(s): return html.escape(s, quote=True)
def path_of(p): return f"{p['sec']}/{p['slug']}/index.html"
def url_of(p): return f"/{p['sec']}/{p['slug']}/"
def rel(depth): return "../" * depth

md = markdown.Markdown(extensions=["tables"])
def render_md(t):
    md.reset(); h = md.convert(t.strip())
    h = re.sub(r"<table>", '<div class="scroll"><table>', h).replace("</table>", "</table></div>")
    return h

def inline_md(t):
    t = esc(t)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)

CSS = open(os.path.join(os.path.dirname(__file__), "site.css")).read()
os.makedirs(f"{OUT}/assets"); open(f"{OUT}/assets/site.css", "w").write(CSS)
shutil.copytree(os.path.join(os.path.dirname(__file__), "img"), f"{OUT}/img")
for _b in os.listdir(os.path.join(os.path.dirname(__file__), "brand")):
    shutil.copy(os.path.join(os.path.dirname(__file__), "brand", _b), f"{OUT}/{_b}")
PUBLISHED_ISO = "2026-12-08"
ORG_ID = DOMAIN + "/#organization"
ORG = {"@type": "Organization", "@id": ORG_ID, "name": SITE, "url": DOMAIN + "/", "logo": {"@type": "ImageObject", "url": DOMAIN + "/logo.png", "width": 512, "height": 512}}
ORG_REF = {"@id": ORG_ID}
def crumbs(*items):
    out = []
    for i, (n, u) in enumerate(items, 1):
        li = {"@type": "ListItem", "position": i, "name": n}
        if u: li["item"] = DOMAIN + u
        out.append(li)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": out}
OWNER_NOTES = []
def strip_owner(h, where):
    for m in re.findall(r'<div class="owner"><b>Owner input:</b>(.*?)</div>', h, re.S):
        OWNER_NOTES.append((where, re.sub("<[^>]+>", "", m).strip()))
    return re.sub(r'<div class="owner">.*?</div>\n?', "", h, flags=re.S)

def head(title, desc, depth, canon, ld=None, search=None, full=None):
    t = full or (title if title == SITE else f"{title} | {SITE}")
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in (ld or []))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-THX636DH"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<title>{esc(t)}</title>
<meta name="claude:search" content="{esc(search or ('Birdie Golf Hub page: ' + desc))}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="impact-site-verification" value="807d11de-37ce-4c35-a703-42e83e0f7268">
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMAIN}{canon}">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:title" content="{esc(t)}"><meta property="og:site_name" content="{SITE}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel(depth)}assets/site.css">
{lds}
</head>
<body>
"""

def header(depth, active):
    r = rel(depth)
    nav = [("home", "Home", "index.html"), ("rules", "Rules & terms", "rules/index.html"), ("how-to", "How-to", "how-to/index.html"), ("gear", "Gear guides", "gear/index.html"), ("about", "About", "about/index.html")]
    links = "".join(f'<a href="{r}{h}"{" aria-current=\"page\"" if k == active else ""}>{n}</a>' for k, n, h in nav)
    return f"""<div class="promo">New: the free beginner's scorecard cheat sheet <a href="{r}index.html#lead">Get it free</a></div>
<header class="top"><div class="wrap">
<a class="logo" href="{r}index.html">Birdie Golf <span>Hub</span></a>
<nav class="nav">{links}</nav>
</div></header>
<main>
"""

def footer(depth):
    r = rel(depth)
    return f"""</main>
<div class="disc-band"><b>Affiliate disclosure</b><p>Some links on this site are affiliate links. If you buy through them we may earn a commission, at no extra cost to you. <a href="{r}affiliate-disclosure/index.html">Read more</a></p></div>
<footer class="band foot"><div class="wrap">
<div><div class="lg">Birdie Golf Hub</div><p>Golf explained in plain English, for people just starting out.</p></div>
<div><b>Learn</b><a href="{r}rules/index.html">Rules &amp; terms</a><a href="{r}how-to/index.html">How-to guides</a><a href="{r}rules/golf-terms/index.html">Golf glossary</a></div>
<div><b>Gear</b><a href="{r}gear/index.html">All gear guides</a><a href="{r}gear/best-golf-clubs-for-beginners/index.html">Clubs for beginners</a><a href="{r}gear/best-lightweight-golf-bags/index.html">Lightweight bags</a></div>
<div><b>Site</b><a href="{r}about/index.html">About</a><a href="{r}affiliate-disclosure/index.html">Affiliate disclosure</a><a href="{r}privacy-policy/index.html">Privacy policy</a><a href="{r}contact/index.html">Contact</a></div>
<div class="legal">© 2026 Birdie Golf Hub · Photos from Unsplash, credited on each page · Prototype: ad slots are placeholders.</div>
</div></footer>
<script>{{document.querySelectorAll('form[data-proto]').forEach(f=>f.addEventListener('submit',e=>{{e.preventDefault();const m=f.querySelector('.msg');if(m)m.textContent="Prototype: sign-up isn't connected yet.";}}))}}</script>
</body></html>"""

def card(p, depth, cta=True):
    kind = "Gear guide" if p["type"] == "gear" else SECTIONS[p["sec"]][0]
    return f"""<article class="g">{figure(p['slug'], w=600, cap=False, root=rel(depth))}<span class="k">{esc(kind)}</span><h3><a href="{rel(depth)}{path_of(p)}">{esc(p['title'])}</a></h3><div class="d">{esc(p['desc'][:110].rsplit(' ',1)[0])}…</div>{f'<a class="pill" href="{rel(depth)}{path_of(p)}">Read guide</a>' if cta else ''}</article>"""

def stars(r):
    return f'<span class="stars" style="--r:{r}" role="img" aria-label="{r} out of 5"></span>'

def review_block(p):
    d = RES.get(p["slug"])
    if not d or not d.get("picks"):
        return None
    rows, cards = [], []
    for i, k in enumerate(d["picks"]):
        a = f"pick-{i+1}"
        sc = k.get("our_score")
        price = k.get("price") or "See current price"
        retailer = k.get("retailer") or "the retailer"
        rows.append(f"<tr><td><a href='#{a}'>{esc(k['product'])}</a></td><td>{esc(k['label'])}</td><td>{sc}/5</td><td>{esc(price)}</td></tr>")
        br = k.get("buyer_rating") or {}
        brh = (f'<span>· Buyers rate it {br["stars"]}/5 ({int(br["count"]):,} reviews, <a href="{esc(br.get("url") or k.get("url") or "#")}" rel="nofollow noopener">{esc(br.get("where") or retailer)}</a>)</span>'
               if br.get("stars") and br.get("count") else "")
        quotes = "".join(f'<blockquote>&ldquo;{esc(q["text"])}&rdquo;<cite>&mdash; <a href="{esc(q["url"])}" rel="nofollow noopener">{esc(q["source"])}</a></cite></blockquote>' for q in (k.get("quotes") or [])[:2] if q.get("text") and q.get("url"))
        srcs = ", ".join(f'<a href="{esc(x["url"])}" rel="nofollow noopener">{esc(x["name"])}</a>' for x in (k.get("sources") or []) if x.get("url"))
        btn = f'<a class="pill" href="{esc(k["url"])}" rel="nofollow noopener">Check price at {esc(retailer)}</a>' if k.get("url") else ""
        pro = "".join(f"<li>{esc(x)}</li>" for x in k.get("praise") or [])
        con = "".join(f"<li>{esc(x)}</li>" for x in k.get("complaints") or [])
        cards.append(f"""<article class="rv" id="{a}"><div class="pimg">Product photo from {esc(retailer)} goes here once our affiliate product feed is connected</div><div>
<span class="tag">{esc(k['label'])}</span><h3>{esc(k['product'])}</h3><p class="spec">{esc(k.get('key_specs') or '')}</p>
<div class="score">{stars(sc)}<b>{sc}/5</b><span>Our score</span>{brh}</div>
<p>{esc(k.get('score_reason') or '')}</p>
<div class="pc2"><div><b>What reviewers and buyers like</b><ul class="pro">{pro}</ul></div><div><b>Common complaints</b><ul class="con">{con}</ul></div></div>
{quotes}
<div class="buy"><span class="pr">{esc(price)}</span>{btn}</div>
<div class="src">Price seen at {esc(retailer)} in late 2026; prices change often, so check the current price.{(' Sources: ' + srcs) if srcs else ''}</div></div></article>""")
    return f"""<h2>Our picks at a glance</h2>
<div class="how"><p><b>How we score:</b> each product gets a 1 to 5 score for beginners, based on what expert reviewers and buyers report, value for money, and how serious the common complaints are. We haven't tested these hands-on yet. When we do, we'll add our own notes and photos and say so on this page.</p></div>
<div class="scroll"><table class="cmp"><thead><tr><th>Product</th><th>Best for</th><th>Our score</th><th>Price</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
{''.join(cards)}<div class="ad">Ad slot · in-content 728×90</div>"""

def words(p):
    t = p["answer"] + p["body"] + " ".join(a for q, a in p["faqs"])
    return len(re.findall(r"\w+", t))

# ---------- article / gear pages ----------
for p in PAGES:
    depth = 2
    sec_name = SECTIONS[p["sec"]][0]
    body_html = render_md(p["body"])
    # insert in-content ad after the 2nd H2
    parts = body_html.split("<h2>")
    if len(parts) > 3:
        parts[2] = parts[2] + '<div class="ad">Ad slot · in-content 336×280</div>'
    body_html = "<h2>".join(parts)
    picks = ""
    if p["type"] == "gear":
        picks = review_block(p) or ""
    owner = ""
    if p.get("owner"): OWNER_NOTES.append((url_of(p), p["owner"]))
    elif p["type"] == "gear": OWNER_NOTES.append((url_of(p), "add hands-on notes and your own photos once you've tested products for this guide."))
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in p["faqs"])
    related = "".join(card(P[i], depth, cta=False) for i in p["related"])
    disc = '<div class="disc">We may earn a commission if you buy through links on this page, at no extra cost to you.</div>' if p["type"] == "gear" else ""
    mins = max(2, round(words(p) / 220))
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["desc"], "image": [f"{DOMAIN}/img/{p['slug']}.webp"], "datePublished": PUBLISHED_ISO, "dateModified": UPDATED_ISO, "inLanguage": "en-US", "author": dict(ORG), "publisher": ORG_REF, "mainEntityOfPage": {"@type": "WebPage", "@id": DOMAIN + url_of(p)}, "isPartOf": {"@id": DOMAIN + "/#website"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]},
          crumbs(("Home", "/"), (sec_name, f"/{p['sec']}/"), (p["title"], None))]
    _picks = (RES.get(p["slug"]) or {}).get("picks") or []
    if p["type"] == "gear" and _picks:
        ld.append({"@context": "https://schema.org", "@type": "ItemList", "name": p["title"], "numberOfItems": len(_picks), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": k["product"], "url": f"{DOMAIN}{url_of(p)}#pick-{i+1}"} for i, k in enumerate(_picks)]})
    page_html = head(p["title"], p["desc"], depth, url_of(p), ld, f"{p['title']} on Birdie Golf Hub, a beginner golf website. {p['desc']}") + header(depth, p["sec"]) + f"""
<div class="band"><div class="wrap layout">
<article class="art">
<div class="crumb"><a href="../../index.html">Home</a> › <a href="../index.html">{esc(sec_name)}</a> › {esc(p['title'])}</div>
<h1>{esc(p['title'])}</h1>
<div class="meta"><span>By the Birdie Golf Hub team</span><span>Updated {UPDATED}</span><span>{mins} min read</span></div>
{disc}
<p class="answer">{inline_md(p['answer'])}</p>
{figure(p['slug'], 'ph hero-ph', eager=True, root='../../')}
{picks}
<div class="prose">{body_html}</div>
{owner}
<section class="faq"><h2>Frequently asked questions</h2>{faq_html}</section>
</article>
<aside class="side">
<div class="ad tall">Ad slot · sidebar 300×600</div>
<div class="box"><span class="k">Free download</span><h3>Beginner's scorecard cheat sheet</h3><p>Every scoring term on one printable card.</p><a class="pill" href="../../index.html#lead">Get it free</a></div>
</aside>
</div></div>
<section class="band alt"><div class="wrap"><h2>Keep reading</h2><div class="grid4">{related}</div></div></section>
""" + footer(depth)
    os.makedirs(os.path.dirname(f"{OUT}/{path_of(p)}"), exist_ok=True)
    open(f"{OUT}/{path_of(p)}", "w").write(page_html)

# ---------- section hubs ----------
for sec, (name, blurb) in SECTIONS.items():
    depth = 1
    items = [p for p in PAGES if p["sec"] == sec]
    items.sort(key=lambda p: p["id"])
    cards = "".join(card(p, depth) for p in items)
    hub_ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "description": blurb, "url": f"{DOMAIN}/{sec}/", "isPartOf": {"@id": DOMAIN + "/#website"}, "publisher": ORG_REF,
               "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": DOMAIN + url_of(q), "name": q["title"]} for i, q in enumerate(items)]}},
              crumbs(("Home", "/"), (name, None))]
    h = head(name, blurb, depth, f"/{sec}/", hub_ld, full={"rules": "Golf Rules & Terms for Beginners | Birdie Golf Hub", "how-to": "How to Play Golf: Beginner Guides | Birdie Golf Hub", "gear": "Best Beginner Golf Gear Guides | Birdie Golf Hub"}.get(sec), search=f"Birdie Golf Hub {name} section: a grid of beginner golf guides. {blurb}") + header(depth, sec) + f"""
<div class="band"><div class="wrap">
<div class="crumb"><a href="../index.html">Home</a> › {esc(name)}</div>
<h1>{esc({"rules": "Golf rules & terms for beginners", "how-to": "How to play golf: beginner guides", "gear": "Best beginner golf gear guides"}[sec])}</h1><p class="lead">{esc(blurb)}</p>
<div class="grid4">{cards}</div>
</div></div>""" + footer(depth)
    open(f"{OUT}/{sec}/index.html", "w").write(h)

# ---------- simple pages ----------
SIMPLE = {
 "about": ("About Birdie Golf Hub", "Why Birdie Golf Hub exists, who runs it, and how we research and score golf gear for beginners.", """
<p class="answer">Birdie Golf Hub helps new golfers understand the game and buy the right gear the first time, in plain English.</p>
""" + figure('about', 'ph hero-ph', root='../') + """
<h2>Why I started Birdie Golf Hub</h2>
<div class="story">
<p>My father first took me golfing when I was 11 years old. Those rounds became one of the ways we bonded, and they're a big part of why the game matters so much to me.</p>
<p>Over the years golf has become more than a sport for me. It's a way to connect with people through a shared love of the game.</p>
<p>Golf can feel intimidating when you start: the rules, the language, the gear. I built this site so beginners can get past that quickly and get to the good part, a game you can share with the people who matter to you.</p>
<p class="sig">Founder, Birdie Golf Hub</p>
</div>
<div class="owner"><b>Owner input:</b> check this story reads in your own words. Optional details that build reader trust: where you usually play, how often, and your current handicap.</div>
<h2>How we write our guides</h2>
<ul><li>Every article starts with a short, direct answer.</li><li>Facts are checked against official sources such as the Rules of Golf and the World Handicap System.</li><li>We update pages when rules, prices or products change, and show the date at the top.</li></ul>
<h2>How we research and score gear</h2>
<p>For every gear guide we compare expert reviews and buyer feedback, check current prices at our retail partner, and give each product a 1 to 5 score for beginners. We show what people like and what they complain about, and we link to our sources. When we've tested a product ourselves, we say so on the page. No brand pays to be ranked.</p>
<h2>How we make money</h2>
<p>This site is free to read. We earn from display ads and from affiliate links: if you buy through a link, we may earn a commission at no extra cost to you. <a href="../affiliate-disclosure/index.html">Read our affiliate disclosure</a>.</p>"""),
 "affiliate-disclosure": ("Affiliate disclosure", "How Birdie Golf Hub earns money from affiliate links.", """
<p>Birdie Golf Hub participates in affiliate programs, which means we may earn a commission when you buy a product through links on our site, at no extra cost to you.</p>
<p>We plan to partner with golf retailers such as PGA TOUR Superstore and Global Golf. Until those programs approve us, retailer links on this site are ordinary links that earn us nothing. When that changes, this page will list each program.</p>
<p>Commissions never decide which products we recommend or how we score them. Our scores come from published expert reviews and buyer feedback, and we show the negatives as well as the positives.</p>
<div class="owner"><b>Owner input:</b> list each affiliate program you join here once approved.</div>"""),
 "privacy-policy": ("Privacy policy", "How Birdie Golf Hub collects and uses information, including cookies used for advertising and analytics.", """
<div class="owner"><b>Owner input:</b> this is a starting draft. Have it checked against the laws that apply to you and your readers (for example GDPR, CCPA and POPIA) before launch, and add your contact details.</div>
<h2>Information we collect</h2><p>We collect the email address you give us if you sign up for our newsletter or downloads, and standard analytics data such as pages visited, device type and approximate location.</p>
<h2>Cookies and advertising</h2><p>We use cookies for analytics and advertising. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits. You can opt out of personalized advertising in Google's Ads Settings.</p>
<h2>Affiliate links</h2><p>When you click an affiliate link, the retailer may set a cookie to track the referral. See our <a href="../affiliate-disclosure/index.html">affiliate disclosure</a>.</p>
<h2>Your choices</h2><p>You can unsubscribe from emails at any time and control cookies through your browser settings.</p>
<h2>Contact</h2><p>Questions about this policy: see our <a href="../contact/index.html">contact page</a>.</p>"""),
 "contact": ("Contact", "Get in touch with Birdie Golf Hub.", """
<p>Have a question, a correction or a gear suggestion? We'd love to hear from you.</p>
<div class="owner"><b>Owner input:</b> add your contact email address here (for example hello@birdiegolfhub.com once your domain email is set up).</div>
<form data-proto class="cform"><label for="cname">Name</label><input id="cname" required><label for="cemail">Email</label><input id="cemail" type="email" required><label for="cmsg">Message</label><textarea id="cmsg" rows="5" required></textarea><button class="pill" type="submit">Send message</button><span class="msg" aria-live="polite"></span></form>"""),
}
for slug, (title, desc, body) in SIMPLE.items():
    depth = 1
    os.makedirs(f"{OUT}/{slug}", exist_ok=True)
    body = strip_owner(body, f"/{slug}/")
    ptype = {"about": "AboutPage", "contact": "ContactPage"}.get(slug, "WebPage")
    s_ld = [{"@context": "https://schema.org", "@type": ptype, "name": title, "description": desc, "url": f"{DOMAIN}/{slug}/", "isPartOf": {"@id": DOMAIN + "/#website"}, "publisher": ORG_REF}, crumbs(("Home", "/"), (title, None))]
    h = head(title, desc, depth, f"/{slug}/", s_ld, full=(SITE + ": Our Story" if title.startswith("About") else None), search=f"Birdie Golf Hub {title} page. {desc}") + header(depth, "about" if slug == "about" else "") + f"""
<div class="band"><div class="wrap art simple">
<div class="crumb"><a href="../index.html">Home</a> › {esc(title)}</div>
<h1>{esc(title)}</h1>
<div class="prose">{body}</div>
</div></div>""" + footer(depth)
    open(f"{OUT}/{slug}/index.html", "w").write(h)

# ---------- home ----------
featured = [5, 3, 4, 22, 13, 24, 15, 28]
tabs_data = [{"f": "rules" if p["sec"] == "rules" else ("howto" if p["sec"] == "how-to" else "gear"), "h": card(p, 0)} for p in sorted(PAGES, key=lambda p: featured.index(p["id"]) if p["id"] in featured else 100 + p["id"])]
home_faqs = [(q, a) for i in [13, 14, 12, 9, 4, 3] for q, a in P[i]["faqs"][:1]]
home_faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in home_faqs)
grid = "".join(f'<div data-f="{t["f"]}" {"" if i < 8 else "hidden"}>{t["h"]}</div>' for i, t in enumerate(tabs_data))
ld = [{"@context": "https://schema.org", "@graph": [{"@type": "WebSite", "@id": DOMAIN + "/#website", "name": SITE, "alternateName": "Birdie Golf", "url": DOMAIN + "/", "inLanguage": "en-US", "publisher": ORG_REF}, ORG]}]
home = head(SITE, "New to golf? Plain-English guides to the rules, scoring and swing basics, plus honest, research-led reviews of the best beginner clubs, balls and gear.", 0, "/", ld, "Birdie Golf Hub home page, a beginner golf website with a photo hero, filterable grid of 30 guides, newsletter sign-up band, FAQ accordion and dark footer. Black, white and gold clubhouse look. Also called a golf blog or niche site.", full="Birdie Golf Hub – Golf Rules, Tips & Gear for Beginners") + header(0, "home") + f"""
<div class="hero">
{figure('home', eager=True, root='')}
<div class="in">
<div><h1>Golf made simple for beginners</h1><p>Plain answers to the questions new golfers ask, and honest guides to the gear worth buying first.</p>
<a class="pill light" href="rules/index.html">Start learning</a><a class="pill ghost" href="gear/index.html">Gear guides</a></div>
<div class="stats"><div><b>14 clubs</b><span>max in your bag</span></div><div><b>4+ hours</b><span>for 18 holes</span></div></div>
</div></div>
<div class="band"><div class="wrap">
<h2 class="ttl">Everything a new golfer needs to know</h2>
<div class="tabs" role="tablist" id="tabs"><button role="tab" data-t="all" aria-selected="true">Popular</button><button role="tab" data-t="rules" aria-selected="false">Rules &amp; terms</button><button role="tab" data-t="howto" aria-selected="false">How-to</button><button role="tab" data-t="gear" aria-selected="false">Gear</button></div>
<div class="grid4" id="grid">{grid}</div>
</div></div>
<div class="ad" style="margin:0 max(5vw,16px) 8px">Ad slot · leaderboard 728×90 (responsive on mobile)</div>
<section class="band lead" id="lead"><div class="wrap">
<div><h2>Free beginner's scorecard cheat sheet</h2><p>Every scoring term on one printable card. Keep it in your bag.</p></div>
<form data-proto><input type="email" required placeholder="Your email address" aria-label="Email address"><button type="submit">Send it to me</button><span class="msg" aria-live="polite"></span></form>
</div></section>
<div class="band"><div class="wrap about">
{figure('about', root='')}
<div><span class="badge">Why this site exists</span><h2>Golf brought us together</h2><p>Our founder was 11 when his father first took him golfing. It became how they bonded, and golf has been more than a sport to him ever since: it's a way to connect with people. Birdie Golf Hub exists to help new golfers get to that point faster, without the jargon.</p><a class="pill" href="about/index.html">Read the story</a></div>
</div></div>
<section class="band faq"><div class="wrap"><h2 class="ttl">Frequently asked questions</h2><div style="max-width:900px;margin:24px auto 0">{home_faq_html}</div></div></section>
<script>{{const tabs=[...document.querySelectorAll('#tabs button')],cells=[...document.querySelectorAll('#grid>div')];
tabs.forEach(b=>b.addEventListener('click',()=>{{tabs.forEach(x=>x.setAttribute('aria-selected',x===b));const t=b.dataset.t;cells.forEach((c,i)=>{{c.hidden=t==='all'?i>=8:c.dataset.f!==t}})}}))}}</script>
""" + footer(0)
open(f"{OUT}/index.html", "w").write(home)

# ---------- sitemap + robots ----------
urls = ["/", "/rules/", "/how-to/", "/gear/"] + [url_of(p) for p in PAGES] + [f"/{s}/" for s in SIMPLE]
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{UPDATED_ISO}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

# llms.txt: plain-markdown map of the site for AI assistants and agents (llmstxt.org format)
_sec_names = {"rules": "Rules & terms", "how-to": "How-to guides", "gear": "Gear guides"}
_llms = ["# Birdie Golf Hub", "",
         "> Plain-English golf help for beginners: rules, scoring terms, how-to guides, and research-based gear guides with real products, prices and pros and cons.", "",
         "Gear scores (1 to 5) are based on published expert reviews and buyer feedback, not hands-on testing unless a page says so. Prices were checked in late 2026 at PGA TOUR Superstore and change often.", ""]
for _sec, _name in _sec_names.items():
    _llms.append(f"## {_name}")
    _llms.append("")
    for _p in [p for p in PAGES if p["sec"] == _sec]:
        _llms.append(f"- [{_p['title']}]({DOMAIN}{url_of(_p)}): {_p['desc']}")
    _llms.append("")
_llms += ["## Optional", "", f"- [About Birdie Golf Hub]({DOMAIN}/about/): who runs the site and how gear is researched and scored",
          f"- [Affiliate disclosure]({DOMAIN}/affiliate-disclosure/): how the site makes money", ""]
open(f"{OUT}/llms.txt", "w").write("\n".join(_llms))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "OWNER-NOTES.md"), "w") as _f:
    _f.write("# Owner input still needed\n\nThese notes are kept out of the public site. Each one is something only the owner can add.\n\n" + "".join(f"- **{w}**: {n}\n" for w, n in OWNER_NOTES))
print("built", sum(len(f) for _, _, f in os.walk(OUT)), "files;", sum(words(p) for p in PAGES), "words")
