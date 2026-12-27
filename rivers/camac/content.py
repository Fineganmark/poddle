# The River Camac: pages for build_rivers.py (Dec 2026). DRAFT, hidden (see config.py).
# PAGES: (slug, title, description, body HTML). Links are written as if the page sat at
# the top level: "index.html" is this river's home, "shop.html" the shared shop.

# Planned walk stops, source to Liffey (plan: Camac, Swan and Dodder sections, 27 Dec 2026). Not yet researched.
# (name, short note, lat, lon). Pins sit on the river line nearest the place (OpenStreetMap, 27 Dec 2026);
# Kilmateed is approximate (no named feature in OSM), pinned where the river passes under the N7.
PLANNED_STOPS = [
 ("Mount Seskin and the Slade of Saggart", "The source, and a glacial meltwater channel.", 53.2492, -6.42439),
 ("Saggart and Kingswood", "Paper mills, and the N7 crossing.", 53.27851, -6.45197),
 ("Kilmateed", "Mill ponds. Position approximate.", 53.30527, -6.42275),
 ("Corkagh Park", "Gunpowder mills, now a park.", 53.3115, -6.41955),
 ("Clondalkin village", "The round tower, and the Clondalkin and Leinster paper mills.", 53.32343, -6.39484),
 ("Bluebell, Robinhood and Lansdowne Valley", "", 53.32937, -6.34593),
 ("Drimnagh", "", 53.33147, -6.32879),
 ("Inchicore", "The tunnel under the Grand Canal, the railway works, Goldenbridge.", 53.33657, -6.32467),
 ("Richmond Park and Grattan Crescent", "", 53.34132, -6.31733),
 ("Kilmainham Mill", "A flour mill of about 1800, later a fulling mill; bought by Dublin City Council in 2018.", 53.34136, -6.30658),
 ("Kilmainham", "The Gaol, the Royal Hospital and Bow Bridge.", 53.34226, -6.29676),
 ("Heuston", "Culverted under the station (1846) into the Liffey.", 53.347, -6.29261),
]

_stops = "".join(f"<li><strong>{esc(n)}</strong>{(' ' + esc(t)) if t else ''}</li>" for n, t, _, _ in PLANNED_STOPS)
HOME = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>The River Camac</h1>
<p class="dek">The Camac rises on Mount Seskin near Brittas and flows through Saggart, Clondalkin, Inchicore and Kilmainham to the Liffey beside Heuston Station.</p></header>
<p><a href="map.html">See the river on the map</a>.</p>
<p>This section is being built. It is hidden from search engines and not linked from the rest of the site.</p>
<h2>Planned river walk</h2>
<ol>{_stops}</ol>
<p>Stops and descriptions are a first outline, not yet checked against sources.</p>
<p><a href="../index.html">Back to the River Poddle</a></p>
</div>'''

# Map: the same map code as the Poddle map (map.js), with only the river line for now.
# river.json: OpenStreetMap ways named "Camac" (fetched 27 Dec 2026), plus the unnamed stream that links the
# Mount Seskin headwater to them near Brittas, joined source to mouth and simplified to about 4 m; t=1 where OSM marks it as a tunnel or culvert of 60 m or more.
RIVER_LINE = json.load(open(os.path.join(RIVER_DIR, "river.json"), encoding="utf-8"))
STOPS_JS = [dict(n=i + 1, slug=None, name=n, place="Planned stop", teaser=t or "Not yet written.", lat=la, lon=lo)
            for i, (n, t, la, lo) in enumerate(PLANNED_STOPS)]
MAPDATA = json.dumps(dict(river=RIVER_LINE, riverName="The Camac", trimPanel=True, fitRiver=True, stops=STOPS_JS, mills=[], works=[], gauges=[]), ensure_ascii=False)
MAP = ('<div class="wrap page"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>The Camac on today’s map</h1>'
 '<p class="dek">The river from Mount Seskin to the Liffey at Heuston, with the planned walk stops. Solid where it runs open, dotted where it goes underground.</p></header>'
 '<div class="map-shell"><div id="map" role="region" aria-label="Map of the River Camac"></div>'
 '<div id="layers" class="map-panel" aria-label="Choose what to show on the map"></div></div>'
 '<details class="map-notes note" id="map-notes"><summary>How the line was drawn</summary>'
 '<p>River line © OpenStreetMap contributors. From its source on Mount Seskin the line follows the stream that OpenStreetMap names Camac, then an unnamed stretch past the ponds near Brittas where the named river begins. Short culverts under roads are drawn as open river.</p>'
 '</details>'
 '<noscript><p>The map needs JavaScript.</p></noscript></div>'
 '<link rel="stylesheet" href="vendor/leaflet.css">'
 '<script src="vendor/leaflet.js"></script>'
 '<script>const DATA = ' + MAPDATA + ';</script>'
 '<script src="mapsafe.js?v=' + ASSET_V + '"></script><script src="flow.js?v=' + ASSET_V + '"></script><script src="map.js?v=' + ASSET_V + '"></script>')

PAGES = [
 ("index", "The River Camac, Dublin (draft)", "Draft of a poddle.ie section on the River Camac, from Mount Seskin to the Liffey at Heuston.", HOME),
 ("map", "Map of the River Camac (draft)", "Draft map of the River Camac, from the hills above Saggart to the Liffey at Heuston.", MAP),
]
