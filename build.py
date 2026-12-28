"""Builds the Poddle site: one HTML file per page, sharing site.css.
index.html is written without <html>/<head> wrappers (the Artifact host adds them);
every other page is a full document so it also works on plain static hosting."""
import re, html, os, hashlib, json
def _v(*names):
    h = hashlib.md5()
    for n in names:
        h.update(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), n), "rb").read())
    return h.hexdigest()[:8]
ASSET_V = _v("site.css", "map.js", "levels.js", "quotes.js", "nav.js", "maps.js", "gallery.js", "mapsafe.js", "flow.js", "walkmap.js", "search.js", "lightbox.js")

OUT = os.path.dirname(os.path.abspath(__file__))
# River settings (title suffix, social card, menu) and content live in rivers/<river>/ (Dec 2026),
# so the same templates can build sister sections for other rivers. Only the Poddle exists so far.
RIVER = "poddle"
RIVER_DIR = os.path.join(OUT, "rivers", RIVER)
exec(open(os.path.join(RIVER_DIR, "config.py"), encoding="utf-8").read())
BASE = "https://poddle.ie/"
# Search engine verification codes: paste the content="..." value Mark gets from
# Google Search Console / Bing Webmaster Tools; empty adds no tag.
GOOGLE_VERIFY = ""
GOATCOUNTER = "poddle"  # cookieless visitor counter: https://poddle.goatcounter.com
BING_VERIFY = ""
SOCIAL = [("Facebook", "https://www.facebook.com/thepoddle"), ("Instagram", "https://www.instagram.com/poddle.ie/")]
SITEMAP = []   # slugs that go into sitemap.xml, filled by shell()
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&family=IBM+Plex+Sans+Condensed:wght@500;600&display=swap">')

# ---------------------------------------------------------------- content
# River stops, history chapters, sources, floods and quotes: rivers/<river>/content.py
exec(open(os.path.join(RIVER_DIR, "content.py"), encoding="utf-8").read())

# ---------------------------------------------------------------- templates
def esc(s): return html.escape(s, quote=True)
exec(open(os.path.join(OUT, "build_planning.py"), encoding="utf-8").read())
NUMWORD = {16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen", 20: "twenty"}

def flood_timeline():
    rows = []
    for when, what, src, approx in FLOODS:
        tag = ' <em class="approx">approximate</em>' if approx else ""
        rows.append(f'<li><span>{esc(when)}</span><div>{esc(what)}{tag}<small class="tl-src">Source: {src}</small></div></li>')
    return '<ol class="timeline-list flood-timeline">' + "".join(rows) + "</ol>"

def para(p):
    if p == "<!--FLOODS-->":
        return flood_timeline()
    return p if p.startswith("<") else f"<p>{esc(p)}</p>"


def shell(slug, title, desc, body, active, image=None, article=False, noindex=False):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    url = BASE if slug == "index" else f"{BASE}{slug}.html"
    img = BASE + (f"img/{image}.jpg" if image else OG_DEFAULT)
    if not noindex:
        SITEMAP.append(slug)
    site = {"@type": "WebSite", "@id": BASE + "#site", "name": "The Poddle", "url": BASE, "inLanguage": "en-IE"}
    if article:
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": title.split(" · ")[0], "description": desc,
              "image": img, "url": url, "inLanguage": "en-IE", "isPartOf": site,
              "about": {"@type": "RiverBodyOfWater", "name": "River Poddle", "sameAs": "https://en.wikipedia.org/wiki/River_Poddle"}}
    elif slug == "index":
        ld = dict(site, **{"@context": "https://schema.org", "description": desc, "sameAs": [u for _, u in SOCIAL],
              "about": {"@type": "RiverBodyOfWater", "name": "River Poddle", "sameAs": "https://en.wikipedia.org/wiki/River_Poddle"}})
    else:
        ld = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc, "url": url, "inLanguage": "en-IE", "isPartOf": site}
    meta = (f'<link rel="canonical" href="{url}">\n'
            + ('<meta name="robots" content="noindex">\n' if noindex else '')
            + (f'<meta name="google-site-verification" content="{GOOGLE_VERIFY}">\n' if GOOGLE_VERIFY and slug == "index" else '')
            + (f'<meta name="msvalidate.01" content="{BING_VERIFY}">\n' if BING_VERIFY and slug == "index" else '')
            + f'<meta property="og:site_name" content="The Poddle">\n<meta property="og:locale" content="en_IE">\n'
            f'<meta property="og:type" content="{"article" if article else "website"}">\n'
            f'<meta property="og:title" content="{esc(title)}">\n<meta property="og:description" content="{esc(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{img}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')
    head = (f'<title>{esc(title)}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<meta name="description" content="{esc(desc)}">\n{meta}{FONTS}\n<link rel="stylesheet" href="site.css?v={ASSET_V}">\n'
            f'<link rel="icon" href="favicon.ico" sizes="32x32">\n<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
            f'<link rel="apple-touch-icon" href="apple-touch-icon.png">\n')
    page = (f'<a class="skip" href="#main">Skip to content</a>\n'
            f'<header class="top"><div class="wrap top-in"><a class="brand" href="index.html">{BRAND}</a>'
            f'<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"></span><span class="lbl">Menu</span></button><nav id="site-nav" aria-label="Main">{nav}</nav>'
            f'<a class="search-link" href="search.html"{" aria-current=\"page\"" if active == "search.html" else ""}><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg><span>Search</span></a></div></header>\n'
            f'<main id="main">{body}</main>\n'
            f'<footer class="foot"><div class="wrap foot-in"><p>{TAGLINE}</p>'
            f'<p>Photographs and maps are credited where known. Third-party images are used for local-history purposes.</p>'
            f'<p class="social">Follow the river on ' + " and ".join(f'<a href="{u}" rel="noopener me">{n}</a>' for n, u in SOCIAL) + '.</p>'
            f'<p><a href="schools.html">For teachers</a> · <a href="privacy.html">Privacy</a></p></div></footer>\n'
            f'<script src="nav.js?v={ASSET_V}" defer></script>\n'
            f'<script src="lightbox.js?v={ASSET_V}" defer></script>\n'
            + (f'<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n' if GOATCOUNTER else ''))
    if slug == "index" and not os.environ.get("STATIC"):
        return head + page
    return ('<!doctype html>\n<html lang="en-IE">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + head + '</head>\n<body>\n' + page + '</body>\n</html>\n')

def figures(imgs, lead=False):
    out = []
    for i, (f, cap) in enumerate(imgs):
        cls = "fig lead" if (lead and i == 0) else "fig"
        out.append(f'<figure class="{cls}"><img src="img/{f}.jpg" alt="{esc(cap)}" loading="{"eager" if i == 0 else "lazy"}"><figcaption>{esc(cap)}</figcaption></figure>')
    return "\n".join(out)

# Photo gallery for a stop page: one large photo with square thumbnails to pick from
# (gallery.js). Without JavaScript each thumbnail links to its full-size photo.
def gallery(photos, credit):
    first, cap0 = photos[0]
    thumbs = "".join(
        f'<li><a class="gal-thumb" href="img/{f}.jpg" data-cap="{esc(cap)}"{" aria-current=\"true\"" if i == 0 else ""}>'
        f'<img src="img/{f}-thumb.jpg" alt="{esc(cap)}" width="240" height="240" loading="lazy"></a></li>'
        for i, (f, cap) in enumerate(photos))
    return (f'<section class="gallery" aria-label="Photographs">'
            f'<figure class="gal-stage"><img src="img/{first}.jpg" alt="{esc(cap0)}" loading="lazy">'
            f'<figcaption><span class="gal-cap" aria-live="polite">{esc(cap0)}</span> {esc(credit)}</figcaption></figure>'
            f'<ul class="gal-thumbs">{thumbs}</ul></section>'
            f'<script src="gallery.js?v={ASSET_V}" defer></script>')

# Picture carousel for a page with a long run of pictures (Mark, 28 Dec 2026: the City Watercourse
# pictures ran on for ages down the side). One large picture with Previous/Next buttons, its caption,
# and square thumbnails to pick from (gallery.js). Clicking the large picture opens it full size.
# Without JavaScript every thumbnail is a plain link to its full-size picture.
CAROUSEL_PAGES = {"city-watercourse"}
def carousel(imgs):
    first, cap0 = imgs[0]
    n = len(imgs)
    thumbs = "".join(
        f'<li><a class="gal-thumb" href="img/{f}.jpg" data-cap="{esc(cap)}"{" aria-current=\"true\"" if i == 0 else ""}>'
        f'<img class="th" src="img/{f}.jpg" alt="{esc(cap)}" loading="lazy"></a></li>'
        for i, (f, cap) in enumerate(imgs))
    return (f'<section class="gallery carousel" aria-label="Pictures" aria-roledescription="carousel">'
            f'<figure class="gal-stage"><a class="zoom gal-zoom" href="img/{first}.jpg"><img src="img/{first}.jpg" alt="{esc(cap0)}" loading="eager"></a>'
            f'<div class="gal-nav"><button class="gal-prev" type="button" aria-label="Previous picture">‹</button>'
            f'<span class="gal-count" aria-live="polite">1 of {n}</span>'
            f'<button class="gal-next" type="button" aria-label="Next picture">›</button></div>'
            f'<figcaption><span class="gal-cap">{esc(cap0)}</span></figcaption></figure>'
            f'<ul class="gal-thumbs">{thumbs}</ul></section>'
            f'<script src="gallery.js?v={ASSET_V}" defer></script>')

def media_col(item):
    if item.get("slug") in CAROUSEL_PAGES and len(item["images"]) > 1:
        return carousel(item["images"])
    return figures(item["images"], lead=True) + (gallery(item["gallery"], item["gallery_credit"]) if item.get("gallery") else "")

def slug_id(h):
    return re.sub(r'[^a-z0-9]+','-',h.lower()).strip('-')

def article(item, kicker, prev, nxt, back, top_nav=False):
    secs = "\n".join(f'<section id="{slug_id(h)}"><h2>{esc(h)}</h2>{"".join(para(p) for p in ps)}</section>' for h, ps in item["sections"])
    flag = f'<aside class="flag"><strong>To check</strong> {esc(item["flag"])}</aside>' if item.get("flag") else ""
    link = f'<p class="xlink"><a href="{item["link"][0]}.html">{esc(item["link"][1])} →</a></p>' if item.get("link") else ""
    if item.get("links"):
        link += '<section class="watch"><h2>Watch and read</h2><ul>' + "".join(f'<li><a href="{u}"{"" if u.endswith(".html") else " rel=\"noopener\""}>{esc(t)}</a></li>' for t, u in item["links"]) + '</ul></section>'
    if item.get("plan"):
        link += '<section class="watch plan"><h2>From the planning file</h2><p class="note">Facts from the flood scheme’s planning application and other planning files along the river.</p><ul>' + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in item["plan"]) + '</ul></section>'
    link += item.get("after", "")
    brief = f'<aside class="brief"><strong>In brief</strong><p>{esc(item["brief"])}</p></aside>' if item.get("brief") else ""
    pn = '<nav class="pn" aria-label="Previous and next">'
    pn += f'<a class="prev" href="{prev[0]}.html"><span>Upstream</span>{esc(prev[1])}</a>' if prev else '<span></span>'
    pn += f'<a class="next" href="{nxt[0]}.html"><span>Downstream</span>{esc(nxt[1])}</a>' if nxt else '<span></span>'
    pn += '</nav>'
    top = pn.replace('class="pn"', 'class="pn pn-top"').replace('aria-label="Previous and next"', 'aria-label="Upstream and downstream"') if top_nav else ""
    return (f'<article class="wrap page">'
            f'<p class="crumb"><a href="{back[0]}">{esc(back[1])}</a></p>{top}'
            f'<header class="page-head"><p class="kicker">{kicker}</p><h1>{esc(item["name"])}</h1>'
            f'<p class="dek">{esc(item["teaser"])}</p></header>{brief}' +
            (f'<div class="page-grid"><div class="text">{flag}{secs}{link}</div>'
             f'<div class="media">{media_col(item)}</div></div>' if item["images"] else
             f'<div class="page-grid solo"><div class="text">{flag}{secs}{link}</div></div>') + f'{pn}</article>')

