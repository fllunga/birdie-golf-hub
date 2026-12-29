# UX Director approved photo set (Unsplash), Dec 8, 2026. Files live in img/ (self-hosted WebP, 1200px + 600px thumbs).
# key -> (unsplash id, image base, alt text, photographer, username, dominant colour)
P = {
 "home":   ("EGQ0m5QyNu8","photo-1742498626081-a64f9677f468","Misty morning light over a tree-lined golf course","Keith Tanner","keithtanman","#26260c"),
 "about":  ("9C_W8jfUhTw","photo-1629928515074-0a76b71e9954","Two golfers walking together down a fairway","Willdwind / William Martret","willdwind","#0c260c"),
 "rules":  ("Nt3vkTSlVHk","photo-1634140144664-f84083f1090a","Red flag on a green at a championship course","Brandon Williams","webpixum","#5a7a4a"),
 "how-to": ("SsIIw_MET0E","photo-1535131749006-b7f58c99034b","Golfer swinging a driver","Courtney Cook","courtneymcook","#7a7a8c"),
 "gear":   ("eJvf528gelw","photo-1701428180979-67cf3a5c6ad1","Golfer mid-swing on a green fairway","Benny Hassum","bennyhassum","#6a7a5a"),
 "golf-terms":        ("rxwsWtNQDuI","photo-1757874905852-ea4596dd221a","Golfers on a green surrounded by bunkers and rough","Ryan Klaus","ryankphoto","#26260c"),
 "golf-handicap":     ("tNx0kmwentE","photo-1627934121549-4796fce583f5","Golfer lining up a shot on a par 4","Brandon Williams","webpixum","#737340"),
 "what-is-a-birdie":  ("TO9hcfWyr-U","photo-1562589461-cd172cbacbeb","Ball rolling toward the hole on a birdie putt","Thomas Park","thomascpark","#738c59"),
 "what-is-par":       ("G3Y7jDWsfDA","photo-1751830188133-db2fd1d3a92f","The cup on a freshly cut green","Scott Greer","sgreer","#6a8a40"),
 "what-is-a-bogey":   ("K2DWiyz9stc","photo-1787894674542-2ffb077f3baf","Golfer putting on a green","Ryan Kim","ryankim246","#6a8a40"),
 "what-is-an-eagle":  ("-MsQGYvdg58","photo-1634140313445-aca9e80dd404","Long view down a fairway to a distant flag","Brandon Williams","webpixum","#6a8a8a"),
 "what-is-an-albatross": ("ejl5WTeFT4M","photo-1716464968470-c2162dd998e4","Green framed by tall trees","Tom Schaeffer","tgs0376","#5a7a8c"),
 "scratch-golfer":    ("J5HVhynZ6GQ","photo-1752661497402-5b3b6743d66a","Golfer swinging on a sunny open course","Ferdinand Forster","nandibert","#7a7a7a"),
 "golf-scramble":     ("Cmezsi2G8q8","photo-1621369132713-4cfdb898dfcb","A group in a golf cart waiting to play","Gene Gallin","genefoto","#6a6a6a"),
 "golf-majors":       ("waE_CT2q8Os","photo-1509586721451-a990371f8243","Fairway shot on a famous links-style course","Andrew Rice","andrewricegolf","#0c4059"),
 "good-golf-score":   ("c6UloF3fF4U","photo-1701428181041-d5b4f1d66a87","Golfer standing on a green holding her club","Benny Hassum","bennyhassum","#8c5a5a"),
 "how-to-start-playing-golf": ("6I0LxsA7Pd4","photo-1623113807896-3b3a7fc2aec0","Two golfers standing on a sunny course","Andrew Anderson","andrewturfnerd","#5a7a8c"),
 "how-long-does-golf-take":   ("8cKMi_kg4S0","photo-1693113448278-9af1dddbb6f9","Golfer walking a links course in Ireland","Andrew dovan","dvano","#7a8c7a"),
 "how-many-clubs-in-a-golf-bag": ("GpkYK-92VPg","photo-1505413461823-c5628c330608","Irons and woods standing in a golf bag","Diego","gonzagaphotography","#262626"),
 "how-to-hold-a-golf-club":   ("FBohs8tDz-k","photo-1633499997515-e873f5917e56","Close-up of a golf club","Glen Carrie","glencarrie","#8c8c8c"),
 "how-to-swing-a-golf-club":  ("h7aVq-7FfPw","photo-1535132011086-b8818f016104","Golfer at the top of his swing","Courtney Cook","courtneymcook","#262626"),
 "how-to-fix-a-slice":        ("m0iXio5FF7M","photo-1611374243147-44a702c2d44c","Golfer following through on a fairway shot","Mick Haupt","rocinante_11","#737326"),
 "what-to-wear-golfing":      ("LTXxUja2z8o","photo-1761074974307-c4e5c51a9156","Golfer in golf attire walking on a green","kari ham","karihamphotography","#597326"),
 "best-golf-clubs-for-beginners": ("54bJ9bQyzuQ","photo-1675106643681-da7ad12e926f","A bag full of golf clubs","Kawê Rodrigues","kawerodriguess","#8c8c7a"),
 "best-driver-for-beginners":     ("vij8SWuJSw0","photo-1794577718130-f3ad24d9c7d7","Golfer setting up to a ball on the tee","proudlyswazi","proudlyswazi","#737326"),
 "best-golf-clubs-for-women":    ("WQgHrKpVa1k","photo-1713729372679-7feb052d74a6","Golf bag full of clubs, from driver to irons, on the back of a golf cart","Justine Sterling","justinesterling","#c8c8c0"),
 "best-golf-clubs-for-seniors":   ("MtK8MscKEG4","photo-1624456844739-f4949b946645","Golfer holding a club on the course","Lucas Alexander","ucaslexander","#7a8c8c"),
 "best-golf-balls-for-beginners": ("1LFNyRzdo4M","photo-1703293024102-44224053a305","A pile of practice golf balls","Robert Ruggiero","robert2301","#738ca6"),
 "best-golf-balls-for-seniors":   ("Zm-ncXnUoQM","photo-1676012120403-42a8ae3f998e","White golf balls in a box","QingYu","kukaka","#0c2626"),
 "best-golf-shoes-for-beginners": ("LUPJoR3OfEg","photo-1532508583690-538a1436f423","Golfer's stance and shoes beside the ball","Mick De Paola","mickdepaola","#737340"),
 "best-lightweight-golf-bags":    ("7n_R3iqWPgw","photo-1693163575378-ac9f465ce03c","Golfer carrying a stand bag on the course","Samuel Girven","samuelgirven","#7a7a6a"),
 "best-golf-bags-for-men":        ("dKyxz8eozlE","photo-1664991307596-44cb359c0bea","Golf bag strapped to a cart","Reiley Costa","reileycosta","#7a7a6a"),
 "best-golf-nets":                ("1oZamY4tkbw","photo-1656799273164-3e499b47cded","Club and balls on a driving range","Daniel Stenholm","danielstenholm","#7a8c6a"),
 "best-budget-launch-monitors":   ("V04Gm2rxfEw","photo-1763114696334-6efac2769d6b","Indoor chipping setup with a launch monitor","Chiputt Golf","chiputt_golf","#597326"),
 "clubs-driver-head":  ("yfC9hxaIDh8","photo-1697448524524-99416ed5dbba","Close-up of a golf driver head next to another club","Benny Hassum","bennyhassum","#404026"),
 "clubs-irons-bag":    ("_-6iQvIunqA","photo-1530028828-25e8270793c5","Set of steel golf irons standing in a golf bag","sydney Rae","srz","#3a2a2a"),
 "how-to-stop-topping-the-golf-ball": ("-i1lcihh6Kw","photo-1684153513355-61b19adf9b2e","Golfer hitting an iron shot from the fairway","chris robert","chris_robert","#7a8c7a"),
 "how-to-practice-golf-at-home":      ("ALIMs7YpmkI","photo-1762951359246-04032fbbbf55","Golfer practising chip shots on a mat at home","Chiputt Golf","chiputt_golf","#8c8c7a"),
 "golf-etiquette-for-beginners":      ("nC-oBDVgpRM","photo-1654227524520-ee523cd29391","Four golfers on a green watching a putt","Brandon Williams","webpixum","#6a8a40"),
 "sim-home-room":      ("d9GBX1a9dQ4","photo-1762952078331-a680492cffe3","Home golf room with a course on a big screen and putting mats on the floor","Chiputt Golf","chiputt_golf","#8c8c8c"),
 "sim-indoor-bay":     ("f-CULsU0Xxg","photo-1578510933691-7e3ac75257c1","Golfer hitting a shot in an indoor golf bay","Anvesh","anvesh1616","#404059"),
 "best-golf-simulator-for-home":     ("-oMufmc5JjI","photo-1763032859297-6f245877e074","Indoor practice mat set up at home","Chiputt Golf","chiputt_golf","#6a6a5a"),
}
UTM = "?utm_source=birdie_golf_hub&utm_medium=referral"

