"""Draw img/stteresas-streams.svg: the waters under St Teresa's Gardens, to scale.

Base: today's streets (OpenStreetMap, from the 1847 mosaic's street file) and the
council's site boundary for 2475/18 (data/planning-outlines.json).
Watercourses: data/stteresas-waters-2013.json, traced from the "Map of watercourses
surrounding the site" (Giacometti & Duffy 2013), as reprinted in Archaeology Plan's 2019
monitoring report, georeferenced on its street base (fit about 5-10 m). Church, manholes,
building and cistern positions are placed by eye and are approximate.
Run: python3 scripts/make_stteresas_map.py [streets.json]
"""
import json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STREETS = sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/dcla-maps/through-the-years/mosaic/ucd-1847/streets.json"

LA0, LO0 = 53.3354, -6.2860
KX = math.cos(math.radians(LA0)) * 111320
KY = 111132
S = 2.2                       # px per metre
W = 1200
MAP_T, MAP_H = 112, 1010
WT = json.load(open(os.path.join(ROOT, "data", "stteresas-waters-2013.json")))

def m(lat, lon): return ((lon - LO0) * KX, -(lat - LA0) * KY)
# centre the map on the traced waters
_xs = [m(*p)[0] for k in ("abbey", "tenter", "mill1", "hangman") for p in WT[k]]
_ys = [m(*p)[1] for k in ("abbey", "tenter", "mill1", "hangman") for p in WT[k]]
MX, MY = (min(_xs) + max(_xs)) / 2, (min(_ys) + max(_ys)) / 2
def px(lat, lon):
    x, y = m(lat, lon); return (W / 2 + (x - MX) * S, MAP_T + MAP_H / 2 + (y - MY) * S)
def ll(pts): return [px(*p) for p in pts]
def d(pts, close=False): return "M" + " L".join("%.1f %.1f" % p for p in pts) + (" Z" if close else "")
def along(P, dist_m):
    left = dist_m * S
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        if left <= L: t = left / L; return (x1 + (x2 - x1) * t, y1 + (y2 - y1) * t)
        left -= L
    return P[-1]
def length_m(P): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])) / S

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
L = {k: ll(v) for k, v in WT.items()}
pt = {k: L[k][0] for k in ("sluice", "church", "presb", "mh3801", "mh4807", "mh0015", "building", "cistern", "disturb")}
collapse = along(L["abbey"][1:], 40)

o = []; A = o.append
A("__HEAD__")
A("<title>Waters under St Teresa's Gardens, Donore Avenue, drawn to scale over today's streets</title>")
A("""<defs>
<marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="14" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2c6b9a"/></marker>
<pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0v7" stroke="#9b3b2a" stroke-width="2.5"/></pattern>
<clipPath id="mapclip"><rect x="0" y="%d" width="%d" height="%d"/></clipPath>
</defs>""" % (MAP_T, W, MAP_H))
A("__BG__")
A("<text x=\"40\" y=\"46\" font-family=\"'Young Serif',Georgia,serif\" font-size=\"28\">Waters under St Teresa’s Gardens</text>")
A('<text x="40" y="72" font-size="15" fill="#5b6672">Drawn to scale over today’s streets. North is up. The watercourses are traced from the archaeologists’ map of 2013, reprinted in their</text>')
A('<text x="40" y="91" font-size="15" fill="#5b6672">2019 report, so they show where the old channels ran, not a survey of the pipes there today.</text>')

A(f'<g clip-path="url(#mapclip)"><rect x="0" y="{MAP_T}" width="{W}" height="{MAP_H}" fill="#fbfbf8"/>')
A('<g fill="none" stroke-linecap="round" stroke-linejoin="round">')
for kind, nm, P in streets:
    A(f'<path d="{d(P)}" stroke="#dcdfd8" stroke-width="{15 if kind == "M" else 8}"/>')
A("</g>")
A(f'<path d="{d(site, True)}" fill="#b5541b" fill-opacity=".08" stroke="#b5541b" stroke-width="2.5"/>')