# ---- fast pictures (Nov 2026): pages show the small copies in img/sm/ made by scripts/make_small.py;
# clicking a picture opens the full-size original (lightbox.js, or a plain link without JavaScript).
_SM_DIMS = {}
def small(src, thumb=False):
    """'img/x/y.jpg' -> its small copy if one exists, else the original."""
    if not src.startswith("img/") or src.startswith("img/sm/"):
        return src
    alt = "img/sm/" + os.path.splitext(src[4:])[0] + (".t.webp" if thumb else ".webp")
    return alt if os.path.exists(os.path.join(OUT, alt)) else src

def _dims(src):
    if src not in _SM_DIMS:
        _SM_DIMS[src] = None
        try:
            with open(os.path.join(OUT, src), "rb") as fh:
                b = fh.read(64)
            if b[:4] == b"RIFF" and b[12:16] == b"VP8 ":
                _SM_DIMS[src] = (int.from_bytes(b[26:28], "little") & 0x3fff, int.from_bytes(b[28:30], "little") & 0x3fff)
            elif b[:4] == b"RIFF" and b[12:16] == b"VP8X":
                _SM_DIMS[src] = (int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1)
        except OSError:
            pass
    return _SM_DIMS[src]

_TOK = re.compile(r'<a\b[^>]*>|</a>|<img\b[^>]*>')
def fast_pictures(page):
    out, pos, in_a = [], 0, 0
    for m in _TOK.finditer(page):
        t = m.group(0)
        out.append(page[pos:m.start()]); pos = m.end()
        if t.startswith("</a"):
            in_a = max(0, in_a - 1); out.append(t); continue
        if t.startswith("<a"):
            in_a += 1
            hm = re.search(r'href="(img/[^"]+\.(?:jpe?g|png|webp))"', t)
            if hm and "gal-thumb" in t and small(hm.group(1)) != hm.group(1):
                t = t[:-1] + f' data-sm="{small(hm.group(1))}">'
            out.append(t); continue
        sm = re.search(r'src="(img/[^"]+\.(?:jpe?g|png|webp))"', t)
        if not sm:
            out.append(t); continue
        full = sm.group(1)
        thumb = 'class="th"' in t or "-thumb." in full
        new = small(full, thumb)
        if new != full:
            t = t.replace(f'src="{full}"', f'src="{new}"')
            d = _dims(new)
            if d and " width=" not in t:
                t = t.replace("<img ", f'<img width="{d[0]}" height="{d[1]}" ', 1)
            if "decoding=" not in t:
                t = t.replace("<img ", '<img decoding="async" ', 1)
        # a picture in a figure that is not already a link opens full size when clicked
        if not in_a and re.search(r'<figure class="(?:fig|portrait)(?: lead)?">\s*$', page[max(0, m.start() - 60):m.start()]):
            t = f'<a class="zoom" href="{full}">{t}</a>'
        out.append(t)
    out.append(page[pos:])
    return "".join(out)

_EXT = re.compile(r'<a href="(https?://[^"]+)"([^>]*)>')
def new_tabs(page):
    """Links to other websites (sources, videos, articles) open in a new browser tab."""
    def f(m):
        url, rest = m.group(1), m.group(2)
        if "poddle.ie" in url.split("/")[2] or "target=" in rest:
            return m.group(0)
        rm = re.search(r'\s*rel="([^"]*)"', rest)
        rel = rm.group(1).split() if rm else []
        rest = rest.replace(rm.group(0), "") if rm else rest
        rel = " ".join(["noopener"] + [r for r in rel if r != "noopener"])
        return f'<a href="{url}" target="_blank" rel="{rel}"{rest}>'
    return _EXT.sub(f, page)

def write(name, content):
    if name.endswith(".html"):
        content = plan_relink(new_tabs(fast_pictures(content)))
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(content)

exec(open(os.path.join(OUT, "build_enrich.py"), encoding="utf-8").read())
exec(open(os.path.join(OUT, "build_archive.py"), encoding="utf-8").read())
# ---------------------------------------------------------------- pages
# River stops
for i, s in enumerate(STOPS):
    prev = (STOPS[i-1]["slug"], STOPS[i-1]["name"]) if i else None
    nxt = (STOPS[i+1]["slug"], STOPS[i+1]["name"]) if i + 1 < len(STOPS) else None
    if WALK_AFTER.get(s["slug"]):   # a meander that is also a numbered stop comes next on the walk
        nxt = (WALK_AFTER[s["slug"]]["slug"], WALK_AFTER[s["slug"]]["name"])
    if WALK_BEFORE.get(s["slug"]):
        prev = (WALK_BEFORE[s["slug"]]["slug"], WALK_BEFORE[s["slug"]]["name"])
    kicker = f'Stop {WALK_N[s["slug"]]} of {WALK_TOTAL} <span>·</span> {esc(s["place"])}'
    body = article(s, kicker, prev, nxt, ("walk.html", "The river walk"), top_nav=True)
    write(f'{s["slug"]}.html', shell(s["slug"], f'{s["name"]} · {SITE}',
          f'{s["teaser"]} Stop {WALK_N[s["slug"]]} of {WALK_TOTAL} on the River Poddle walk, at {s["place"]}, Dublin.', body, "walk.html",
          image=share_img(s), article=True))

# History chapters (prev/next labels say Earlier/Later)
for i, h in enumerate(HISTORY):
    prev = (HISTORY[i-1]["slug"], HISTORY[i-1]["name"]) if i else None
    nxt = (HISTORY[i+1]["slug"], HISTORY[i+1]["name"]) if i + 1 < len(HISTORY) else None
    kicker = f'History <span>·</span> {esc(h["when"])}'
    body = article(h, kicker, prev, nxt, ("history.html", "History"))
    body = body.replace("<span>Upstream</span>", "<span>Earlier</span>").replace("<span>Downstream</span>", "<span>Later</span>")
    write(f'{h["slug"]}.html', shell(h["slug"], f'{h["name"]} · {SITE}',
          f'{h["teaser"]} {h["name"]}: a chapter in the history of the River Poddle, Dublin’s hidden river.', body, "history.html",
          image=share_img(h), article=True))

write_plan_pages()

# Home: intro + the river walk as a line diagram
def stop_li(i, s):
    note = ""
    if s["slug"] == "balrothery-weir":
        note = '<span class="branch in">Dodder water joins here</span>'
    if s["slug"] == "stone-boat":
        note = '<span class="branch out">⅓ of the flow leaves for St Thomas’s Abbey</span>'
    under = ' class="under"' if s["slug"] in ("mount-jerome", "blackpitts", "cross-poddle", "st-patricks", "ship-street-little", "dubh-linn", "palace-street") else ""
    li = (f'<li{under}><a href="{s["slug"]}.html"><span class="n">{WALK_N[s["slug"]]:02d}</span>'
            f'<span class="t"><strong>{esc(s["name"])}</strong><em>{esc(s["place"])}</em>'
            f'<span class="d">{esc(s["teaser"])}</span>{note}</span></a>'
            + "".join(f'<a class="meander" href="{m["slug"]}.html"><em>Meander</em> {esc(m["name"])}</a>' for m in MEANDERS if m["parent"] == s["slug"] and not m.get("stop")) + '</li>')
    m = WALK_AFTER.get(s["slug"])
    if m:   # Guinness and St James's Gate: a numbered stop, off the river's own line, marked with the pint
        li += (f'<li class="off-line"><a href="{m["slug"]}.html"><span class="n pint-n" title="Stop {WALK_N[m["slug"]]}">{PINT_SVG}<b>{WALK_N[m["slug"]]:02d}</b></span>'
               f'<span class="t"><strong>{esc(m["name"])}</strong><em>{esc(m["place"])}</em>'
               f'<span class="d">{esc(m["teaser"])}</span><span class="branch out">On the City Watercourse, off the river’s own line</span></span></a></li>')
    return li


# Short school walks (pages written by build_walks.py); cards shown on the walk and teachers' pages.
SCHOOL_WALK_CARDS = [
 ("walk-tymon", "Tymon Park", "About 1.6 km · 1 to 1½ hours", "The lake, the flood gate and the wetland, on park paths away from traffic."),
 ("walk-kimmage-harolds-cross", "Kimmage to Harold’s Cross", "About 3 km · 2 to 2½ hours", "The old mill road, the Stone Boat and Mount Argus, to where the river dives under the Grand Canal."),
]
def walk_cards():
    return '<div class="walk-cards">' + "".join(
        f'<a class="walk-card" href="{h}.html"><em>School walk</em><strong>{esc(t)}</strong><span>{esc(m)}</span><span>{esc(d)}</span></a>'
        for h, t, m, d in SCHOOL_WALK_CARDS) + '</div>'
