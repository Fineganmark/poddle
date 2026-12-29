# Shared page builder for the London river drafts (Westbourne, Fleet), Dec 2026.
# Exec'd from each river's content.py, after it has set: RIVER (short name), FROM_TO, HERO_H1, HERO_LEDE (list of
# paragraphs), WALK_DEK, STOPS, UNDER (slugs of stops where the river is underground), HISTORY, HISTORY_DEK,
# SOURCES {key: (title, url)}, SOURCE_GROUPS [(heading, [keys])], STILL_TO_READ [str], LINE [(name, t, [(lat, lon), ...])],
# MAP_NOTE, and optionally FLOODS_LIST [(date, text, key)] + FLOODS_INTRO.
# These pages are drafts for a future "hidden rivers of London" site (Mark, 29 Dec 2026). Until then they sit
# hidden under poddle.ie (HIDDEN in config.py: noindex, no menu links from the Poddle pages, not in the sitemap).

def src(*keys):
    return "Source: " + "; ".join(SOURCES[k][0] for k in keys) + "."

for _i, _s in enumerate(STOPS):
    _s["n"] = _i + 1
    _s.setdefault("images", [])
_HAS_FLOODS = bool(globals().get("FLOODS_LIST"))

def _stop_li(s):
    under = ' class="under"' if s["slug"] in UNDER else ""
    return (f'<li{under}><a href="{s["slug"]}.html"><span class="n">{s["n"]:02d}</span>'
            f'<span class="t"><strong>{esc(s["name"])}</strong><em>{esc(s["place"])}</em>'
            f'<span class="d">{esc(s["teaser"])}</span></span></a></li>')

DRAFT_NOTE = ('<div class="wrap page narrow"><p class="note">This section is a draft for a future site on the hidden rivers of London. '
              'It is hidden from search engines and not linked from the rest of poddle.ie. Every fact is from a published source, listed on the '
              '<a href="sources.html">sources page</a>; the river line on the map is approximate. <a href="../index.html">Back to the River Poddle</a>.</p></div>')

HOME = (f'<section class="hero water"><div class="wrap hero-in"><div class="hero-text">'
        f'<p class="kicker">Draft · not public yet · {esc(FROM_TO)}</p><h1>{esc(HERO_H1)}</h1>'
        + "".join(f'<p class="lede">{p}</p>' for p in HERO_LEDE) +
        '<p class="cta home-cta"><a class="btn" href="walk.html">Walk the river</a><a class="btn" href="history.html">Read the history</a><a class="btn" href="map.html">Open the map</a></p>'
        '</div></div></section>' + DRAFT_NOTE)

WALK = (f'<div class="wrap page"><header class="page-head"><p class="kicker">The river walk · Draft</p><h1>{esc(FROM_TO)}, stop by stop</h1>'
        f'<p class="dek">{WALK_DEK} The <a href="map.html">map</a> shows the same stops on today’s streets.</p></header>'
        f'<div class="walk-grid"><ol class="line">{"".join(_stop_li(s) for s in STOPS)}</ol>'
        '<div class="walk-maps"><p class="note">Pictures along the walk are to come. Solid line: the river in the open. Dotted: underground.</p>'
        '<p class="xlink"><a href="map.html">Open the map →</a></p></div></div></div>')

def _tl(h):
    return (f'<li><a href="{h["slug"]}.html"><span class="when">{esc(h["when"])}</span>'
            f'<strong>{esc(h["name"])}</strong><span>{esc(h["teaser"])}</span></a></li>')
HISTORY_INDEX = (f'<div class="wrap page"><header class="page-head"><p class="kicker">History · Draft</p><h1>The {esc(RIVER)} through time</h1>'
                 f'<p class="dek">{HISTORY_DEK} Drawn from the sources on the <a href="sources.html">sources page</a>; where the record is thin we say so.</p></header>'
                 '<ol class="tl big">' + "".join(_tl(h) for h in HISTORY) + '</ol></div>')

if _HAS_FLOODS:
    _fl = "".join(f'<li><strong>{esc(d)}</strong> {esc(t)} <span class="note">({esc(SOURCES[k][0])})</span></li>' for d, t, k in FLOODS_LIST)
    FLOODS = (f'<div class="wrap page narrow"><header class="page-head"><p class="kicker">Floods · Draft</p><h1>Floods on the {esc(RIVER)}</h1>'
              f'<p class="dek">{FLOODS_INTRO}</p></header><h2>Known floods</h2><ul>{_fl}</ul>'
              + (f'<aside class="flag"><strong>To check</strong> {esc(FLOODS_FLAG)}</aside>' if globals().get("FLOODS_FLAG") else "") + '</div>')

def _ul(keys):
    return '<ul class="links plain">' + "".join(f'<li><a href="{SOURCES[k][1]}" rel="noopener">{esc(SOURCES[k][0])}</a></li>' for k in keys) + '</ul>'