def box(c, w, h, label, rot=0):
    x, y = c
    A(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w}" height="{h}" fill="#fff" stroke="#9a9a92"/>'
      f'<text y="4" text-anchor="middle" font-size="12" fill="#5b6672">{label}</text></g>')
box(pt["church"], 64, 28, "Church"); box(pt["presb"], 76, 22, "Presbytery")

# the late 18th-century building (about 12 m by 40 m on the 1847 map), long side parallel to the mill channels
mx = L["mill2"]; ang = math.degrees(math.atan2(mx[1][1] - mx[0][1], mx[1][0] - mx[0][0]))
bx, by = pt["building"]
A(f'<rect x="{-20 * S:.1f}" y="{-6 * S:.1f}" width="{40 * S:.1f}" height="{12 * S:.1f}" fill="#efe2d6" stroke="#9b3b2a" stroke-width="2" transform="translate({bx:.1f} {by:.1f}) rotate({ang:.1f})"/>')

def line(P, stroke, w, dash=None, op=1, cap="round", end=None):
    A(f'<path d="{d(P)}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"'
      + (f' stroke-dasharray="{dash}"' if dash else "") + (f' opacity="{op}"' if op != 1 else "") + (f' marker-end="url(#{end})"' if end else "") + "/>")
# later diversions along Donore Avenue
line(L["sweeney"], "#4b6b86", 4, "2 6")
line(L["ronan"], "#4b6b86", 4, "2 6")
# mill and laundry channels
for k in ("mill1", "mill2", "laundry"):
    line(L[k], "#7f9bb3", 3.5, "9 6")
# older course (dotted)
line(L["oldcourse"], "#5aa9d6", 6, "0.1 13")
# Hangman's Stream, Roaring Meg channel, Tenter Water
line(L["hangman"], "#5aa9d6", 5)
line(L["roaringmeg"], "#2c6b9a", 4)
line(L["tenter"], "#2c6b9a", 6, end="ar")
# Abbey Stream
line(L["abbey"], "#0f2a44", 10, op=.85)
line(L["abbey"], "#2a7f9e", 6)
for dist in (60, 210, 330, 470):
    a, b = along(L["abbey"][::-1], dist), along(L["abbey"][::-1], dist + 5)
    an = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    A(f'<path d="M-6 -5 L4 0 L-6 5" transform="translate({a[0]:.1f} {a[1]:.1f}) rotate({an:.1f})" fill="none" stroke="#fff" stroke-width="2.2"/>')
# 2019: the filled-in stretch of the old course
dx, dy = pt["disturb"]
A(f'<ellipse cx="{dx:.1f}" cy="{dy:.1f}" rx="{30 * S:.0f}" ry="{6 * S:.0f}" fill="url(#hatch)" stroke="#9b3b2a" stroke-width="1.5" opacity=".85"/>')
# features
for k in ("mh0015", "mh3801", "mh4807"):
    x, y = pt[k]; A(f'<rect x="{x - 7:.1f}" y="{y - 7:.1f}" width="14" height="14" fill="#fff" stroke="#1c2530" stroke-width="2.5"/>')
A(f'<path d="M{collapse[0] - 8:.1f} {collapse[1] - 8:.1f} l16 16 m0 -16 l-16 16" stroke="#9b3b2a" stroke-width="4"/>')
x, y = pt["sluice"]; A(f'<rect x="{x - 7:.1f}" y="{y - 7:.1f}" width="14" height="14" fill="#2c6b9a" stroke="#fff" stroke-width="2" transform="rotate(45 {x:.1f} {y:.1f})"/>')
x, y = pt["cistern"]; A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#fff" stroke="#9b3b2a" stroke-width="3"/>')

