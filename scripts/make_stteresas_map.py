"""Draw img/stteresas-streams.svg: the waters under St Teresa's Gardens, to scale.

Base: today's streets (OpenStreetMap, from the 1847 mosaic's street file) and the
council's site boundary for 2475/18 (data/planning-outlines.json). The Abbey Stream
culvert from the church grounds to Emerald Terrace is the OpenStreetMap line (ABBEY in
build_extra.py). Everything else is placed by hand from the planning files' descriptions
and is approximate. Run: python3 scripts/make_stteresas_map.py [streets.json]
"""
import json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STREETS = sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/dcla-maps/through-the-years/mosaic/ucd-1847/streets.json"

LA0, LO0 = 53.3354, -6.2860
KX = math.cos(math.radians(LA0)) * 111320
KY = 111132
S = 1.95                      # px per metre
W = 1200
MAP_T, MAP_H = 108, 1060      # map box top and height
CX, CY = 590, 372             # where (LA0, LO0) sits in the map box (px)

def m(lat, lon): return ((lon - LO0) * KX, -(lat - LA0) * KY)
def px(lat, lon):
    x, y = m(lat, lon); return (CX + x * S, MAP_T + CY + y * S)
def dpx(x, y):
    """Point given on the 2 px/m working sketch (origin 700,550) -> drawing px."""
    return (CX + (x - 700) / 2 * S, MAP_T + CY + (y - 550) / 2 * S)
def d(pts, close=False):
    return "M" + " L".join("%.1f %.1f" % p for p in pts) + (" Z" if close else "")
def ll(pts): return [px(*p) for p in pts]

# --- data ---
raw = json.load(open(STREETS))
streets = []
for kind in ("M", "m"):
    for it in raw[kind]:
        nm, a = (it[0], it[1]) if isinstance(it[0], str) else (None, it)
        lat, lon = a[0], a[1]; pts = [(lat / 1e5, lon / 1e5)]
        for i in range(2, len(a), 2):
            lat += a[i]; lon += a[i + 1]; pts.append((lat / 1e5, lon / 1e5))
        P = ll(pts)
        if any(-50 < x < W + 50 and MAP_T - 50 < y < MAP_T + MAP_H + 50 for x, y in P):
            streets.append((kind, nm, P))
site = ll(json.load(open(os.path.join(ROOT, "data", "planning-outlines.json")))["2475/18"])
src = open(os.path.join(ROOT, "build_extra.py"), encoding="utf-8").read()
ns = {}; exec(src[src.index("ABBEY = "):src.index("CHANNELS = [")], ns)
osm_abbey = ll(ns["ABBEY"][2])          # OSM way: church grounds -> Emerald Terrace

def along(P, dist_m):
    """Point dist_m metres along polyline P (px) from its start."""
    left = dist_m * S
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        if left <= L: t = left / L; return (x1 + (x2 - x1) * t, y1 + (y2 - y1) * t)
        left -= L
    return P[-1]
def length_m(P): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])) / S

rev = osm_abbey[::-1]                   # from Emerald Terrace upstream
mh0015 = rev[0]
collapse = along(rev, 40)
mh3801 = osm_abbey[0]
# hand-placed points (working sketch px, 2 px/m)
mh4807 = dpx(1080, 822)                 # overflow manhole on Donore Avenue, by the church
church = dpx(1032, 880); presb = dpx(990, 800)
rm_start = dpx(764, 652); rm_end = dpx(905, 408)   # Roaring Meg channel: Abbey Stream -> Donore Ave opp. Brown St
mill = dpx(893, 430)
# culvert along Donore Avenue (south to north), following the street line
don_ave = [dpx(1190, 1290), dpx(1160, 1170), dpx(1118, 1075), dpx(1090, 990), dpx(1100, 900), dpx(1080, 822),
           dpx(1062, 760), dpx(1040, 690), dpx(1000, 610), dpx(925, 430)]
