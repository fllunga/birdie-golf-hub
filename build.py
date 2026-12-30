import datetime as _dt
import os, re, json, html, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
import markdown
from content_rules import PAGES
import content_howto, content_gear  # noqa: registers pages
import glob
from photos import figure, P as PHOTOS, abs_src
import linking
# ---------- scheduled publishing: pages dated in the future stay off the site until their day (SAST) ----------
_TODAY = (_dt.datetime.utcnow() + _dt.timedelta(hours=2)).date().isoformat()
_SCHEDULED = {p["slug"] for p in PAGES if p.get("date", "0000") > _TODAY}
if _SCHEDULED:
    PAGES[:] = [p for p in PAGES if p["slug"] not in _SCHEDULED]
    for _p in PAGES:  # unlink mentions of not-yet-published pages, keep the words
        _p["body"] = re.sub(r"\[([^\]]+)\]\([^)]*(?:" + "|".join(map(re.escape, _SCHEDULED)) + r")/index\.html\)", r"\1", _p["body"])
        _p["related"] = [i for i in _p["related"]]
    print("scheduled (not yet live):", ", ".join(sorted(_SCHEDULED)))
# link the first mention of every topic that has its own page (see linking.py)
_AUTO_LINKS = linking.autolink(PAGES)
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
assert len(P) == len(PAGES), len(P)

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)

def esc(s): return html.escape(s, quote=True)

# Title case for <title> and og:title (Owner's rule: SERP titles capitalise every word except short joining words)
_SMALL = {"a","an","the","and","but","or","nor","for","so","yet","as","at","by","in","of","on","to","up","vs","via","per"}
def title_case(t):
    words = t.split(" ")
    out = []
    for i, w in enumerate(words):
        core = w.strip("\"'(“”‘’")
        prev = out[-1] if out else ""
        first = i == 0 or prev.endswith((":", "|", "–", "-", "—", "?", "!"))
        last = i == len(words) - 1 or words[i + 1] in ("|", "–", "—")
        if not core or any(c.isupper() for c in core[1:]) or any(ch.isdigit() for ch in core[:1]):
            out.append(w); continue  # keep acronyms, brand casing (SkyTrak, PGA) and numbers as written
        if core.lower() in _SMALL and not first and not last:
            out.append(w.lower()); continue
        out.append("-".join(p[:1].upper() + p[1:] for p in w.split("-")))
    return " ".join(out)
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
ADS_ENABLED = False  # turn on only once AdSense approves the site
CONTACT_EMAIL = "hello@birdiegolfhub.com"
def ad(cls, label, style=""):
    return f'<div class="{cls}"{style}></div>' if ADS_ENABLED else ""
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