def slabel(name, text, near, size=12.5):
    cands = [P for k, n, P in streets if n == name]
    if not cands: return
    best = min(((math.dist(along(Q, length_m(Q) * f / 60), near), Q, f / 60) for Q in cands for f in range(61)), key=lambda r: r[0])
    P, t = best[1], best[2]
    c = along(P, length_m(P) * t); c2 = along(P, length_m(P) * t + 3)
    an = math.degrees(math.atan2(c2[1] - c[1], c2[0] - c[0]))
    if an > 90: an -= 180
    if an < -90: an += 180
    A(f'<text transform="translate({c[0]:.1f} {c[1]:.1f}) rotate({an:.1f})" y="4" text-anchor="middle" font-size="{size}" fill="#6b7480" '
      f'letter-spacing=".06em" stroke="#fbfbf8" stroke-width="4" paint-order="stroke">{text}</text>')
slabel("Cork Street", "CORK STREET", (95, 300))
slabel("Donore Avenue", "DONORE AVENUE", px(53.3348, -6.2832))
slabel("Brown Street South", "BROWN STREET SOUTH", px(53.3367, -6.2832))
slabel("Margaret Kennedy Road", "MARGARET KENNEDY ROAD", px(53.3357, -6.2858))
slabel("Eugene Street", "EUGENE STREET", px(53.3364, -6.2868))
slabel("Fingal Street", "FINGAL STREET", px(53.3364, -6.2885))
slabel("Cameron Street", "CAMERON STREET", px(53.3368, -6.2873))
slabel("Ebenezer Terrace", "EBENEZER TERRACE", px(53.3354, -6.2827))
slabel("Harman Street", "HARMAN STREET", px(53.3359, -6.2830))
slabel("Rutledge Terrace", "RUTLEDGE TERRACE", px(53.3341, -6.2820))
slabel("Dolphin's Barn Street", "DOLPHIN’S BARN STREET", px(53.3345, -6.2905))

def plabel(p, lines, color="#1c2530", size=14, weight="400", anchor="start"):
    x, y = p
    for i, s in enumerate(lines):
        A(f'<text x="{x:.0f}" y="{y + i * (size + 3):.0f}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}" stroke="#fbfbf8" stroke-width="4" paint-order="stroke">{s}</text>')
plabel(px(53.33445, -6.28700), ["ST TERESA’S GARDENS", "site of the 2018 scheme (2475/18)"], color="#b5541b", weight="600")
plabel(px(53.3354, -6.2905), ["Coombe hospital"], color="#5b6672", size=13)
plabel((770, 790), ["Abbey Stream"], color="#2a7f9e", size=14, weight="600")
plabel((440, 900), ["Hangman’s Stream"], color="#3d8fc0", size=14, weight="600")
plabel((965, 356), ["Tenter Water"], color="#2c6b9a", size=14, weight="600")
plabel((1185, 272), ["to the Poddle at New Row"], color="#2c6b9a", size=13, anchor="end")
e = L["abbey"][0]
plabel((e[0] + 8, e[1] - 22), ["on to Thomas Court"], color="#2a7f9e", size=13)
s_ = L["abbey"][-1]
plabel((s_[0] - 72, s_[1] - 42), ["from Mount Jerome"], color="#2a7f9e", size=13, anchor="end")

