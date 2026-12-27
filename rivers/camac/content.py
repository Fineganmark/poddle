# The River Camac: pages for build_rivers.py (Dec 2026). DRAFT, hidden (see config.py).
# PAGES: (slug, title, description, body HTML). Links are written as if the page sat at
# the top level: "index.html" is this river's home, "shop.html" the shared shop.

# Planned walk stops, source to Liffey (plan: Camac, Swan and Dodder sections, 27 Dec 2026). Not yet researched.
PLANNED_STOPS = [
 ("Mount Seskin and the Slade of Saggart", "The source, and a glacial meltwater channel."),
 ("Saggart and Kingswood", "Paper mills, and the N7 crossing."),
 ("Kilmateed", "Mill ponds."),
 ("Corkagh Park", "Gunpowder mills, now a park."),
 ("Clondalkin village", "The round tower, and the Clondalkin and Leinster paper mills."),
 ("Bluebell, Robinhood and Lansdowne Valley", ""),
 ("Drimnagh", ""),
 ("Inchicore", "The tunnel under the Grand Canal, the railway works, Goldenbridge."),
 ("Richmond Park and Grattan Crescent", ""),
 ("Kilmainham Mill", "A flour mill of about 1800, later a fulling mill; bought by Dublin City Council in 2018."),
 ("Kilmainham", "The Gaol, the Royal Hospital and Bow Bridge."),
 ("Heuston", "Culverted under the station (1846) into the Liffey."),
]

_stops = "".join(f"<li><strong>{esc(n)}</strong>{(' ' + esc(t)) if t else ''}</li>" for n, t in PLANNED_STOPS)
HOME = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>The River Camac</h1>
<p class="dek">The Camac rises on Mount Seskin near Brittas and flows through Saggart, Clondalkin, Inchicore and Kilmainham to the Liffey beside Heuston Station.</p></header>
<p>This section is being built. It is hidden from search engines and not linked from the rest of the site.</p>
<h2>Planned river walk</h2>
<ol>{_stops}</ol>
<p>Stops and descriptions are a first outline, not yet checked against sources.</p>
<p><a href="../index.html">Back to the River Poddle</a></p>
</div>'''

PAGES = [
 ("index", "The River Camac, Dublin (draft)", "Draft of a poddle.ie section on the River Camac, from Mount Seskin to the Liffey at Heuston.", HOME),
]
