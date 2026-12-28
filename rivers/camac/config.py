# The River Camac: settings for build_rivers.py (Dec 2026). Built into /camac/.
FOLDER = "camac"
HIDDEN = True   # Mark, 27 Dec 2026: keep the Camac hidden until it is ready (noindex, no menu links, not in the sitemap)
SITE = "The River Camac, Dublin"   # title suffix
OG_DEFAULT = "img/og-poddle.jpg"   # TODO: a Camac social card
# Main menu: the river's own pages, then the shared About & News page at the top level (common to all rivers) and the Poddle. The brand links to the Camac home.
NAV = [("walk.html", "River walk"), ("map.html", "Map"), ("history.html", "History"), ("people.html", "Camac People"), ("wildlife.html", "Wildlife"), ("media.html", "Media"), ("floods.html", "Floods"), ("sources.html", "Sources"), ("about.html", "About &amp; News"), ("../index.html", "The Poddle")]
BRAND = 'The <span>Camac</span>'
TAGLINE = 'The Camac: a history of a Dublin river, from Mount Seskin to the Liffey. A sister section of poddle.ie.'