calls = [
 (1, along(L["abbey"][::-1], 30), (-34, 8)),
 (2, L["hangman"][2], (-32, 0)),
 (3, pt["sluice"], (-6, -32)),
 (4, pt["building"], (-36, -30)),
 (5, pt["cistern"], (-34, 14)),
 (6, pt["disturb"], (-10, 40)),
 (7, along(L["mill1"], 120), (-22, -26)),
 (8, along(L["laundry"], 150), (0, 30)),
 (9, L["oldcourse"][3], (-30, -12)),
 (10, along(L["sweeney"], 60), (30, 0)),
 (11, pt["mh3801"], (-30, 22)),
 (12, pt["mh4807"], (34, 0)),
 (13, collapse, (0, -32)),
 (14, pt["mh0015"], (14, 34)),
]
for n, p, (ox, oy) in calls:
    x, y = p[0] + ox, p[1] + oy
    A(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#1c2530" stroke-width="1.2"/>')
    A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#1c2530"/><text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" font-size="14" font-weight="600" fill="#fff">{n}</text>')
A("</g>")
A(f'<rect x="0.5" y="{MAP_T + .5}" width="{W - 1}" height="{MAP_H - 1}" fill="none" stroke="#c9ccc4"/>')
nx, ny = W - 60, MAP_T + 60
A(f'<g transform="translate({nx} {ny})"><path d="M0 -30 L11 10 L0 2 L-11 10 Z" fill="#1c2530"/><text y="30" text-anchor="middle" font-size="14" font-weight="600">N</text></g>')
sx, sy = 40, MAP_T + MAP_H - 30
A(f'<rect x="{sx - 10}" y="{sy - 30}" width="{100 * S + 70:.0f}" height="46" fill="#fbfbf8" fill-opacity=".9"/>')
A(f'<path d="M{sx} {sy} h{100 * S:.0f} M{sx} {sy - 7} v14 M{sx + 50 * S:.0f} {sy - 5} v10 M{sx + 100 * S:.0f} {sy - 7} v14" stroke="#1c2530" stroke-width="2"/>')
A(f'<text x="{sx}" y="{sy - 12}" font-size="13">0</text><text x="{sx + 50 * S:.0f}" y="{sy - 12}" font-size="13" text-anchor="middle">50</text>'
  f'<text x="{sx + 100 * S:.0f}" y="{sy - 12}" font-size="13" text-anchor="middle">100 m</text>')

ky = MAP_T + MAP_H + 34
A(f'<text x="40" y="{ky}" font-size="13" font-weight="600" letter-spacing=".08em">KEY</text>')
keys = [
 ('<path d="M0 0 h44" stroke="#0f2a44" stroke-width="10" opacity=".85"/><path d="M0 0 h44" stroke="#2a7f9e" stroke-width="6"/>', "Abbey Stream, medieval course"),
 ('<path d="M0 0 h44" stroke="#5aa9d6" stroke-width="5"/>', "Hangman’s Stream"),
 ('<path d="M0 0 h44" stroke="#2c6b9a" stroke-width="6"/>', "Tenter Water"),
 ('<path d="M0 0 h44" stroke="#7f9bb3" stroke-width="3.5" stroke-dasharray="9 6"/>', "Mill and laundry channels"),
 ('<path d="M0 0 h44" stroke="#4b6b86" stroke-width="4" stroke-dasharray="2 6" stroke-linecap="round"/>', "Later diversions on Donore Avenue"),
 ('<path d="M2 0 h44" stroke="#5aa9d6" stroke-width="6" stroke-dasharray="0.1 13" stroke-linecap="round"/>', "Older course (dotted on the 2013 map)"),
 ('<rect x="15" y="-7" width="14" height="14" fill="#fff" stroke="#1c2530" stroke-width="2.5"/>', "Manhole (2014 survey; placed by eye)"),
 ('<rect x="0" y="-7" width="44" height="14" fill="#efe2d6" stroke="#9b3b2a" stroke-width="2"/>', "Late 1700s building (Brookfield)"),
 ('<rect x="4" y="-9" width="36" height="18" fill="#b5541b" fill-opacity=".08" stroke="#b5541b" stroke-width="2.5"/>', "Site boundary, 2475/18"),
]
for i, (sym, lab) in enumerate(keys):
    x = 40 + (i % 3) * 380; y = ky + 30 + (i // 3) * 28
    A(f'<g transform="translate({x} {y})">{sym}</g><text x="{x + 56}" y="{y + 5}" font-size="14">{lab}</text>')

notes = [
 ("1", "The Abbey Stream, a medieval channel cut from the Poddle near Mount Jerome; it runs open for about 35 m at the White Swan, just south of here. A, C"),
 ("2", "Hangman’s Stream, a natural stream from the Sundrive Road area, meets the Abbey Stream. C"),
 ("3", "Roaring Meg sluice: an 18th-century channel ran north-east to Donore Avenue, then on as the Tenter Water through the Tenter Fields to the Double Mills at Warrenmount. C"),
 ("4", "The building on Wilson’s map of 1798, long thought a mill. Dug in 2019: a half-basement with a tiled floor and a well; by 1847 the house called Brookfield. C"),
 ("5", "Cistern and pump: a stone-lined cistern of the late 1700s, fed by a channel from the Abbey Stream; in the early 1800s two sunken barrels and timber pipes, perhaps a hydraulic ram. C"),
 ("6", "2019: the old course here was a trench 4 m wide and 1.9 m deep, filled with mid-1900s rubble. C"),
 ("7", "Two channels taken off the Abbey Stream to the Tenter Water and its mills. C"),
 ("8", "Channel to the laundry, 19th century; a 2021 trench may have met it. B, C"),
 ("9", "An older course towards Donore Avenue, dotted on the 2013 map. C"),
 ("10", "Later diversions turned the Abbey Stream into the Tenter Water near the church (after Ronan 1927 and Sweeney 1991). C"),
 ("11", "Church grounds manhole: this culvert stays full and holds water, draining out through a 225 mm pipe. A, B"),
 ("12", "Overflow manhole on Donore Avenue: the overflow sits about 0.7 m above the main flow. A, B"),
 ("13", "Probable partial collapse, about 40 m from the Emerald Terrace manhole (2014 survey). A"),
 ("14", "Emerald Terrace manhole. Digs here in 1993 and 2001 found a 20th-century concrete culvert cut through older timber-lined and stone-lined channels. A, C"),
]
ny0 = ky + 30 + 3 * 28 + 24
yy = [ny0, ny0]
def wrap(t, n=62):
    lines = [""]
    for w_ in t.split():
        if len(lines[-1]) + len(w_) + 1 > n: lines.append("")
        lines[-1] = (lines[-1] + " " + w_).strip()
    return lines
for i, (n, t) in enumerate(notes):
    col = 0 if i < 7 else 1
    x = 40 + col * 570; y = yy[col]; lines = wrap(t)
    A(f'<circle cx="{x + 12}" cy="{y - 5}" r="12" fill="#1c2530"/><text x="{x + 12}" y="{y}" text-anchor="middle" font-size="14" font-weight="600" fill="#fff">{n}</text>')
    for j, s in enumerate(lines):
        A(f'<text x="{x + 34}" y="{y + j * 18}" font-size="14">{s}</text>')
    yy[col] = y + len(lines) * 18 + 14
fy = max(yy) + 8
foot = [
 "The modern culvert: the 2014 survey went in at the church grounds and came out at Emerald Terrace. The 2019 report thinks the stream was moved into a pipe round",
 "the edges of the lands when the flats were built in the 1940s or 1950s. Its exact line is not drawn. Culvert size: 1.4 m by 1.4 m in the 2014 survey (A); 1,030 mm on the",
 "council records cited in B. A channel met in a 2014 test pit was read as the Abbey Stream in B, and as a branch of the Tenter Water in C.",
 "A: Dublin City Council Part 8 file 2475/18 (2013 to 2018).  B: Land Development Agency application, An Coimisiún Pleanála case 315306 (2022 to 2023).",
 "C: Archaeology Plan, St Teresa’s Gardens archaeological monitoring report (2019), with the 2013 watercourse map by Giacometti and Duffy.",
 "Streets © OpenStreetMap contributors. Site boundary from Dublin City Council planning records.",
]
for j, s in enumerate(foot):
    A(f'<text x="40" y="{fy + j * 20}" font-size="13" fill="#5b6672">{s}</text>')
A("</svg>")
H = fy + len(foot) * 20 + 10
o[0] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        "font-family=\"'IBM Plex Sans Condensed','Arial Narrow',Arial,sans-serif\" font-size=\"15\" fill=\"#1c2530\">")
o[o.index("__BG__")] = f'<rect width="{W}" height="{H}" fill="#f2f3ee"/>'
open(os.path.join(ROOT, "img", "stteresas-streams.svg"), "w", encoding="utf-8").write("\n".join(o))
print("wrote img/stteresas-streams.svg", W, H)