MITGO_TAG = '<meta name="mitgo-verification" content="ffef55d5-0eab-48b3-923d-d1c819a889fc" />\n'  # homepage only
def head(title, desc, depth, canon, ld=None, search=None, full=None, image=None, otype="website"):
    t = full or (title if title == SITE else f"{title} | {SITE}")
    t = title_case(t)
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in (ld or []))
    og_img = (f'<meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="800">'
              f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{image}">') if image else ""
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
{MITGO_TAG if canon == "/" else ""}<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{DOMAIN}{canon}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="48x48" href="/icon-48.png"><link rel="icon" type="image/png" sizes="96x96" href="/icon-96.png"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#111111">
<meta property="og:title" content="{esc(t)}"><meta property="og:site_name" content="{SITE}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="{otype}"><meta property="og:url" content="{DOMAIN}{canon}">{og_img}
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
    return f"""<header class="top"><div class="wrap">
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
<div class="legal">© 2026 Birdie Golf Hub · Photos from Unsplash, credited on each page</div>
</div></footer>
<script type="text/javascript" src="https://s.skimresources.com/js/315005X1803854.skimlinks.js"></script>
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
        if k.get("affiliate_url"):  # approved affiliate link: sponsored, opens in a new tab
            btn = f'<a class="pill" href="{esc(k["affiliate_url"])}" rel="sponsored nofollow noopener" target="_blank">Check price at {esc(retailer)}</a>'
        else:
            btn = f'<a class="pill" href="{esc(k["url"])}" rel="nofollow noopener">Check price at {esc(retailer)}</a>' if k.get("url") else ""
        pro = "".join(f"<li>{esc(x)}</li>" for x in k.get("praise") or [])
        con = "".join(f"<li>{esc(x)}</li>" for x in k.get("complaints") or [])
        cards.append(f"""<article class="rv nopic" id="{a}"><div>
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
{''.join(cards)}""" + ad("ad", "in-content 728x90")

def words(p):
    t = p["answer"] + p["body"] + " ".join(a for q, a in p["faqs"])
    return len(re.findall(r"\w+", t))

# ---------- article / gear pages ----------
for p in PAGES:
    depth = 2
    sec_name = SECTIONS[p["sec"]][0]
    body_html = render_md(p["body"])
    figkeys = re.findall(r"\{\{fig:([a-z0-9-]+)\}\}", p["body"])
    for _k in figkeys:
        body_html = body_html.replace(f"<p>{{{{fig:{_k}}}}}</p>", figure(_k, "ph", root="../../"))
    pdate_iso = p.get("date", UPDATED_ISO)
    pdate_h = _dt.date.fromisoformat(p["date"]).strftime("%b %-d, %Y") if p.get("date") else UPDATED
    # insert in-content ad after the 2nd H2
    parts = body_html.split("<h2>")
    if len(parts) > 3:
        parts[2] = parts[2] + ad("ad", "in-content 336x280")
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
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["desc"], "image": [abs_src(k, DOMAIN) for k in [p["slug"]] + figkeys], "datePublished": p.get("published", PUBLISHED_ISO), "dateModified": pdate_iso, "inLanguage": "en-US", "author": dict(ORG), "publisher": ORG_REF, "mainEntityOfPage": {"@type": "WebPage", "@id": DOMAIN + url_of(p)}, "isPartOf": {"@id": DOMAIN + "/#website"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]},
          crumbs(("Home", "/"), (sec_name, f"/{p['sec']}/"), (p["title"], None))]
    _picks = (RES.get(p["slug"]) or {}).get("picks") or []
    if p["type"] == "gear" and _picks:
        ld.append({"@context": "https://schema.org", "@type": "ItemList", "name": p["title"], "numberOfItems": len(_picks), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": k["product"], "url": f"{DOMAIN}{url_of(p)}#pick-{i+1}"} for i, k in enumerate(_picks)]})
    page_html = head(p["title"], p["desc"], depth, url_of(p), ld, f"{p['title']} on Birdie Golf Hub, a beginner golf website. {p['desc']}", full=p.get("full_title"), image=abs_src(p["slug"], DOMAIN), otype="article") + header(depth, p["sec"]) + f"""
<div class="band"><div class="wrap layout">
<article class="art">
<div class="crumb"><a href="../../index.html">Home</a> › <a href="../index.html">{esc(sec_name)}</a> › {esc(p['title'])}</div>
<h1>{esc(p['title'])}</h1>
<div class="meta"><span>By the Birdie Golf Hub team</span><span>Updated {pdate_h}</span><span>{mins} min read</span></div>
{disc}
<p class="answer">{inline_md(p['answer'])}</p>
{figure(p['slug'], 'ph hero-ph', eager=True, root='../../')}
{picks}
<div class="prose">{body_html}</div>
{owner}
<section class="faq"><h2>Frequently asked questions</h2>{faq_html}</section>
</article>
<aside class="side">
{ad("ad tall", "sidebar 300x600")}
<div class="box"><span class="k">New to golf?</span><h3>Start here</h3><p>The five guides every beginner should read first.</p><ul class="start"><li><a href="../../how-to/how-to-start-playing-golf/index.html">How to start playing golf</a></li><li><a href="../../rules/golf-terms/index.html">Golf terms explained</a></li><li><a href="../../rules/what-is-par/index.html">What is par?</a></li><li><a href="../../how-to/how-to-swing-a-golf-club/index.html">How to swing a golf club</a></li><li><a href="../../gear/best-golf-clubs-for-beginners/index.html">Best golf clubs for beginners</a></li></ul></div>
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
 "affiliate-disclosure": ("Affiliate disclosure", "How Birdie Golf Hub earns money from affiliate links, and how we keep our recommendations independent.", """
<p class="answer">Some links on Birdie Golf Hub are affiliate links. If you click one and buy something, we may earn a small commission at no extra cost to you.</p>
<h2>How affiliate links work</h2>
<p>When a gear guide links to a retailer such as PGA TOUR Superstore or Global Golf, that link may carry a tracking code. If you buy after clicking it, the retailer may pay us a share of the sale. The price you pay is the same either way.</p>
<h2>How we keep recommendations independent</h2>
<ul><li>Commissions never decide which products we include or how we score them.</li><li>Our scores come from published expert reviews, buyer feedback and value for money, and we show the common complaints as well as the praise.</li><li>We say clearly when a score is based on research rather than our own hands-on testing.</li><li>We update prices and picks when products change.</li></ul>
<h2>Display advertising</h2>
<p>We may also show display ads, for example through Google AdSense. Advertisers have no say over what we write. See our <a href="../privacy-policy/index.html">privacy policy</a> for how ads use cookies.</p>
<h2>Questions</h2>
<p>If you have a question about a recommendation or a link, email us at <a href="mailto:""" + CONTACT_EMAIL + """">""" + CONTACT_EMAIL + """</a>.</p>"""),
 "privacy-policy": ("Privacy policy", "How Birdie Golf Hub collects, uses and protects information, including the cookies used for analytics, advertising and affiliate links.", """
<p class="answer">Birdie Golf Hub collects as little personal information as possible. This page explains what we collect, why, who we share it with and the choices you have.</p>
<p><i>Last updated: 11 December 2026</i></p>
<h2>Who we are</h2>
<p>Birdie Golf Hub (birdiegolfhub.com) publishes guides for beginner golfers. For any privacy question, contact us at <a href="mailto:""" + CONTACT_EMAIL + """">""" + CONTACT_EMAIL + """</a>.</p>
<h2>Information we collect</h2>
<ul><li><b>Information you send us.</b> If you email us, we receive your email address and whatever you include in your message.</li><li><b>Usage information.</b> When you visit the site, our analytics tools record things like the pages you view, how long you stay, the site that referred you, your browser and device type, and your approximate location (country or city, based on your IP address).</li><li><b>Technical and security information.</b> Our hosting and security provider, Cloudflare, processes your IP address and request details to deliver the site, keep it fast and protect it from attacks.</li></ul>
<p>We don't ask for, and don't knowingly collect, sensitive information such as payment details or government ID numbers.</p>
<h2>How we use information</h2>
<ul><li>To run, secure and improve the site.</li><li>To understand which guides are useful, so we can write better ones.</li><li>To reply when you contact us.</li><li>To show ads and track affiliate referrals, as described below.</li></ul>
<p>We don't sell your personal information.</p>
<h2>Cookies and similar technologies</h2>
<p><b>Analytics.</b> We use Google Analytics, loaded through Google Tag Manager, to measure how the site is used. Google Analytics sets cookies and processes usage information on our behalf. You can learn how Google uses this data at <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites that use its services</a>, and you can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out browser add-on</a>.</p>
<p><b>Advertising.</b> We may show ads served by Google AdSense and its partners. Third-party vendors, including Google, use cookies to serve ads based on your previous visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits to this site and other sites on the internet. You can opt out of personalised advertising in <a href="https://adssettings.google.com" rel="noopener">Google's Ads Settings</a>, and opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a>.</p>
<p><b>Affiliate links.</b> When you click a link to a retailer, the retailer or its affiliate network may set a cookie to record that you came from our site. See our <a href="../affiliate-disclosure/index.html">affiliate disclosure</a>.</p>
<p>You can block or delete cookies in your browser settings. Some features may not work as well without them.</p>
<h2>Who we share information with</h2>
<p>We share information only with service providers that help us run the site: Cloudflare (hosting and security) and Google (analytics and advertising). They process it under their own privacy policies and data protection terms. We may also disclose information if the law requires it.</p>
<h2>International transfers</h2>
<p>Our service providers may process information in countries other than yours, including the United States. Where required, they use recognised safeguards such as standard contractual clauses.</p>
<h2>How long we keep information</h2>
<p>We keep emails only as long as we need them to deal with your message. Analytics data is kept according to the retention settings in Google Analytics, which we set to the shortest practical period.</p>
<h2>Your rights</h2>
<p>Depending on where you live, including under South Africa's Protection of Personal Information Act (POPIA), the EU and UK GDPR, and US state laws such as the California Consumer Privacy Act, you may have the right to:</p>
<ul><li>ask what personal information we hold about you and get a copy;</li><li>ask us to correct or delete it;</li><li>object to or restrict how we use it, including for personalised advertising;</li><li>withdraw consent where we rely on it;</li><li>complain to your data protection authority (in South Africa, the Information Regulator).</li></ul>
<p>To make a request, email <a href="mailto:""" + CONTACT_EMAIL + """">""" + CONTACT_EMAIL + """</a>. We will reply within 30 days.</p>
<h2>Children</h2>
<p>This site is meant for adults and isn't directed at children under 16. We don't knowingly collect personal information from children. If you believe a child has sent us information, contact us and we will delete it.</p>
<h2>Changes to this policy</h2>
<p>We may update this policy when our tools or the law change. The date at the top shows when it was last updated.</p>"""),
 "contact": ("Contact", "How to contact Birdie Golf Hub with questions, corrections, gear suggestions or partnership enquiries.", """
<p class="answer">The best way to reach us is by email: <a href="mailto:""" + CONTACT_EMAIL + """">""" + CONTACT_EMAIL + """</a>. We usually reply within two working days.</p>
<h2>What to get in touch about</h2>
<ul><li><b>Questions about the game.</b> Stuck on a rule or a term? Ask, and we may turn the answer into a guide.</li><li><b>Corrections.</b> If something on the site is wrong or out of date, tell us the page and we will fix it.</li><li><b>Gear suggestions.</b> Products you think beginners should know about.</li><li><b>Partnerships.</b> Golf brands, retailers, coaches and clubs interested in working together.</li><li><b>Privacy requests.</b> See our <a href="../privacy-policy/index.html">privacy policy</a>.</li></ul>
<p>We don't accept payment for reviews or rankings.</p>"""),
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
{ad("ad", "leaderboard 728x90", ' style="margin:0 max(5vw,16px) 8px"')}
<section class="band lead"><div class="wrap">
<div><h2>New to golf? Start with these three guides</h2><p>Learn how the game works, how to swing, and which clubs to buy first.</p></div>
<div class="startbtns"><a class="pill light" href="how-to/how-to-start-playing-golf/index.html">How to start playing golf</a><a class="pill light" href="rules/golf-terms/index.html">Golf terms explained</a><a class="pill light" href="gear/best-golf-clubs-for-beginners/index.html">Best clubs for beginners</a></div>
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
_LM = {url_of(q): q["date"] for q in PAGES if q.get("date")}
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{_LM.get(u, UPDATED_ISO)}</lastmod></url>\n" for u in urls) + "</urlset>\n")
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
REDIRECTS = {"/gear/best-womens-golf-club-sets/": "/gear/best-golf-clubs-for-women/",
             "/gear/best-home-golf-simulators/": "/gear/best-golf-simulator-for-home/"}
with open(f"{OUT}/_redirects", "w") as _f:
    for _o, _n in REDIRECTS.items():
        _f.write(f"{_o} {_n} 301\n{_o.rstrip('/')} {_n} 301\n{_o}index.html {_n} 301\n")
print("built", sum(len(f) for _, _, f in os.walk(OUT)), "files;", sum(words(p) for p in PAGES), "words")

# ---------- launch-readiness scan: never publish a site that looks unfinished ----------
import glob as _glob, sys as _sys
_BAD = re.compile(r'owner input|\[owner|draft|prototype|placeholder=?"?(?!Your email)|lorem|\btodo\b|\btbd\b|coming soon|before launch|example\.com|ad slot|data-proto|goes here|class="owner"|class="pimg"', re.I)
_problems = []
for _f in _glob.glob(f"{OUT}/**/*.html", recursive=True):
    _t = re.sub(r"<script.*?</script>", "", open(_f).read(), flags=re.S)
    for _m in _BAD.finditer(_t):
        _problems.append(f"{_f[len(OUT):]}: ...{_t[max(0,_m.start()-40):_m.end()+40]}...")
    for _h in re.findall(r'href="([^"#?]+)', _t):
        if _h.startswith(("http", "mailto:")): continue
        _p = (OUT + _h) if _h.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(_f), _h))
        if not os.path.exists(_p): _problems.append(f"{_f[len(OUT):]}: broken link {_h}")