walk = "\n".join(stop_li(i, s) for i, s in enumerate(STOPS))
QUOTES_HTML = "\n".join(f'<figure class="q{" on" if i == 0 else ""}"><blockquote>“{esc(t)}”</blockquote><figcaption>{esc(a)}</figcaption></figure>' for i, (t, a) in enumerate(QUOTES))
HERO = os.environ.get("HERO", "water")
WAVES = ('<svg class="waves" aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMax slice" viewBox="0 0 1440 320">'
 '<defs><pattern id="wv1" width="240" height="22" patternUnits="userSpaceOnUse"><path d="M0 11 C40 4 80 4 120 11 S200 18 240 11" fill="none" stroke="currentColor" stroke-width="2.2"/></pattern>'
 '<pattern id="wv2" width="320" height="34" patternUnits="userSpaceOnUse"><path d="M0 17 C55 8 105 8 160 17 S265 26 320 17" fill="none" stroke="currentColor" stroke-width="1.6"/></pattern>'
 '<linearGradient id="wvf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff"/></linearGradient>'
 '<mask id="wvm"><rect width="1440" height="320" fill="url(#wvf)"/></mask></defs>'
 '<g mask="url(#wvm)"><rect class="w1" width="1920" height="320" fill="url(#wv1)"/><rect class="w2" y="9" width="1920" height="320" fill="url(#wv2)"/></g></svg>')
PHOTO_BAND = ('<section class="hero-photo"><img src="img/hero-mount-argus.webp" alt="" width="880" height="500" fetchpriority="high">'
 '<div class="wrap hp-in"><p class="kicker">Tallaght to Wellington Quay</p><h1>The river that named Dublin</h1></div>'
 '<p class="hp-cap">The Poddle at Mount Argus</p></section>')
home = f'''{PHOTO_BAND if HERO == "photo" else ""}
<section class="hero{" water" if HERO == "water" else ""}{" after-photo" if HERO == "photo" else ""}">{WAVES if HERO == "water" else ""}<div class="wrap hero-in">
 <div class="hero-text">
{"" if HERO == "photo" else '''  <p class="kicker">Tallaght to Wellington Quay</p>
  <h1>The river that named Dublin</h1>'''}
  <p class="lede">The Poddle is the most important watercourse in Dublin city, it provided its water, its defensive moat and powered its mills. It gave the city its name.</p>
  <p class="lede">Poddle.ie traces the course of its history from source to sea, as it defined the Dublin we know today.</p>
  <p class="cta home-cta"><a class="btn" href="walk.html">Walk the river</a><a class="btn" href="history.html">Read the history</a><a class="btn" href="map.html">Open the map</a><a class="btn" href="shop.html">Resources</a></p>
 </div>
 <figure class="hero-fig"><img src="img/cover-painting.jpg" alt="Painting of a heart shape in river blue" loading="eager"></figure>
</div></section>
<section class="quotes" aria-label="Quotations about the Poddle"><div class="wrap"><div class="q-stage" id="quotes">
{QUOTES_HTML}
</div></div></section>
<script src="quotes.js?v={ASSET_V}"></script>
'''

walk_page = f'''<div class="wrap page"><header class="page-head"><p class="kicker">The river walk</p><h1>Source to sea, stop by stop</h1>
<p class="dek">The Poddle begins as a natural spring, now underground, close to Fettercairn House near Cookstown in Tallaght. Its course has been created and recreated by nature and by people over the centuries. Here we plot it as a single line, above and below ground, as best we can, with a few meanders off the main line to the river’s branches and nearby places. The <a href="map.html">map</a> shows the same stops on today’s streets, and <a href="planning-record.html">what the planning files say</a> adds some of the most interesting facts.</p></header>
<div class="walk-grid"><ol class="line">{walk}</ol>
<div class="walk-maps">{figures([("1848-os-map-small", "Ordnance Survey map of Dublin, 1848"), ("poddle-catchment", "The Poddle catchment, from Tallaght north-east to the Liffey")])}</div></div>
<section class="school-walks" id="school-walks"><h2>Shorter walks for schools</h2>
<p>Two class-sized walks on stretches where the river is out in the open, each with things to look for, activities and safety notes for teachers.</p>{walk_cards()}</section></div>'''
write("walk.html", shell("walk", f"The river walk · {SITE}", f"Walk the River Poddle in {NUMWORD[WALK_TOTAL]} stops, with meanders off the main line, from its source in Tallaght through Kimmage, Harold’s Cross and the Liberties to the Liffey at Wellington Quay.", walk_page, "walk.html"))
write("index.html", shell("index", "The River Poddle: Dublin’s hidden river, from Tallaght to the Liffey", f"The River Poddle gave Dublin its name. Follow Dublin’s hidden river from Tallaght to the Liffey: its history, mills, floods, a {NUMWORD[WALK_TOTAL]}-stop river walk and an interactive map.", home, "index.html"))

# History index: one large map that cross-fades through the four periods (maps.js),
# with dated thumbnails to pick one. The Poddle is baked in light blue by scripts/poddle_highlight.py.
def map_show(maps):
    # maps: (image base name, thumbnail label, caption, highlighted?)
    def alt(cap, hl): return f"{cap}, with the River Poddle highlighted in light blue" if hl else cap
    slides = "".join(
        f'<figure class="ms-slide{" on" if i == 0 else ""}" id="ms-{i}" data-cap="{esc(cap)}"{"" if i == 0 else " aria-hidden=\"true\""}>'
        f'<img src="img/{f}.jpg" alt="{esc(alt(cap, hl))}" width="1600" height="1145" loading="{"eager" if i == 0 else "lazy"}"></figure>'
        for i, (f, lab, cap, hl) in enumerate(maps))
    thumbs = "".join(
        f'<li><a class="ms-thumb" href="img/{f}.jpg" data-i="{i}"{" aria-current=\"true\"" if i == 0 else ""}>'
        f'<img src="img/{f}-thumb.jpg" alt="" width="320" height="229" loading="lazy"><span>{esc(lab)}</span></a></li>'
        for i, (f, lab, cap, hl) in enumerate(maps))
    return (f'<section class="map-show" aria-label="Maps of Dublin from c. 840 to 1904">'
            f'<div class="ms-stage">{slides}</div>'
            f'<div class="ms-bar"><p class="ms-cap" aria-live="polite">{esc(maps[0][2])}</p>'
            f'<button class="ms-play" type="button" hidden aria-pressed="false">Pause</button></div>'
            f'<ol class="ms-thumbs">{thumbs}</ol>'
            f'<p class="ms-note">On the four atlas maps the River Poddle is picked out in light blue (Irish Historic Towns Atlas, 2002). '
            f'John Speed’s “Dubline”, surveyed 1610, shown from a 19th-century reprint (British Library, via Wikimedia Commons, public domain): the Poddle comes in at the bottom, by St Patrick’s (63), and runs north to the Castle (23). '
            f'Leonard R. Strangways, “The Walls of Dublin”, 1904 (via Wikimedia Commons, public domain): south is at the top, and the River Poddle is marked near Pole Gate, south of the Castle. For street-by-street Ordnance Survey town plans of 1847 to 1876, see <a href="sources.html">Sources</a>.</p></section>'
            f'<script src="maps.js?v={ASSET_V}" defer></script>')

hist = f'''<div class="wrap page"><header class="page-head"><p class="kicker">History</p><h1>How the Poddle shaped Dublin</h1>
<p class="dek">From the black pool of Dubh Linn to the flood scheme being built today. This is a friendly telling, drawn from many sources that sometimes disagree; where the record is thin we say so, and corrections are always welcome. Some of the most interesting facts come from <a href="planning-record.html">the planning files</a>, linked from the chapters below.</p></header>
{map_show([("dublin-840-poddle","c. 840","Dublin c. 840",True),("dublin-1000-poddle","c. 1000","Dublin c. 1000",True),("dublin-1170-poddle","c. 1170","Dublin c. 1170",True),("dublin-1370-poddle","c. 1300","Dublin c. 1300",True),("dublin-1610-speed","1610","Dublin in 1610, by John Speed",False),("dublin-1904-strangways","1904","The walls of medieval Dublin, by Leonard Strangways, 1904",False)])}
<ol class="tl big">{"".join(f'<li><a href="{h["slug"]}.html"><span class="when">{esc(h["when"])}</span><strong>{esc(h["name"])}</strong><span>{esc(h["teaser"])}</span></a></li>' for h in HISTORY)}</ol></div>'''
write("history.html", shell("history", f"History · {SITE}", "How the River Poddle shaped Dublin, from the black pool of Dubh Linn to medieval diversions, mills, the 1719 Act and today’s flood scheme.", hist, "history.html"))