assert set(k for _, ks in SOURCE_GROUPS for k in ks) == set(SOURCES), set(SOURCES) ^ set(k for _, ks in SOURCE_GROUPS for k in ks)
SOURCES_PAGE = (f'<div class="wrap page narrow"><header class="page-head"><p class="kicker">Sources · Draft</p><h1>Sources</h1>'
                f'<p class="dek">Books, articles and records about the {esc(RIVER)}, and what is still to read.</p></header>'
                + "".join(f'<section><h2>{esc(h)}</h2>{_ul(ks)}</section>' for h, ks in SOURCE_GROUPS)
                + '<section><h2>Maps</h2><ul class="links plain"><li>Street map © OpenStreetMap contributors. The river line is drawn by hand from the descriptions in these sources, so it is approximate.</li></ul></section>'
                + '<section><h2>Still to read</h2><ul class="links plain">' + "".join(f'<li>{esc(x)}</li>' for x in STILL_TO_READ) + '</ul></section></div>')

RIVER_LINE = [dict(n=n, t=t, w="river", c=[[la, lo] for la, lo in pts]) for n, t, pts in LINE]
STOPS_JS = [dict(n=s["n"], slug=s["slug"], name=s["name"], place=s["place"], teaser=s["brief"], lat=s["lat"], lon=s["lon"]) for s in STOPS]
MAPDATA = json.dumps(dict(river=RIVER_LINE, riverName="The " + RIVER, trimPanel=True, fitRiver=True, stops=STOPS_JS, oldmaps=[], dhmaps=[],
                          planning=[], portals={}, mills=[], works=[], gauges=[]), ensure_ascii=False)
MAP = (f'<div class="wrap page"><header class="page-head"><p class="kicker">Map · Draft</p><h1>The {esc(RIVER)} on today’s map</h1>'
       f'<p class="dek">The river from {esc(FROM_TO.split(" to ")[0])} to the Thames, with the {len(STOPS)} walk stops.</p></header>'
       f'<div class="map-shell"><div id="map" role="region" aria-label="Map of the {esc(RIVER)}"></div>'
       '<div id="layers" class="map-panel" aria-label="Choose what to show on the map"></div></div>'
       f'<details class="map-notes note" id="map-notes" open><summary>How the line was drawn</summary><p>{MAP_NOTE}</p><p>Street map © OpenStreetMap contributors.</p></details>'
       '<noscript><p>The map needs JavaScript. The stops are also listed on the <a href="walk.html">river walk page</a>.</p></noscript></div>'
       '<link rel="stylesheet" href="vendor/leaflet.css"><script src="vendor/leaflet.js"></script>'
       '<script>const DATA = ' + MAPDATA + ';</script>'
       '<script src="mapsafe.js?v=' + ASSET_V + '"></script><script src="flow.js?v=' + ASSET_V + '"></script><script src="map.js?v=' + ASSET_V + '"></script>')

_R = f"River {RIVER} (draft)"
PAGES = [
 ("index", f"The River {RIVER}, London (draft)", f"Draft of a hidden rivers of London section on the River {RIVER}, {FROM_TO}.", HOME),
 ("walk", f"The river walk · {_R}", f"Walk the River {RIVER} in {len(STOPS)} stops, {FROM_TO}.", WALK),
 ("map", f"Map of the {_R}", f"Map of the River {RIVER}, with the walk stops.", MAP),
 ("history", f"History · {_R}", f"The history of the River {RIVER}.", HISTORY_INDEX),
]
if _HAS_FLOODS:
    PAGES.append(("floods", f"Floods on the {_R}", f"Known floods on the River {RIVER}.", FLOODS))
PAGES.append(("sources", f"Sources for the {RIVER} pages (draft)", f"Where the facts on the River {RIVER} pages come from.", SOURCES_PAGE))
for _i, _s in enumerate(STOPS):
    _prev = (STOPS[_i - 1]["slug"], STOPS[_i - 1]["name"]) if _i else None
    _next = (STOPS[_i + 1]["slug"], STOPS[_i + 1]["name"]) if _i + 1 < len(STOPS) else None
    _body = article(_s, f'Stop {_s["n"]} of {len(STOPS)} <span>·</span> {esc(_s["place"])} <span>·</span> Draft', _prev, _next, ("walk.html", "The river walk"), top_nav=True)
    PAGES.append((_s["slug"], f'{_s["name"]} · {_R}', _s["teaser"], _body))
for _i, _h in enumerate(HISTORY):
    _h.setdefault("images", [])
    _prev = (HISTORY[_i - 1]["slug"], HISTORY[_i - 1]["name"]) if _i else None
    _next = (HISTORY[_i + 1]["slug"], HISTORY[_i + 1]["name"]) if _i + 1 < len(HISTORY) else None
    _body = article(_h, f'History <span>·</span> {esc(_h["when"])} <span>·</span> Draft', _prev, _next, ("history.html", "History"))
    _body = _body.replace("<span>Upstream</span>", "<span>Earlier</span>").replace("<span>Downstream</span>", "<span>Later</span>")
    PAGES.append((_h["slug"], f'{_h["name"]} · {_R}', _h["teaser"], _body))