to_poddle = [dpx(925, 430), dpx(1060, 357), dpx(1180, 300)]
hangman = [dpx(1010, 985), dpx(960, 900), dpx(905, 830), dpx(878, 803)]
tenter = [dpx(878, 803), dpx(940, 760), dpx(985, 640), dpx(960, 560), dpx(918, 440)]
nw_chan = [dpx(548, 614), dpx(520, 585), dpx(628, 512), dpx(650, 500), dpx(805, 392), dpx(870, 370)]
laundry = [dpx(560, 616), dpx(470, 640), dpx(420, 650)]
link = [mh3801, dpx(940, 812), mh4807]   # church-grounds culvert to the overflow (approximate)

# --- drawing ---
o = []
A = o.append
H_TOTAL = MAP_T + MAP_H + 560
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H_TOTAL}" width="{W}" height="{H_TOTAL}" '
  "font-family=\"'IBM Plex Sans Condensed','Arial Narrow',Arial,sans-serif\" font-size=\"15\" fill=\"#1c2530\">")
A("<title>Waters under St Teresa's Gardens, Donore Avenue, drawn to scale over today's streets</title>")
A("""<defs>
<marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="14" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2a7f9e"/></marker>
<marker id="arr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="13" markerHeight="13" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="#9b3b2a"/></marker>
<marker id="arg" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="14" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="#4b6b86"/></marker>
<clipPath id="mapclip"><rect x="0" y="%d" width="%d" height="%d"/></clipPath>
</defs>""" % (MAP_T, W, MAP_H))
A(f'<rect width="{W}" height="{H_TOTAL}" fill="#f2f3ee"/>')
A("<text x=\"40\" y=\"46\" font-family=\"'Young Serif',Georgia,serif\" font-size=\"28\">Waters under St Teresa’s Gardens</text>")
A('<text x="40" y="72" font-size="15" fill="#5b6672">Drawn to scale over today’s streets. North is up. The culvert from the church grounds to Emerald Terrace follows the mapped line;</text>')
A('<text x="40" y="91" font-size="15" fill="#5b6672">the other channels are placed from the planning files’ descriptions, so their positions are approximate.</text>')

A(f'<g clip-path="url(#mapclip)"><rect x="0" y="{MAP_T}" width="{W}" height="{MAP_H}" fill="#fbfbf8"/>')
# streets
A('<g fill="none" stroke-linecap="round" stroke-linejoin="round">')
for kind, nm, P in streets:
    A(f'<path d="{d(P)}" stroke="#dcdfd8" stroke-width="{15 if kind == "M" else 8}"/>')
A("</g>")
# site
A(f'<path d="{d(site, True)}" fill="#b5541b" fill-opacity=".08" stroke="#b5541b" stroke-width="2.5"/>')
# buildings for context
def box(c, w, h, label):
    x, y = c
    A(f'<rect x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" fill="#fff" stroke="#9a9a92"/>')
    A(f'<text x="{x:.0f}" y="{y + 4:.0f}" text-anchor="middle" font-size="12" fill="#5b6672">{label}</text>')
box(church, 64, 30, "Church"); box(presb, 74, 24, "Presbytery")

# waters
A(f'<path d="{d(don_ave)}" fill="none" stroke="#4b6b86" stroke-width="5" stroke-dasharray="2 5" stroke-linecap="round"/>')
A(f'<path d="{d(to_poddle)}" fill="none" stroke="#4b6b86" stroke-width="5" stroke-dasharray="2 5" stroke-linecap="round" marker-end="url(#arg)"/>')
for P in (hangman, tenter, nw_chan, laundry):
    A(f'<path d="{d(P)}" fill="none" stroke="#9b3b2a" stroke-width="3" stroke-dasharray="7 5"/>')