# Wildlife page photos: Wikimedia Commons, in colour, resized (img/wild-*.jpg).
WILD_PHOTOS = {
 "tymon-2": ("The Poddle at Poddle Park, Kimmage", "O’Dea", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:River_Poddle_at_Poddle_Park.jpg", "https://creativecommons.org/licenses/by-sa/4.0"),
 "tymon-1": ("The waterfall crossing between the lakes in Tymon Park", "Alan James", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:The_waterfall_crossing_-_geograph.org.uk_-_1821668.jpg", "https://creativecommons.org/licenses/by-sa/2.0"),
 "stickleback": ("A male three-spined stickleback", "Gilles San Martin", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Gasterosteus_aculeatus_-_Epinoche_-_Three-spined_stickleback.jpg", "https://creativecommons.org/licenses/by-sa/2.0"),
 "otter": ("An otter (photographed in Ukraine)", "Byrdyak", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:%D0%92%D0%B8%D0%B4%D1%80%D0%B0.jpg", "https://creativecommons.org/licenses/by-sa/4.0"),
 "pipistrelle": ("A common pipistrelle (photographed in Belgium)", "Gilles San Martin", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Pipistrellus_pipistrellus_(5933130195).jpg", "https://creativecommons.org/licenses/by-sa/2.0"),
 "swan": ("Mute swans and cygnets (photographed in Oxford)", "Charles J. Sharp", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Mute_swans_(Cygnus_olor)_and_cygnets.jpg", "https://creativecommons.org/licenses/by-sa/4.0"),
 "heron": ("A grey heron (photographed in Co. Cork)", "Ken Billington", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Grey_Heron_(Ardea_cinerea)_(3).jpg", "https://creativecommons.org/licenses/by-sa/3.0"),
 "egret": ("A little egret (photographed in Co. Cork)", "Ken Billington", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Little_Egret_(Egretta_garzetta)_(4).jpg", "https://creativecommons.org/licenses/by-sa/3.0"),
 "grey-wagtail": ("A grey wagtail", "Charles J. Sharp", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Grey_wagtail_(Motacilla_cinerea_cinerea).jpg", "https://creativecommons.org/licenses/by-sa/4.0"),
 "flowering-rush": ("Flowering rush", "Michel Langeveld", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Butomus_umbellatus_140872752.jpg", "https://creativecommons.org/licenses/by-sa/4.0"),
 "helleborine": ("Broad-leaved helleborine", "Gllawm", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Epipactis_helleborine_(Paizay-le-Chapt)_14072016_01.jpg", "https://creativecommons.org/licenses/by-sa/4.0"),
}
def wfig(*keys):
    figs = "".join(f'<figure class="fig"><img src="img/wild-{k}.jpg" alt="{esc(WILD_PHOTOS[k][0])}" loading="lazy">'
                   f'<figcaption>{esc(WILD_PHOTOS[k][0])}. Photo: <a href="{WILD_PHOTOS[k][3]}" rel="noopener">{esc(WILD_PHOTOS[k][1])}</a>, '
                   f'<a href="{WILD_PHOTOS[k][4]}" rel="noopener">{WILD_PHOTOS[k][2]}</a></figcaption></figure>' for k in keys)
    return f'<div class="fig-grid">{figs}</div>' if len(keys) > 1 else figs

# Sources
src = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Sources</p><h1>Further reading</h1>
<p class="dek">Maps, reports and articles used in putting this site together.</p></header>
<section class="shout-out"><h2>Thank you, fellow Poddlers</h2><p>Here’s to the local historians who were following this river long before this site existed. A huge shout-out to my fellow Poddlers at <a href="https://www.hidden-dublin.com/poddle/poddle_resources.html" rel="noopener">Hidden Dublin</a> and the <a href="#poddle-research">Crumlin and Walkinstown History Group</a>, and of course to the great <a href="https://arranqhenderson.com/2017/07/18/the-best-poddle-river/" rel="noopener">Arran Henderson</a>.</p></section>
<ul class="links">{"".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in RESOURCES)}</ul>
{SOURCES_RESEARCH}
<section><h2>Photo credits</h2><p>Photographs from Wikimedia Commons, shown in black and white. Licences as stated; adapted (converted to black and white and resized).</p><ul class="links plain">
<li><a href="https://commons.wikimedia.org/wiki/File:County_Dublin_-_Firhouse_Weir_-_20210110130610.jpg" rel="noopener">Firhouse Weir, 2021</a>: Tdr112, CC BY-SA 4.0 (<a href="https://creativecommons.org/licenses/by-sa/4.0" rel="noopener">licence</a>)</li>
<li><a href="https://commons.wikimedia.org/wiki/File:FootbridgeAtFirhouse.JPG" rel="noopener">Footbridge at Firhouse</a>: Deitel55, CC BY-SA 3.0 (<a href="https://creativecommons.org/licenses/by-sa/3.0" rel="noopener">licence</a>)</li>
<li><a href="https://commons.wikimedia.org/wiki/File:La_cath%C3%A9drale_Saint-Patrick_(vue_depuis_le_St_Patrick%27s_Park).jpg" rel="noopener">St Patrick’s Cathedral from the park</a>: Clara.munecas, CC BY-SA 4.0 (<a href="https://creativecommons.org/licenses/by-sa/4.0" rel="noopener">licence</a>)</li>
<li><a href="https://commons.wikimedia.org/wiki/File:Dublin_St._Patrick%27s_Cathedral_West_Fa%C3%A7ade_at_Patrick_Street_2012_09_26.jpg" rel="noopener">West front and Minot’s Tower</a>: Andreas F. Borchert, CC BY-SA 4.0 (<a href="https://creativecommons.org/licenses/by-sa/4.0" rel="noopener">licence</a>)</li>
<li><a href="https://commons.wikimedia.org/wiki/File:St_Patrick%27s_Cathedral_Nave_2,_Dublin,_Ireland_-_Diliff.jpg" rel="noopener">The nave</a>: Diliff, CC BY-SA 3.0 (<a href="https://creativecommons.org/licenses/by-sa/3.0" rel="noopener">licence</a>)</li>
<li><a href="https://commons.wikimedia.org/wiki/File:St._Patrick%27s_Cathedral_Celtic_cross.jpg" rel="noopener">The well stone</a>: Wknight94, CC BY-SA 3.0 (<a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener">licence</a>)</li>
<li><a href="https://commons.wikimedia.org/wiki/File:Location_of_the_Well_of_Saint_Patrick.JPG" rel="noopener">The well plaque</a>: Archaeomoonwalker, CC0 (<a href="https://creativecommons.org/publicdomain/zero/1.0/deed.en" rel="noopener">licence</a>)</li>
<li><a href="https://commons.wikimedia.org/wiki/File:Saint_Patricks_Cathedral_%E2%80%93_Pre_Guinness_Restoration.jpg" rel="noopener">The cathedral in 1814</a>: James Whitelaw, Public domain</li>
<li><a href="https://commons.wikimedia.org/wiki/File:St_Patrick%27s_Cathedral,_Dublin_-_WL.jpg" rel="noopener">Lawrence Collection photograph</a>: William Lawrence (Lawrence Collection), Public domain</li>
</ul><p>Wildlife page photographs from Wikimedia Commons, shown in colour. Licences as stated; adapted (resized).</p><ul class="links plain">
{"".join(f'<li><a href="{v[3]}" rel="noopener">{esc(v[0])}</a>: {esc(v[1])}, {v[2]} (<a href="{v[4]}" rel="noopener">licence</a>)</li>' for v in WILD_PHOTOS.values())}</ul></section>
<section><h2>Old town plans to explore</h2><p>Ordnance Survey of Ireland’s large five-foot town plans of Dublin (1847, revised 1864) and of the Rathmines and Rathgar township (1876) show the Poddle street by street, often with mills, sluices and the open river before it was culverted. UCD Library has scanned them in its <a href="https://digital.ucd.ie/c0055/timeline.html" rel="noopener">OSi 19th Century Historical Maps collection</a>. Extracts from some of them appear on the river walk pages. The full sheets along the river, from upstream to the Liffey, are linked here:</p><ul class="links plain">
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0559.html" rel="noopener">Rathmines and Rathgar Township, sheet XVIII.95 (1876)</a>: Mount Argus</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0560.html" rel="noopener">Rathmines and Rathgar Township, sheet XVIII.96 (1876)</a>: Harold’s Cross, east of the river</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0552.html" rel="noopener">Rathmines and Rathgar Township, sheet XVIII.85 (1876)</a>: the City Watercourse at Rutland Avenue and Rutland Mills</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0492.html" rel="noopener">City of Dublin, sheet 30 (1847)</a>: Dolphin’s Barn and the City Watercourse</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0496.html" rel="noopener">City of Dublin, sheet 31 (1847)</a>: Greenmount, Harold’s Cross Bridge and Clanbrassil Street</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0497.html" rel="noopener">City of Dublin, sheet 31, 2nd edition (1864)</a>: the same area, revised</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0484.html" rel="noopener">City of Dublin, sheet 26 (1847)</a>: Blackpitts, New Row and St Patrick’s Cathedral</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0472.html" rel="noopener">City of Dublin, sheet 20 (1847)</a>: Patrick Street and Christ Church</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0473.html" rel="noopener">City of Dublin, sheet 20, 2nd edition (1864)</a>: the same area, revised</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0474.html" rel="noopener">City of Dublin, sheet 21 (1847)</a>: Dublin Castle, Dame Street and Wellington Quay, where the Poddle meets the Liffey</li>
<li><a href="https://digital.ucd.ie/c0055/items/c0055_o0475.html" rel="noopener">City of Dublin, sheet 21, 2nd edition (1864)</a>: “The Castle Sheet”, revised</li>
</ul><p>Maps: Ordnance Survey Ireland, published by UCD Library (UCD Digital Library), licensed <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="noopener">CC BY-NC-SA 4.0</a>; the extracts on this site are cropped and resized and are shared under the same licence. Which sheet covers which stretch is our own reading of each sheet’s position, so a stretch may run onto the next sheet.</p></section>
<section><h2>Printed sources</h2><ul class="links plain">
<li>Guinness Archive, Diageo Ireland: extract from Arthur Guinness’s lease of St James’s Gate, 31 December 1759 (sent to poddle.ie, November 2026)</li>
<li>Rev. Myles V. Ronan, “The Poddle River and its Branches”, Journal of the Royal Society of Antiquaries of Ireland, 6th series, vol. 17, no. 1 (1927), pp. 39–46</li>
<li>Rev. Myles V. Ronan, “The Poddle River (1803–1829)”, Journal of the Royal Society of Antiquaries of Ireland, vol. 78, no. 1 (1948), pp. 5–10</li>
<li>Val. Jackson, “The Inception of the Dodder Water Supply”, Dublin Historical Record, vol. 15, no. 2 (1959), pp. 33–41</li>
<li>A. M. P. Smithson, “Christmas in Old Dublin”, Dublin Historical Record, vol. 41, no. 4 (1988), pp. 146–151</li>
<li>P. J. Holden, “Local Taxation in Dublin, 1812”, Dublin Historical Record, vol. 12 (1951)</li>
<li>F. Carroll, “The Ancient Name of the Poddle”, Dublin Historical Record, vol. 13, nos. 3/4 (1953), pp. 155–157</li>
<li>Virginia Davis, “Relations between the Abbey of St. Thomas the Martyr and the Municipality of Dublin c. 1176–1527”, Dublin Historical Record, vol. 40, no. 2 (1987), pp. 57–65</li>
<li>F. E. Dixon, “Weather in Old Dublin”, Dublin Historical Record, vol. 13, nos. 3/4 (1953), pp. 94–107</li>
<li>Dublin Historical Record articles are free to read on JSTOR with a free account. Thanks to James Scannell of the Old Dublin Society for the pointer.</li>
<li>D. McEntee and M. Corcoran, The Rivers Dodder and Poddle: Mills, Storms, Droughts and the Public Water Supply (Dublin City Council), chapters 5, 11 and 19</li>
<li>Sister Ann Dominica Fitzgerald O.P., “Down the Old Poddle”, in Elgy Gillespie (ed.), The Liberties of Dublin (E. and T. O’Brien, 1973), pp. 24–32</li>
<li>Dublin Corporation, Reports and Printed Documents, 1901, Report No. 129, “Report of the Paving Committee re Covering of the Poddle River at Donore Avenue”, pp. 301–316 (Dublin City Library and Archive)</li>
<li>J. Warburton, J. Whitelaw and R. Walsh, History of the City of Dublin (1818), as quoted by McEntee and Corcoran</li>
<li>Robert Mallet, Report on the proposed formation of reservoirs on the River Dodder (1844), as quoted by McEntee and Corcoran</li>
<li>Dublin Corporation Waterworks Department, Ordnance Survey sheets with water mains (South Side and South County Dublin, WW/12/17–19). Map extracts on this site are from photographs by Mark Finegan, courtesy of Dublin City Library &amp; Archive</li>
<li>Dublin Corporation (Dublin City Council) minutes, 1901–1987, from the index entries for the Poddle supplied by Dublin City Library and Archive, 2026</li>
<li>Dublin Corporation minutes, 1902 (p. 157), 1962 (p. 285), 1972 (p. 8), 1979 (pp. 327, 365–366) and 1986 (pp. 312, 321, 338, 397), and Reports 1971, vol. 1, Report No. 287/1971 (pp. 1251–1252), read from photographs by Mark Finegan at Dublin City Library and Archive, 22 December 2026</li>
<li>Greater Dublin Strategic Drainage Study (2005)</li>
<li>H. F. Berry, “The water supply of ancient Dublin”, Journal of the Royal Society of Antiquaries of Ireland 21 (1891), pp. 557–73</li>
<li>H. F. Berry, “Notes on an unpublished MS inquisition (AD 1258) relating to the Dublin city watercourse”, Proceedings of the Royal Irish Academy 24 (1902–4), pp. 39–46</li>
<li>Weston St John Joyce, The Neighbourhood of Dublin (1912; 1988 edition), pp. 452–3</li>
<li>William Domville Handcock, The History and Antiquities of Tallaght (1877; 2nd edition 1899)</li>
<li>J. Hegarty, “The Dodder Valley”, Dublin Historical Record 2, no. 2 (1939), p. 62</li>
<li>B. Mac Giolla Phádraig, History of Terenure (1954)</li>
<li>Simpson (1997), as cited in the flood scheme’s EIAR Chapter 11, pp. 22–5</li>
<li>Joseph W. Doyle, Ten Dozen Waters: The Rivers and Streams of County Dublin (2013; 2018 edition), as summarised in Wikipedia’s River Poddle article</li>
<li>Poddle Flood Alleviation Scheme, Environmental Impact Assessment Report, Non-Technical Summary</li>
</ul></section>
<figure class="fig"><img src="img/journal-article.jpg" alt="Cover of the Journal of the Royal Society of Antiquaries of Ireland" loading="lazy"><figcaption>Journal of the Royal Society of Antiquaries of Ireland, 1927</figcaption></figure>
</div>'''
write("sources.html", shell("sources", f"Sources · {SITE}", "Maps, reports and articles about the River Poddle.", src, "sources.html"))

# Wildlife: from the flood scheme's ecology surveys (2018-2022). Badger sett locations are
# withheld in the reports on purpose, so never add them here.
KINGFISHER_LIST = [
 ("Birds", "Grey heron, little egret, grey wagtail, mallard, dipper, sparrowhawk, song thrush, mistle thrush, woodpigeon, collared dove, magpie, rook, hooded crow, jackdaw, robin, wren, goldcrest, goldfinch, chaffinch, greenfinch, bullfinch, dunnock, great tit, blue tit, coal tit, long-tailed tit, starling, swallow, kingfisher, Brent goose, ring-necked parakeet, herring gull, black-headed gull, peregrine falcon"),
 ("Bats", "Leisler’s bat, common pipistrelle, soprano pipistrelle"),
 ("Other mammals", "Red fox, grey squirrel, brown rat, house mouse, pygmy shrew"),
 ("Butterflies", "Meadow brown, small tortoiseshell, red admiral, peacock, large white, green-veined white, orange-tip, common blue, holly blue, speckled wood, comma"),
 ("Moths", "Brimstone, heart and dart, Vine’s rustic, small magpie, common swift, common marbled carpet, currant clearwing, large ivy tortrix, common emerald, silver Y, scalloped oak, common rustic, dark arches, square-spot rustic, large yellow underwing, lesser yellow underwing, box-tree moth, common pug, double-striped pug, mother of pearl, riband wave, buff arches, feathered ranunculus, Blair’s shoulder-knot, garden carpet"),
 ("Bumblebees", "Common carder bee, red-tailed bumblebee, buff-tailed bumblebee, white-tailed bumblebee, tree bumblebee, early bumblebee, garden bumblebee, gypsy cuckoo bee"),
 ("Solitary bees", "Patchwork leafcutter bee, Willughby’s leafcutter bee, red mason bee, chocolate mining bee, orange-tailed mining bee, Gwynne’s mining bee, fork-jawed nomad bee, Gooden’s nomad bee, Marsham’s nomad bee, common yellow-faced bee, orange-legged furrow bee, hairy-footed flower bee"),
 ("Wasps", "Common wasp, mourning wasp, potter wasps, ichneumon wasps (various)"),
 ("Ladybirds", "22-spot ladybird, harlequin ladybird, 10-spot ladybird"),
]
def kingfisher_list():
    return ('<div class="kf-list">' + "".join(
        f'<details><summary>{esc(h)} ({len(v.split(", "))})</summary><p>{esc(v)}.</p></details>' for h, v in KINGFISHER_LIST)
      + '<p class="note">Species list: The Kingfisher Project volunteers, <a href="https://kingfisherproject.ie/biodiversity/" rel="noopener">kingfisherproject.ie/biodiversity</a>, used with thanks. It is a volunteer record of what has been seen at the hub, with no dates or survey method given.</p></div>')

WILDLIFE = [
 ("Where the wildlife is", [
   wfig("tymon-2", "tymon-1"),
   "Almost everything that has been recorded lives on the open stretch of the river, through Tymon North, Tymon Park, Whitehall Park and Ravensdale Park. From Kimmage down, the Poddle runs mostly in walls and culverts, and very little has been found there.",
   "Most of what we know comes from the ecologists who surveyed the river for the River Poddle Flood Alleviation Scheme between 2018 and 2022. Their reports are in the scheme’s planning file, and they are listed at the bottom of this page."]),
 ("The water", [
   "Like most urban watercourses, the Poddle suffers from pollution. When the Environmental Protection Agency sampled it at Priory Road, Kimmage, in 2007, it scored Q3 on the EPA’s scale, which means moderately polluted, and samples taken at four sites in 2020 gave the same score. The small creatures living in the riverbed were the hardier kinds, such as leeches, midge larvae, water hoglice and small snails, rather than the mayflies and stoneflies of the cleanest mountain streams.",
   "The city and county councils are working hard to address that. As part of the flood scheme, an integrated constructed wetland is being created in Tymon Park: a series of planted ponds that cleans the water naturally as it passes through, with the aim of bringing it up to a “good” standard.",
   "Pollution is an old problem for the Poddle. In the 18th century the mills along its banks had already turned it into what Whitelaw and Walsh called “an immense sewer”, and there are accounts of cattle and horses dying after drinking from it."]),
 ("Fish", [
   wfig("stickleback"),
   "The only fish caught when the river was electrofished in August and September 2020 was the three-spined stickleback. There were hundreds at Whitehall Park, but only five to ten at each of the other sites. Inland Fisheries Ireland says minnows live in the river too.",
   "There are no trout, salmon or eels. Inland Fisheries Ireland told the engineers that the Poddle is “not a salmonid river”. The 2020 survey found that the gravel beds should suit young brown trout and eels, and said their absence “suggests that there are barriers to fish movement”: the culverts, and the syphon that carries the river under the Grand Canal."]),
 ("Otters", [
   wfig("otter"),
   "The otter is the river’s good-news story. In the surveys of 2018 and 2019, the ecologists found “no otter holts, nor any other evidence of otter”. Then in September 2020 a holt was found in Tymon North.",
   "A survey in February 2021 recorded 11 signs of otters, including droppings (called spraints) and two holts, one in use. Fish scales from roach were found near Kimmage Cross Roads, possibly left by an otter, but no other signs were found below Tymon North. The ecologists described it as “a natural colonisation of the river by otters”.",
   "The Poddle is still a minor otter river. A study of Dublin’s rivers for Dublin City Council found many more signs on the Dodder and the Tolka, and said the Poddle and the Camac “appeared to support far fewer otters”."]),
 ("Bats, badgers and other mammals", [
   wfig("pipistrelle"),
   "Bats feed along the river and over the Tymon lakes. Surveys in 2018 and 2019 recorded the common pipistrelle, which was active all night, the soprano pipistrelle, including at Mount Argus, and Leisler’s bat, Ireland’s largest. A bat that was probably a Daubenton’s, which hunts insects just above the water, was also picked up over Tymon. Most activity was over the reedbeds at the edge of Tymon Lake. Old trees in Mount Argus Park and the grounds of Kimmage Manor could make good roosts.",
   "Badgers have setts in Tymon North. Their exact location is kept out of the reports to protect them.",
   "Hedgehogs, pygmy shrews and stoats have been recorded in the surrounding area and may use the river banks, though none were seen in the surveys."]),
 ("Birds", [
   wfig("swan"),
   "The Tymon lakes are the best place for birds on the river. Ecologists counted 19 kinds of waterbird there in early 2018, and 2,616 birds over eight visits in the winter of 2021–22. The commonest are black-headed gulls, common gulls, herring gulls, mallard, moorhens, coots, mute swans, tufted ducks, little grebes and teal. Wigeon, shoveler and snipe have also been seen.",
   "Mute swans, mallard, coots and moorhens nest around the ponds. In April 2022 a swan was sitting on a nest in the reedbed at the south-east corner of Tymon Lake. The flood scheme’s plans include floating nesting platforms for the lake.",
   "Grey herons and little egrets fish in the river and the ponds, and grey wagtails feed along the stream. A water rail was reported in the Tymon reedbeds in the winter of 2021–22, a new record that the ecologists rated of county importance. The flood scheme surveys saw no kingfishers or dippers, though both live on the Dodder nearby. Since then, volunteers at the Kingfisher Project in Kimmage have recorded both at their hub beside the river (see below).",
   wfig("heron", "egret", "grey-wagtail"),
   '<figure class="fig"><img src="img/wild-tymon-heron.jpg" alt="A grey heron standing at the edge of the lake in Tymon Park, west of the M50, among autumn reflections" loading="lazy"><figcaption>A grey heron (right, at the water’s edge) on the lake in Tymon Park, west of the M50, November 2026. Photo: poddle.ie.</figcaption></figure>',
   "Tymon Park used to be an important feeding ground for Brent geese, which fly in from Arctic Canada for the winter: about 1,200 were reported in 2008 and 700 in 2009. Disturbance by dogs has largely stopped this, and only a few have been seen since. An Taisce argued that the flood scheme’s report played them down."]),
 ("Frogs, newts and insects", [
   "Common frogs and smooth newts probably breed in the ponds at Tymon Park and Mount Argus, although the surveys did not find any. Dragonflies, including the brown rod dragonfly, hunt over the Tymon lakes, and the meadows and reedbeds hold a wide variety of insects."]),
 ("The Kingfisher Project, Kimmage", [
   "The Kingfisher Project is a community nature hub on the banks of the Poddle at Blarney Park Allotments in Kimmage, Dublin 12, reached by the laneway opposite Pickles café. Its volunteers grow food, compost, sow wildflowers and help local households make their gardens friendlier to nature through the PIXEL Garden Initiative.",
   "They also keep a record of the wildlife they see. Between them they have noted more than a hundred species at the hub, including kingfisher, dipper, peregrine falcon, little egret, three kinds of bat and dozens of bees, butterflies and moths. The kingfisher that gives the project its name has been seen there too.",
   "Everyone is welcome to visit the hub on Wednesday and Saturday mornings, between 10am and 12pm. Most of the day-to-day organising happens on WhatsApp, so the easiest way to get involved is to call in or get in touch through their website or Instagram.",
   '<p class="xlink"><a href="https://kingfisherproject.ie/" rel="noopener">kingfisherproject.ie →</a><br><a href="https://www.instagram.com/kingfisherprojectgrow/" rel="noopener">Instagram: @kingfisherprojectgrow →</a></p>',
   "<h3>What the volunteers have seen</h3>",
   kingfisher_list()]),
 ("Plants", [
   wfig("flowering-rush", "helleborine"),
   "In the river itself grow watercress, spiked water-milfoil, pink water-speedwell, pondweed and green algae. Around Tymon Lake there are reedbeds of common reed and bulrush, with yellow iris, great willowherb, meadowsweet and purple-loosestrife. The meadow north and east of the lake is rich in wildflowers, including yellow-rattle, selfheal and what is probably a common spotted-orchid.",
   "Three rare plants have been found. Flowering rush, which is rare in Dublin, grows in the river below Tymon Lake, and the council has planted more at the Limekiln lakes. Galingale, a tall sedge, grows around Tymon Lake, in what may be its only wild site in Ireland, though it was probably brought in. And four stems of broad-leaved helleborine, a wild orchid, were found on bare ground near Fortfield Road.",
   "The woods of Tymon Park are mostly beech, poplar, ash, horse chestnut, willow, maple, sycamore and birch, with wet willow and alder woodland around some of the ponds.",
   "Three invasive plants have been recorded: giant rhubarb at Tymon Lake, which has since been removed, a small patch of Japanese knotweed in the north-west of Tymon Park, and Nuttall’s waterweed in the river channel."])]
WILDLIFE_SRC = [
 ("Flood scheme EIAR, Chapter 7: Biodiversity (NM Ecology, February 2020)", "https://www.pleanala.ie/publicaccess/EIAR-NIS/306725/River%20Poddle%20FAS/Part%203%20EIAR/Volume%202%20EIAR/Part%20II/7.%20Biodiversity.pdf"),
 ("Electrofishing survey and Q-value analysis (AQUAFACT, 2020)", "https://www.poddlefas.ie/_fileupload/Appendix%206%20Electrofishing%20Survey%20&%20Q%20Value%20Analysis/Appendix%206_%20River%20Poddle%20Electrofishing%20Report%20&%20Q%20Value%20Analysis.pdf"),
 ("Winter bird and mammal surveys, including the 2021 otter survey (NM Ecology, April 2022)", "https://www.poddlefas.ie/_fileupload/RFI%20Attachment%20no_%202%20Wintering%20Birds%20&%20Mammals%20Report.pdf"),
 ("The Kingfisher Project: species recorded by volunteers at the Kimmage hub", "https://kingfisherproject.ie/biodiversity/"),
 ("The Echo: study of Dublin’s waterways finds 200 signs of otters", "https://www.echo.ie/?p=119981"),
 ("Ask About Ireland: wildlife of the lakes in South Dublin’s parks", "https://askaboutireland.ie/reading-room/environment-geography/flora-fauna/wildlife-of-the-parks-of-/lakes-and-lakesides"),
 ("Dublin Inquirer: residents debate the environmental impact of the flood scheme (March 2020)", "https://www.dublininquirer.com/residents-debate-environmental-impact-of-a-plan-to-build-flood-defences-on-the-river-poddle/"),
]
wild = (f'<article class="wrap page">'
  f'<header class="page-head"><p class="kicker">Nature</p><h1>Wildlife of the Poddle</h1>'
  f'<p class="dek">Otters, bats, herons and a rare orchid: what lives along Dublin’s hidden river.</p></header>'
  f'<aside class="brief"><strong>In brief</strong><p>Like most urban watercourses, the Poddle has suffered from pollution, and the councils are working hard to improve it. Sticklebacks and minnows live in the river, otters have moved into its upper reaches since 2020, bats hunt along it, and the lakes at Tymon Park hold swans, herons, egrets and rare plants.</p></aside>'
  f'<div class="page-grid solo"><div class="text">'
  + "\n".join(f'<section id="{slug_id(h)}"><h2>{esc(h)}</h2>{"".join(para(p) for p in ps)}</section>' for h, ps in WILDLIFE)
  + '<section class="watch"><h2>Sources</h2><p class="note">These surveys were done for the River Poddle Flood Alleviation Scheme, except where noted. Records are of what the surveyors saw on the days they visited, so other animals and plants may well be there.</p><ul>'
  + "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in WILDLIFE_SRC)
  + '</ul></section>'
  f'<p class="xlink"><a href="tymon.html">Walk the river: Tymon Park →</a></p></div></div></article>')
write("wildlife.html", shell("wildlife", f"Wildlife of the Poddle · {SITE}",
      "Otters, bats, herons, sticklebacks and rare plants: what lives along the River Poddle in Dublin, from the flood scheme’s ecology surveys.",
      wild, "wildlife.html", article=True))

# Media: build_media.py (along the river, by date, by theme; Dec 2026)
exec(open(os.path.join(OUT, "build_media.py"), encoding="utf-8").read())

# About & News (Dec 2026): news articles from build_news.py, then the About text and contact
exec(open(os.path.join(OUT, "build_news.py"), encoding="utf-8").read())
about = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">About &amp; News</p><h1>About &amp; News</h1>
<p class="dek">News from the river, and about this personal project tracing the Poddle from Tallaght to the Liffey.</p></header>
<section id="news"><h2>News</h2>{NEWS_LIST}</section>
<section id="about"><h2>About this site</h2><p>As an engineer with an interest in both history and how things work, the Poddle has long been a fascination of mine. I hope you have enjoyed these pages, and if you get a chance to <a href="shop.html">support the page</a> to keep it alive and free, that would be amazing.</p></section>
<section id="contact"><h2>Get in touch</h2>
<ul>
<li>We would love to hear more interesting facts and stories about the Poddle, so please share them.</li>
<li>We are available to give talks and share what we know, so please reach out if you would like to organise one. Teachers, there are free class ideas on the <a href="schools.html">teachers’ page</a>.</li>
<li>There is a great deal of information about the Poddle, and much of it conflicts. If you spot something wrong, please let us know.</li>
</ul>
<p>To get in touch, please email <a href="mailto:hello@poddle.ie">hello@poddle.ie</a>.</p></section>
</div>'''
write("about.html", shell("about", f"About & News · {SITE}", "News from the River Poddle, and about poddle.ie, a free local-history site on Dublin’s hidden river. Send corrections, memories and photographs.", about, "about.html"))
write("thanks.html", shell("thanks", f"Thank you · {SITE}", "Message sent.", '<div class="wrap page narrow"><header class="page-head"><h1>Thank you</h1><p class="dek">Your message has been sent. We will be in touch if a reply is needed.</p></header><p><a href="index.html">Back to the home page</a></p></div>', "about.html", noindex=True))

# ---------------------------------------------------------------- teachers and privacy
# Free starter workbook (Dec 2026): The Secret River at all three levels, a plain
# PDF download with no sign-up or email. The other workbooks stay on sale (Payhip).
# The PDFs in workbooks/ carry a "Free edition" copyright line on the cover.
FREE_WB = dict(slug="the-secret-river", title="The Secret River", files=[
  ("J", "1st and 2nd class", "workbooks/the-secret-river-1st-2nd-class-free.pdf"),
  ("M", "3rd and 4th class", "workbooks/the-secret-river-3rd-4th-class-free.pdf"),
  ("U", "5th and 6th class", "workbooks/the-secret-river-5th-6th-class-free.pdf")])

def free_link(lv, label, href, cls="buy"):
    return (f'<a class="{cls}" href="{href}" download data-goatcounter-click="free-secret-river-{lv}" '
            f'data-goatcounter-title="Free workbook: The Secret River ({label})">'
            f'<span>{esc(label)}</span><b>Free</b></a>')

def free_panel(where):
    links = "".join(free_link(lv, lb, h) for lv, lb, h in FREE_WB["files"])
    return (f'<section class="free-wb" id="free-workbook"><span class="cover"><img src="img/shop/{FREE_WB["slug"]}.jpg" alt="Cover of {FREE_WB["title"]}" loading="lazy" width="520" height="736"></span>'
            f'<div><p class="kicker">Free workbook</p><h2>Start with {FREE_WB["title"]}</h2>'
            f'<p>A first look at Dublin’s hidden river: where it rises, where it runs and why the city grew beside it. Fact pages, an old source to read, a flood-in-a-tray experiment and a quiz, with notes for the teacher and an answer key. 14 pages, A4.</p>'
            f'<p>It is free at all three levels. Download the PDF, print as many copies as you need for your class or school, and share it with colleagues. No sign-up and no email needed.</p>'
            f'<div class="buys free" role="group" aria-label="Download {FREE_WB["title"]} free">{links}</div>'
            + (f'<p class="small">Liked it? There are six more <a href="shop.html">workbooks</a> on walks, mills, floods and a city-centre treasure hunt, from €4.</p>' if where == "schools" else
               f'<p class="small">Try it in class or at home first. If it works for you, the other six workbooks below are €4 each.</p>')
            + '</div></section>')

# For teachers: free classroom use of the site, pages suggested by class level.
# Linked from the footer, the shop and the schools email (poddle.ie/schools).
SCHOOL_LEVELS = [
 ("1st and 2nd class", "Where is the river?", [
   ("map.html", "The map", "find the school, then follow the blue line to the Liffey"),
   ("wildlife.html", "Wildlife", "otters, swans, herons and sticklebacks"),
   ("tymon.html", "Tymon Park", "the river out in the open, with lakes and ducks")]),
 ("3rd and 4th class", "How did the river shape our area?", [
   ("walk.html", "The river walk", f"{NUMWORD[WALK_TOTAL]} stops from Tallaght to the Liffey, with photos"),
   ("dubh-linn.html", "Dubh Linn", "the black pool that gave Dublin its name"),
   ("mills.html", "The mills", "how the river powered the city for seven centuries")]),
 ("5th and 6th class", "Why does it matter now?", [
   ("history.html", "The history", "from Dubh Linn to medieval diversions and the 1719 Act"),
   ("floods.html", "Floods and the flood scheme", "six centuries of flooding and the works to stop it"),
   ("river-data.html", "Live data", "today’s river levels and the flood maps")]),
]
SCHOOL_IDEAS = [
 "Find your school on the <a href=\"map.html\">map</a> and trace the river from there to the sea. Is it above ground or below it near you?",
 "Compare the 1848 Ordnance Survey map on the <a href=\"walk.html\">river walk</a> with today’s streets on the <a href=\"map.html\">map</a>. What has changed, and what is still there?",
 "Check the <a href=\"river-data.html\">live river levels</a> after a wet weekend, and talk about why the river rises so fast in a city of roofs and roads.",
 "Pick a <a href=\"mill-sites.html\">mill site</a> near the school and find out what was made there and what stands there now.",
 "Make a wildlife list for the river from the <a href=\"wildlife.html\">wildlife page</a>, then look for the same birds in a local park.",
]
schools = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">For teachers</p><h1>Teaching the Poddle</h1>
<p class="dek">Dublin’s hidden river runs from Tallaght to the Liffey, past or under many of south Dublin’s schools. Everything on this site is free to use in class, with no sign-up.</p></header>
<aside class="brief"><strong>In brief</strong><p>The Poddle makes a ready-made local study for SESE history and geography: local history, rivers and water, change over time and caring for the environment. It also suits the Green-Schools Water theme.</p></aside>
''' + free_panel("schools") + f'''<section id="by-class"><h2>Pages for each class</h2>
<div class="levels-grid">''' + "".join(
  f'<div class="level"><h3>{esc(cl)}</h3><p class="note">{esc(q)}</p><ul>'
  + "".join(f'<li><a href="{h}">{esc(t)}</a>: {esc(d)}</li>' for h, t, d in pages) + '</ul></div>'
  for cl, q, pages in SCHOOL_LEVELS) + '''</div></section>
<section id="ideas"><h2>Ideas for the classroom</h2><ul>''' + "".join(f'<li>{i}</li>' for i in SCHOOL_IDEAS) + f'''</ul></section>
<section id="curriculum"><h2>Where it fits</h2><ul>
<li><strong>History:</strong> local studies, and working with evidence such as old maps, photographs and written accounts.</li>
<li><strong>Geography:</strong> rivers and the natural environment, and how a city was built over a river.</li>
<li><strong>Environmental awareness and care:</strong> pollution, wildlife and keeping homes safe from flooding.</li>
<li><strong>Green-Schools:</strong> a local river study for the Water theme.</li>
</ul></section>
<section id="walks"><h2>Visiting the river</h2>
<p>The river is open to the air through Tymon Park, Whitehall Park and Ravensdale Park, and these are the best places to see it with a class. From Kimmage down it runs mostly in walls and culverts, though you can still follow its route through the streets.</p>
<p>Two ready-made school walks give a route, stops, things to look for and activities:</p>''' + walk_cards() + '''
<p class="note">Please plan any visit under your school’s own outings policy. Keep children back from the water’s edge, and never go near culvert openings or grilles.</p></section>
<section id="workbooks"><h2>Workbooks, talks and walks</h2>
<p>As well as the free <a href="#free-workbook">Secret River</a>, there are six more <a href="shop.html">activity workbooks</a> about the river, each at three levels: 1st and 2nd class, 3rd and 4th class, and 5th and 6th class. They cost €4 each, and sales help keep this site free.</p>
<p>There is also an <a href="poster.pdf" target="_blank" rel="noopener">A4 poster</a> (PDF) for a classroom or staffroom wall.</p>
<p>The project also offers talks and guided walks for schools and groups. Please <a href="about.html#contact">get in touch</a> to arrange one, or to ask about anything on the site.</p></section>
</div>'''
write("schools.html", shell("schools", f"For teachers · {SITE}",
      "Free classroom resources on the River Poddle, Dublin’s hidden river: pages for 1st to 6th class, classroom ideas and curriculum links for SESE history and geography.",
      schools, ""))

privacy = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Privacy</p><h1>Privacy notice</h1>
<p class="dek">This site collects as little as it can. Here is what is kept, why, and how to ask for it to be removed.</p></header>
<section><h2>Who runs this site</h2><p>poddle.ie is a personal, non-commercial local-history project based in Dublin. You can contact the project by emailing <a href="mailto:hello@poddle.ie">hello@poddle.ie</a>.</p></section>
<section><h2>Visitor counts</h2><p>The site counts visits with <a href="https://www.goatcounter.com" rel="noopener">GoatCounter</a>. It uses no cookies and does not track you across sites. It records which page was viewed, the site you came from, your browser and screen size and your country. Your IP address is not stored. There is no advertising on this site.</p></section>
<section><h2>Messages you send</h2><p>If you email the project, your name, email address and message are used only to reply to you, and deleted when no longer needed, usually within a year.</p></section>
<section><h2>Buying a workbook</h2><p>Workbooks are sold through <a href="https://payhip.com" rel="noopener">Payhip</a>, which handles payment and delivery under its own privacy policy. Payhip shares your name, email address and what you bought with the project, so it can help with any problem with your order. The project never sees your card details. The free workbook downloads straight from this site, with no sign-up, and nothing is asked or kept. The checkout opens on the shop page itself, so that page loads a small script from Payhip; other pages do not.</p></section>
<section><h2>Schools</h2><p>The project may email a school’s published office address to tell it about this free resource. It keeps the school’s name, its published email address and the principal’s name, because telling local schools about a free local-history resource is a legitimate interest, and the impact on them is small. Each email says how to opt out, and if a school asks not to be contacted again, the project keeps a note of that so it never is. The other details are deleted after a year if there is no reply.</p></section>
<section><h2>Other sites</h2><p>The maps load street tiles from OpenStreetMap and the text uses Google Fonts, so your browser connects to those services to fetch them. Links to Facebook, Instagram, YouTube and other sites take you to services with their own privacy policies.</p></section>
<section><h2>Your rights</h2><p>You can ask to see, correct or delete anything the project holds about you, or object to its use, by emailing <a href="mailto:hello@poddle.ie">hello@poddle.ie</a>. If you are unhappy with how your data has been handled, you can complain to the <a href="https://www.dataprotection.ie" rel="noopener">Data Protection Commission</a>.</p>
<p class="note">Last updated November 2026.</p></section>
</div>'''
write("privacy.html", shell("privacy", f"Privacy · {SITE}", "How poddle.ie handles visitor counts, contact messages, workbook orders and emails to schools.", privacy, ""))
# ---------------------------------------------------------------- shop / support
# Hosted checkout links. The site is static, so everything is sold off-site:
# workbooks through a digital-download shop, t-shirts through print on demand.
# Empty string = not signed up yet; the page then shows "Coming soon".
SHOP = dict(
  downloads="https://payhip.com/ThePoddle",
  tees="https://poddle.myspreadshop.ie/",   # Spreadshop (Spreadshirt), printed to order
  price_single="€4",
  price_pack="€9",
  price_all="€25",
)
LEVELS = [("J", "1st and 2nd class", "ages 6 to 8"), ("M", "3rd and 4th class", "ages 8 to 10"), ("U", "5th and 6th class", "ages 10 to 12")]
WORKBOOKS = [
 ("The Secret River", "the-secret-river", "A first look at Dublin’s hidden river: where it rises, where it runs and why the city grew beside it. Fact pages, a historical source, a flood-in-a-tray experiment and a quiz."),
 ("Hunt for the Hidden River", "treasure-hunt", "A treasure hunt through the city centre. Solve a clue at each of six stops, collect the letters, and spell the secret word."),
 ("Walk the Hidden River", "walking-tour", "A self-guided walk along the Poddle’s buried course, from Blackpitts to the Liffey: seven stops, about 2.5 km, with something to look for at each."),
 ("Mill Detectives", "mill-detectives", "Water power and the mills that lined the Poddle, with a waterwheel to build from card and a paper plate, and test with a jug of water."),
 ("Flood Defenders", "flood-defenders", "Why the Poddle floods and how Dublin is keeping homes dry, with hands-on experiments and a flood defence to design."), ("Tymon Park River Walk", "tymon-walk", "A walk beside the open river in Tymon Park: the lake and its birds, the flood gate and the wetland that cleans the water, with a bird tally to fill in."),
 ("The Mill Road Walk", "mill-road-walk", "A walk from Kimmage to Harold’s Cross through the old mill country, past the Stone Boat and Mount Argus to the siphon under the Grand Canal."),
]

def shop_btn(url, label, ghost=False):
    if url:
        return f'<a class="btn{" ghost" if ghost else ""}" href="{url}" target="_blank" rel="noopener noreferrer">{esc(label)}</a>'
    return '<span class="btn soon" aria-disabled="true">Coming soon</span>'

# Payhip product codes: the part after payhip.com/b/ in each product's link.
# Buttons open Payhip's checkout over this page (payhip.js); without a code they
# fall back to the store front. Codes from Mark's store, 7 Nov 2026.
PAYHIP = {
  "the-secret-river": dict(J="p6kGx", M="82dyc", U="i5kzG", pack="1USgz"),
  "treasure-hunt": dict(J="XKp8c", M="kPIb0", U="VOMJs", pack="8SuWB"),
  "walking-tour": dict(J="581V3", M="16urc", U="3yxiO", pack="7grTS"),
  "mill-detectives": dict(J="VoDPH", M="cSQvg", U="lWoyb", pack="L2XQh"),
  "flood-defenders": dict(J="Ikn43", M="03IBS", U="9sdEo", pack="QjHg7"),
  "tymon-walk": dict(J="3YKip", M="ov2hM", U="Vk0Xw", pack="j6MT2"),
  "mill-road-walk": dict(J="2Pt9s", M="y0sdG", U="Myc9O", pack="JmWAi"),
  "complete-set": "UFrNf",
}
SHORT_LV = {"J": "1st–2nd", "M": "3rd–4th", "U": "5th–6th"}

def buy_btn(code, label, price, cls="buy"):
    if code:
        href = f"https://payhip.com/b/{code}"
        extra = f' class="{cls} payhip-buy-button" data-theme="none" data-product="{code}"'
    elif SHOP["downloads"]:
        href, extra = SHOP["downloads"], f' class="{cls}"'
    else:
        return '<span class="btn soon" aria-disabled="true">Coming soon</span>'
    return (f'<a href="{href}"{extra} target="_blank" rel="noopener noreferrer">'
            f'<span>{esc(label)}</span><b>{price}</b></a>')

def wb_card(n, img, d):
    codes = PAYHIP.get(img, {})
    if img == FREE_WB["slug"]:
        links = "".join(free_link(lv, SHORT_LV[lv] + " class", h) for lv, _, h in FREE_WB["files"])
        return (f'<li class="is-free"><span class="cover"><img src="img/shop/{img}.jpg" alt="Cover of {esc(n)}" loading="lazy" width="520" height="736"></span>'
                f'<span class="wb-t"><strong>{esc(n)} <em class="free-tag">Free</em></strong><span class="wb-d">{esc(d)}</span></span>'
                f'<span class="buys" role="group" aria-label="Download {esc(n)} free">{links}</span></li>')
    btns = "".join(buy_btn(codes.get(k, ""), SHORT_LV[k] + " class", SHOP["price_single"]) for k, _, _ in LEVELS)
    pack = buy_btn(codes.get("pack", ""), "All three levels", SHOP["price_pack"], "buy pack")
    return (f'<li><span class="cover"><img src="img/shop/{img}.jpg" alt="Cover of {esc(n)}" loading="lazy" width="520" height="736"></span>'
            f'<span class="wb-t"><strong>{esc(n)}</strong><span class="wb-d">{esc(d)}</span></span>'
            f'<span class="buys" role="group" aria-label="Buy {esc(n)}">{btns}{pack}</span></li>')

wb_cards = "".join(wb_card(n, img, d) for n, img, d in WORKBOOKS)
set_code = PAYHIP["complete-set"]
set_btn = (f'<a class="btn payhip-buy-button" data-theme="none" data-product="{set_code}" href="https://payhip.com/b/{set_code}" target="_blank" rel="noopener noreferrer">Get the complete set · {SHOP["price_all"]}</a>'
           if set_code else shop_btn(SHOP["downloads"], f'Get the complete set · {SHOP["price_all"]}'))

shop_page = f'''<section class="shop-hero"><div class="wrap shop-hero-in">
 <div class="shop-hero-text">
  <p class="kicker">Support this site</p>
  <h1>Workbooks for curious kids</h1>
  <p class="lede">Everything on this site is free, and it will stay that way, with no paywall and no adverts. If you would like to help with the hosting and the hours spent in the archives, buy a workbook. It is the whole business model.</p>
  <ul class="facts"><li><strong>21</strong><span>workbooks, 1st to 6th class</span></li><li><strong>A4</strong><span>PDFs to print at home or school</span></li><li><strong>{SHOP["price_single"]}</strong><span>each, with packs and a full set</span></li></ul>
  <p class="cta"><a class="btn" href="#free-workbook">Get the free workbook</a><a class="btn ghost" href="#workbooks">Browse the workbooks</a><a class="btn ghost" href="#complete-set">The complete set</a></p>
 </div>
 <figure class="shop-hero-fig"><img src="img/shop/complete-set.webp" alt="The five Poddle workbook covers fanned out" width="1200" height="600"></figure>
</div></section>
<div class="wrap page">
{free_panel("shop")}
<section class="shop-sec" id="workbooks"><div class="sec-head"><p class="kicker">The workbooks</p><h2>Seven stories of the river, three levels each</h2>
<p class="dek">Original writing and artwork about Dublin’s hidden river. Each comes in versions for 1st and 2nd class, 3rd and 4th class, and 5th and 6th class, with notes for the adult, curriculum links and an answer key. One copy covers your own family or one classroom.</p></div>
<ul class="wb">{wb_cards}</ul>
<p class="small buy-note">Pick a class level to buy one workbook, or “All three levels” for the pack. Checkout opens on this page, and your PDF arrives straight away by download and email. The Secret River is free: its buttons download the PDF directly.</p></section>
<section class="set-panel" id="complete-set"><figure><img src="img/shop/complete-set.webp" alt="The complete set of Poddle workbooks" loading="lazy" width="1200" height="600"></figure>
<div><p class="kicker">Best value</p><h2>The complete set</h2><p>All twenty-one workbooks for {SHOP["price_all"]}. It’s a ready-made local-history programme for a whole school, a teacher with several classes, or a family who wants the lot.</p>
<p class="cta">{set_btn}</p><p class="small">Paid securely by card or PayPal through Payhip. Your download arrives straight away.</p></div></section>
<section class="shop-sec tee" id="t-shirts"><div class="sec-head"><p class="kicker">T-shirts</p><h2>Poddle t-shirts</h2>
<p class="dek">Navy shirts for adults with the arch and Poddle.ie on the chest, and on the back either the river’s whole course from Tallaght to the Liffey, solid where it runs open and dotted where it runs underground, or the big Poddle arch. For children, a Hidden River Detective shirt and a Poddle Explorer badge with a mill wheel. Each one is printed when you order it, so nothing is wasted.</p></div>
<figure class="tee-fig"><img src="img/shop/tshirts.webp" alt="Five Poddle t-shirts: the navy adult shirt’s chest logo, its two back designs (the river line and the arch), and the yellow and blue children’s shirts" loading="lazy" width="2000" height="560"></figure>
<p class="cta">{shop_btn(SHOP["tees"], "See the t-shirts")}</p>
<p class="small">Sold and posted by Spreadshop, which prints European orders in the EU, so there are no customs charges for Irish buyers.</p></section>
<section class="shop-sec"><div class="sec-head"><h2>Other ways to help</h2></div>
<ul class="help">
<li><strong>Tell us what we have wrong.</strong> Corrections and local memories are worth more to this site than money. <a href="about.html#contact">Get in touch</a>.</li>
<li><strong>Share the site</strong> with a school, a history group or anyone who walks over the river without knowing it.</li>
<li><strong>Book a talk or a walk</strong> for your group.</li>
</ul></section>
</div>'''
shop_page += '\n<script src="https://payhip.com/payhip.js" defer></script>'
write("shop.html", shell("shop", f"Workbooks and t-shirts · {SITE}", "Workbooks about Dublin’s hidden river for 1st to 6th class. Every sale helps keep this local-history site free.", shop_page, "shop.html"))

exec(open(os.path.join(OUT, "build_extra.py"), encoding="utf-8").read())
exec(open(os.path.join(OUT, "build_walks.py"), encoding="utf-8").read())
# Sister sections for other rivers (rivers/<river>/, built into /<river>/), Dec 2026.
exec(open(os.path.join(OUT, "build_rivers.py"), encoding="utf-8").read())

# 404 page, sitemap and robots.txt (after build_extra so its pages are listed)
write("404.html", shell("404", f"Page not found · {SITE}", "This page could not be found.",
      '<div class="wrap page narrow"><header class="page-head"><h1>Page not found</h1><p class="dek">This page has gone underground, like the river.</p></header>'
      '<p><a href="/">Back to the home page</a> or <a href="/walk.html">walk the river</a>.</p></div>', "", noindex=True)
      .replace('href="', 'href="/').replace('href="/http', 'href="http').replace('href="//', 'href="/').replace('href="/#', 'href="#')
      .replace('src="', 'src="/').replace('src="/http', 'src="http'))
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f'<url><loc>{BASE if s == "index" else BASE + s + ".html"}</loc></url>\n' for s in SITEMAP) + '</urlset>\n')
# Site search (Nov 2026): search.html + search.js read search-index.json, built here from every indexed page.
write("search.html", shell("search", f"Search · {SITE}", "Search the whole poddle.ie site: the river walk, history, people, wildlife, maps and sources.",
      '<div class="wrap page narrow"><header class="page-head"><p class="kicker">Search</p><h1>Search the site</h1>'
      '<p class="dek">Look for a place, a street, a person or a word, anywhere on poddle.ie.</p></header>'
      '<form class="site-search" action="search.html" method="get" role="search"><label for="q">Search poddle.ie</label>'
      '<div><input id="q" name="q" type="search" autocomplete="off" placeholder="e.g. Kimmage mill, Swift, floods"><button type="submit">Search</button></div></form>'
      '<p id="search-status" class="small" role="status" aria-live="polite"></p><ol id="search-results" class="search-results"></ol>'
      '<noscript><p>Search needs JavaScript. You can also browse the <a href="walk.html">river walk</a> or the <a href="history.html">history</a>.</p></noscript></div>'
      f'<script src="search.js?v={ASSET_V}" defer></script>', "search.html"))

def _search_index():
    import html as _h
    skip = {"404", "search", "thanks"}
    docs = []
    for s in SITEMAP:
        if s in skip:
            continue
        fn = "index.html" if s == "index" else s + ".html"
        src = open(os.path.join(OUT, fn), encoding="utf-8").read()
        t = re.search(r"<title>(.*?)</title>", src, re.S)
        title = _h.unescape(t.group(1)).split(" · ")[0].strip() if t else s
        m = re.search(r'<main id="main">(.*)</main>', src, re.S)
        body = m.group(1) if m else ""
        body = re.sub(r"<(script|style|svg|noscript|nav)\b.*?</\1>", " ", body, flags=re.S)
        body = re.sub(r'<p class="crumb">.*?</p>', " ", body, flags=re.S)
        body = re.sub(r'<(nav|div) class="pn[^"]*".*?</\1>', " ", body, flags=re.S)
        parts = re.split(r'(<h2[^>]*>.*?</h2>)', body, flags=re.S)
        secs, cur_id, cur_h, buf = [], "", "", []
        def flush():
            txt = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", " ".join(buf)))).strip()
            if txt or cur_h:
                secs.append([cur_id, cur_h, txt])
        for p in parts:
            hm = re.match(r'<h2([^>]*)>(.*?)</h2>', p, re.S)
            if hm:
                flush(); buf = []
                im = re.search(r'id="([^"]+)"', hm.group(1))
                cur_id = im.group(1) if im else ""
                cur_h = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", "", hm.group(2)))).strip()
                if not cur_id:  # the id is usually on the wrapping <section>
                    prev = parts[parts.index(p) - 1] if parts.index(p) else ""
                    sm = re.findall(r'<section[^>]*id="([^"]+)"[^>]*>\s*$', prev)
                    cur_id = sm[-1] if sm else ""
            else:
                buf.append(p)
        flush()
        docs.append({"u": fn if s != "index" else "index.html", "t": title, "s": secs})
    write("search-index.json", json.dumps(docs, ensure_ascii=False, separators=(",", ":")))
_search_index()
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
print("built", len(STOPS) + len(HISTORY) + 4, "pages")