# search-result icon: Google needs a square favicon of at least 48x48px, linked from the home page
from PIL import Image as _Im
_home = open(f"{OUT}/index.html").read()
_ok = False
for _sz, _href in re.findall(r'<link rel="icon"[^>]*sizes="(\d+)x\d+"[^>]*href="([^"]+)"', _home):
    _fp = OUT + _href
    if int(_sz) >= 48 and os.path.exists(_fp) and not _fp.endswith(".ico"):
        _w, _h = _Im.open(_fp).size
        _ok = _ok or (_w == _h and _w >= 48 and _w % 48 == 0)
if not _ok: _problems.append("home page has no square favicon of at least 48x48px (Google shows no site icon without one)")
if not os.path.exists(f"{OUT}/favicon.ico"): _problems.append("missing /favicon.ico")
if _problems:
    print("LAUNCH-READINESS SCAN FAILED, do not publish:\n" + "\n".join(_problems[:50])); _sys.exit(1)
# Minimums grow with the site (skill table: 5 / 8 up to 30 pages, 8 / 15 at 30-100, 10 / 20 beyond).
# Every page must meet them or the build stops publishing. The only exceptions are the two guides
# that were already written and scheduled on 30 Dec 2026 (Owner: "leave these next two posts");
# they must still meet the 5 / 8 floor. Every guide after them must meet the full minimum: when a
# new guide goes live, add genuine in-text links to it from enough existing pages in the same push.
LINK_EXEMPT = {"how-to-practice-golf-at-home", "golf-etiquette-for-beginners"}
_tin, _tmoney = linking.minimums(len(PAGES))
_inc, _out, _all_problems = linking.audit(PAGES)
_, _, _floor_problems = linking.audit(PAGES, 5, 8)
_link_problems = [x for x in _all_problems if not any(f"/{s}/" in x for s in LINK_EXEMPT)] + \
                 [x for x in _floor_problems if any(f"/{s}/" in x for s in LINK_EXEMPT)]
if _link_problems:
    print(f"INTERNAL LINK AUDIT FAILED (minimum in-text links per page for a {len(PAGES)}-page site: {_tin} / money {_tmoney}):")
    for _x in _link_problems: print("  -", _x)
    _sys.exit(1)
print(f"internal link audit: clean ({_AUTO_LINKS} first-mention links added; every page has in-text links from >= {_tin} pages, money pages >= {_tmoney})")
print("launch-readiness scan: clean")