A(f'<path d="{d([rm_start, rm_end])}" fill="none" stroke="#9b3b2a" stroke-width="3" stroke-dasharray="7 5"/>')
A(f'<path d="{d(laundry[-2:])}" fill="none" stroke="#9b3b2a" stroke-width="3" marker-end="url(#arr)"/>')
A(f'<path d="{d(link)}" fill="none" stroke="#2a7f9e" stroke-width="6" stroke-dasharray="9 6"/>')
A(f'<path d="{d(osm_abbey)}" fill="none" stroke="#0f2a44" stroke-width="10" stroke-linecap="round" opacity=".85"/>')
A(f'<path d="{d(osm_abbey)}" fill="none" stroke="#2a7f9e" stroke-width="6" stroke-linecap="round"/>')
# flow arrows on the culvert
for dist in (90, 200):
    a, b = along(osm_abbey, dist), along(osm_abbey, dist + 6)
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    A(f'<path d="M-7 -6 L5 0 L-7 6" transform="translate({a[0]:.1f} {a[1]:.1f}) rotate({ang:.1f})" fill="none" stroke="#fff" stroke-width="2.5"/>')
# onward stream past Emerald Terrace (approximate)
_far = px(53.33664, -6.29145)
onward = [mh0015, (mh0015[0] + (_far[0] - mh0015[0]) * .45, mh0015[1] + (_far[1] - mh0015[1]) * .45)]
A(f'<path d="{d(onward)}" fill="none" stroke="#2a7f9e" stroke-width="4" stroke-dasharray="9 6" marker-end="url(#ar)"/>')
# manholes
for p in (mh0015, mh3801, mh4807):
    A(f'<rect x="{p[0] - 7:.1f}" y="{p[1] - 7:.1f}" width="14" height="14" fill="#fff" stroke="#1c2530" stroke-width="2.5"/>')
A(f'<path d="M{collapse[0] - 8:.1f} {collapse[1] - 8:.1f} l16 16 m0 -16 l-16 16" stroke="#9b3b2a" stroke-width="4"/>')
A(f'<rect x="{rm_start[0] - 6:.1f}" y="{rm_start[1] - 6:.1f}" width="12" height="12" fill="#9b3b2a" transform="rotate(45 {rm_start[0]:.1f} {rm_start[1]:.1f})"/>')
A(f'<rect x="{mill[0] - 11:.1f}" y="{mill[1] - 8:.1f}" width="22" height="16" fill="#fff" stroke="#9b3b2a" stroke-width="2.5"/>')

# street labels
def slabel(name, text, t=0.5, dy=-12, size=12.5, near=None):
    cands = [P for k, n, P in streets if n == name]
    if not cands: return
    P = max(cands, key=lambda P: length_m(P))
    if near:
        best = min(((math.dist(along(Q, length_m(Q) * f / 50), near), Q, f / 50) for Q in cands for f in range(51)), key=lambda r: r[0])
        P, t = best[1], best[2]
    c = along(P, length_m(P) * t); c2 = along(P, length_m(P) * t + 3)
    ang = math.degrees(math.atan2(c2[1] - c[1], c2[0] - c[0]))
    if ang > 90: ang -= 180
    if ang < -90: ang += 180
    A(f'<text transform="translate({c[0]:.1f} {c[1]:.1f}) rotate({ang:.1f})" y="{4}" text-anchor="middle" '
      f'font-size="{size}" fill="#6b7480" letter-spacing=".06em" stroke="#fbfbf8" stroke-width="4" paint-order="stroke">{text}</text>')
slabel("Cork Street", "CORK STREET", near=(330, 230))
slabel("Donore Avenue", "DONORE AVENUE", 0.5)
slabel("Brown Street South", "BROWN STREET SOUTH", 0.45)
slabel("Margaret Kennedy Road", "MARGARET KENNEDY ROAD", 0.5)
slabel("Eugene Street", "EUGENE STREET", 0.45)
slabel("Fingal Street", "FINGAL STREET", 0.5)
slabel("Cameron Street", "CAMERON STREET", 0.3)
slabel("Ebenezer Terrace", "EBENEZER TERRACE", 0.5)
slabel("Harman Street", "HARMAN STREET", 0.55)
slabel("Dolphin's Barn Street", "DOLPHIN’S BARN STREET", 0.5)
slabel("Rutledge Terrace", "RUTLEDGE TERRACE", 0.5)
slabel("South Circular Road", "SOUTH CIRCULAR ROAD", 0.5)

def plabel(p, lines, anchor="start", color="#1c2530", size=14, weight="400"):
    x, y = p
    for i, s in enumerate(lines):
        A(f'<text x="{x:.0f}" y="{y + i * (size + 3):.0f}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}" '
          f'stroke="#fbfbf8" stroke-width="4" paint-order="stroke">{s}</text>')