def url(key, w=1200):
    return f"https://images.unsplash.com/{P[key][1]}?auto=format&fit=crop&w={w}&q=75"

def credit_html(key):
    _, _, _, name, user, _ = P[key]
    return (f'Photo by <a href="https://unsplash.com/@{user}{UTM}" rel="noopener">{name}</a> on '
            f'<a href="https://unsplash.com/{UTM}" rel="noopener">Unsplash</a>')

import os as _os
_IMG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "img")
def src(key, w=1200, root=""):
    """Self-hosted WebP when we have it, otherwise hotlink Unsplash (as their API terms ask)."""
    f = f"{key}{'-sm' if w <= 600 else ''}.webp"
    return f"{root}img/{f}" if _os.path.exists(_os.path.join(_IMG, f)) else url(key, w)
def abs_src(key, domain):
    s = src(key)
    return s if s.startswith("http") else f"{domain}/{s}"

def figure(key, cls="ph", w=1200, eager=False, cap=True, root=""):
    pid, img, alt, name, user, col = P[key]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="{cls}" style="background:{col}">'
            f'<img src="{src(key, w, root)}" alt="{alt}" width="1200" height="800" {load} decoding="async" '
            f'onerror="this.remove()">'
            + (f'<figcaption>{credit_html(key)}</figcaption>' if cap else '') + '</figure>')