plabel(dpx(455, 765), ["ST TERESA’S GARDENS", "site of the 2018 scheme (2475/18)"], color="#b5541b", size=14, weight="600")
plabel(dpx(330, 640), ["Coombe hospital"], color="#5b6672", size=13)
plabel(dpx(1205, 1215), ["White Swan"], color="#5b6672", size=13)
plabel(dpx(1180, 292), ["to the Poddle at", "Blackpitts, 0.65 km"], color="#4b6b86", size=13)
plabel((onward[1][0] + 4, onward[1][1] - 14), ["on to Thomas Court"], color="#2a7f9e", size=13)

# numbered callouts: (anchor point, offset)
calls = [
 (2, dpx(1172, 1245), (-50, -12)),
 (3, mh4807, (34, -2)),
 (4, mh3801, (-2, 34)),
 (5, collapse, (0, -32)),
 (6, mh0015, (-30, -22)),
 (7, rm_start, (-30, 10)),
 (8, mill, (-30, -18)),
 (9, hangman[1], (30, 14)),
 (10, nw_chan[3], (-18, -30)),
 (11, laundry[-1], (-4, 28)),
]
for n, p, (ox, oy) in calls:
    x, y = p[0] + ox, p[1] + oy
    A(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#1c2530" stroke-width="1.2"/>')
    A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#1c2530"/><text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" font-size="14" font-weight="600" fill="#fff">{n}</text>')
# entry from Mount Jerome
A(f'<circle cx="{don_ave[0][0] - 2:.1f}" cy="{MAP_T + MAP_H - 24:.1f}" r="12" fill="#1c2530"/>'
  f'<text x="{don_ave[0][0] - 2:.1f}" y="{MAP_T + MAP_H - 19:.1f}" text-anchor="middle" font-size="14" font-weight="600" fill="#fff">1</text>')
A("</g>")
A(f'<rect x="0.5" y="{MAP_T + .5}" width="{W - 1}" height="{MAP_H - 1}" fill="none" stroke="#c9ccc4"/>')

# north arrow and scale bar
nx, ny = W - 60, MAP_T + 60
A(f'<g transform="translate({nx} {ny})"><path d="M0 -30 L11 10 L0 2 L-11 10 Z" fill="#1c2530"/><text y="30" text-anchor="middle" font-size="14" font-weight="600">N</text></g>')
sx, sy = 40, MAP_T + MAP_H - 30
A(f'<rect x="{sx - 10}" y="{sy - 30}" width="{100 * S + 70}" height="46" fill="#fbfbf8" fill-opacity=".9"/>')
A(f'<path d="M{sx} {sy} h{100 * S:.0f} M{sx} {sy - 7} v14 M{sx + 50 * S:.0f} {sy - 5} v10 M{sx + 100 * S:.0f} {sy - 7} v14" stroke="#1c2530" stroke-width="2"/>')
A(f'<text x="{sx}" y="{sy - 12}" font-size="13">0</text><text x="{sx + 50 * S:.0f}" y="{sy - 12}" font-size="13" text-anchor="middle">50</text>'
  f'<text x="{sx + 100 * S:.0f}" y="{sy - 12}" font-size="13" text-anchor="middle">100 m</text>')

# key
ky = MAP_T + MAP_H + 34
A(f'<text x="40" y="{ky}" font-size="13" font-weight="600" letter-spacing=".08em">KEY</text>')
keys = [
 ('<path d="M0 0 h44" stroke="#0f2a44" stroke-width="10" opacity=".85"/><path d="M0 0 h44" stroke="#2a7f9e" stroke-width="6"/>', "Abbey Stream culvert, as mapped"),
 ('<path d="M0 0 h44" stroke="#2a7f9e" stroke-width="5" stroke-dasharray="9 6"/>', "Abbey Stream, approximate"),
 ('<path d="M0 0 h44" stroke="#4b6b86" stroke-width="5" stroke-dasharray="2 5" stroke-linecap="round"/>', "Culvert under Donore Avenue (approximate)"),
 ('<path d="M0 0 h44" stroke="#9b3b2a" stroke-width="3" stroke-dasharray="7 5"/>', "Older channels (approximate)"),
 ('<rect x="15" y="-7" width="14" height="14" fill="#fff" stroke="#1c2530" stroke-width="2.5"/>', "Manhole"),
 ('<rect x="4" y="-9" width="36" height="18" fill="#b5541b" fill-opacity=".08" stroke="#b5541b" stroke-width="2.5"/>', "Site boundary, 2475/18"),
]
for i, (sym, lab) in enumerate(keys):
    x = 40 + (i % 3) * 380; y = ky + 30 + (i // 3) * 28
    A(f'<g transform="translate({x} {y})">{sym}</g><text x="{x + 56}" y="{y + 5}" font-size="14">{lab}</text>')

notes = [
 ("1", "The Abbey Stream comes from the Poddle near Mount Jerome, under the canal and Dufferin Road. A"),
 ("2", "At the White Swan it runs open for about 35 m. A"),
 ("3", "Overflow manhole on Donore Avenue: the main flow carries on; the overflow sits about 0.7 m higher. A, B"),
 ("4", "Church grounds: this stretch stays full and holds water, draining out through a 225 mm pipe. B"),
 ("5", "Probable partial collapse, about 40 m from the Emerald Terrace manhole (2014 survey). A"),
 ("6", "Emerald Terrace manhole, Cork Street; the stream goes on by Thomas Court back to the Poddle. A"),
 ("7", "Roaring Meg sluice, on a mill channel to Donore Avenue opposite Brown Street. A, B"),
 ("8", "Mill on Wilson’s map of 1798; dug in 2019: later a house with a hydraulic ram. A, B"),
 ("9", "Hangman’s Stream joins; north of the Abbey Stream it carries on as the Tenter Water. A, B"),
 ("10", "Channel along the north-west edge, feeding the Tenter Water. A"),
 ("11", "Channel to the Mirror Laundry, early 1900s. A, B"),
]
ny0 = ky + 110
for i, (n, t) in enumerate(notes):
    col = i // 6; row = i % 6
    x = 40 + col * 570; y = ny0 + row * 46
    A(f'<circle cx="{x + 12}" cy="{y - 5}" r="12" fill="#1c2530"/><text x="{x + 12}" y="{y}" text-anchor="middle" font-size="14" font-weight="600" fill="#fff">{n}</text>')
    words = t.split(); lines = [""]
    for w_ in words:
        if len(lines[-1]) + len(w_) > 64: lines.append("")
        lines[-1] = (lines[-1] + " " + w_).strip()
    for j, s in enumerate(lines):
        A(f'<text x="{x + 34}" y="{y + j * 18}" font-size="14">{s}</text>')
fy = ny0 + 6 * 46 + 12
foot = [
 "Not placed on the map (B): a 2014 test pit found the Abbey Stream’s silted bed, filled in by the 18th century; 2021 trenches found timber stakes, planks",
 "and posts in one old channel. The 2021 trenches on the Land Development Agency site did not meet the Abbey Stream inside that site’s boundary.",
 "Culvert size: 1.4 m by 1.4 m in the 2014 survey (A); 1,030 mm on the council records cited in B. Rain from the new homes goes to the sewer under Donore Avenue (B).",
 "A: Dublin City Council Part 8 file 2475/18 (2013 to 2018).   B: Land Development Agency application, An Coimisiún Pleanála case 315306 (2022 to 2023).",
 "Streets and the culvert line © OpenStreetMap contributors. Site boundary from Dublin City Council planning records.",
]
for j, s in enumerate(foot):
    A(f'<text x="40" y="{fy + j * 20}" font-size="13" fill="#5b6672">{s}</text>')
A("</svg>")
out = "\n".join(o)
need = fy + len(foot) * 20 + 10
out = out.replace(f'viewBox="0 0 {W} {H_TOTAL}" width="{W}" height="{H_TOTAL}"', f'viewBox="0 0 {W} {need}" width="{W}" height="{need}"', 1)
out = out.replace(f'<rect width="{W}" height="{H_TOTAL}" fill="#f2f3ee"/>', f'<rect width="{W}" height="{need}" fill="#f2f3ee"/>', 1)
open(os.path.join(ROOT, "img", "stteresas-streams.svg"), "w", encoding="utf-8").write(out)
print("wrote img/stteresas-streams.svg", W, need, "culvert length %.0f m" % length_m(osm_abbey))
