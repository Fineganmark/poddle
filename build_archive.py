# The Crumlin and Walkinstown History Group's Poddle research, merged into poddle.ie with the
# group's agreement (November 2026). Executed by build.py after build_enrich.py, sharing its namespace.
#  - data/places.txt: our edited texts for their 54 places, each placed on a walk stop, a meander or a history page
#  - new walk stops (Blackpitts, Cross Poddle) and "meander" pages off the main walk line
#  - people.html (new People section), one page per newspaper article (indexed on media.html), and a section on the sources part of media.html
#  - redirects from the old archive*.html / place-*.html addresses
# Raw source files from their site are in data/crumlin/.
import json as _json
import urllib.parse

ARCH_DIR = os.path.join(OUT, "data", "crumlin")
CWHG = "Crumlin and Walkinstown History Group"
VOLUNTEERS = "Aidan, Bernadette, Brendan, Carol, Kevin, Margaret, Mary, Michele, Sally-Anne and Trevor"
CREDIT_NOTE = ('<p class="note credit">Parts of this page draw on research by the volunteers of the '
               f'{CWHG}, shared with poddle.ie. <a href="media.html#poddle-research">About their research</a>.</p>')

def _arch(name):
    with open(os.path.join(ARCH_DIR, name), encoding="utf-8") as fh:
        return fh.read()

def _html(t):
    """Escape text but keep the few inline tags used in data/places.txt."""
    t = esc(t)
    t = re.sub(r'&lt;a href=&quot;(.*?)&quot; rel=&quot;noopener&quot;&gt;(.*?)&lt;/a&gt;', r'<a href="\1" rel="noopener">\2</a>', t)
    t = re.sub(r'&lt;(/?)em&gt;', r'<\1em>', t)
    return t

# ---- map positions of their places (markers.md, from their map)
MARKERS = {}
for ln in _arch("markers.md").splitlines():
    c = [x.strip() for x in ln.strip().strip("|").split("|")]
    if len(c) == 7 and c[1][:1].isdigit():
        MARKERS[c[0].replace("  ", " ")] = (float(c[1]), float(c[2]))
_titles = {}
for chunk in _arch("text-location-pages.txt").split("===== ")[1:]:
    _l = chunk.split("\n")
    _titles[_l[0].strip()] = _l[1].strip().replace("  ", " ")
PLACE_LL = {s: MARKERS[t] for s, t in _titles.items() if t in MARKERS}

# ---- our edited texts
PLACES = []
cur = None
for ln in open(os.path.join(OUT, "data", "places.txt"), encoding="utf-8"):
    ln = ln.rstrip("\n")
    if ln.startswith("#") and not ln.startswith("##"):
        continue
    if ln.startswith("@@ "):
        f = [x.strip() for x in ln[3:].split("|")]
        slug, home, title = f[:3]
        ll = tuple(float(x) for x in f[3].split(",")) if len(f) > 3 else PLACE_LL.get(slug)  # optional "| lat,lon" for our own places
        cur = dict(slug=slug, home=home, title=title, secs=[], ll=ll)
        PLACES.append(cur)
    elif ln.startswith("## "):
        cur["secs"].append((ln[3:].strip(), []))
    elif ln.strip():
        t = ln.strip()
        cur["secs"][-1][1].append(f'<p class="note">{_html(t)}</p>' if t.startswith("Source") else f"<p>{_html(t)}</p>")

def _maplink(p):
    if not p["ll"]:
        return ""
    lat, lon = p["ll"]
    return (f'<p class="xlink"><a href="map.html?at={lat:.5f},{lon:.5f}&amp;n={urllib.parse.quote(p["title"])}">'
            f'Show {esc(p["title"])} on the map →</a></p>')

def _place_secs(p):
    out = [(h, list(ps)) for h, ps in p["secs"]]
    out[-1][1].append(_maplink(p))
    return out

# ---- two new stops on the main line, between Mount Jerome and St Patrick's
_sp = next(s for s in STOPS if s["slug"] == "st-patricks")
_move = [sec for sec in _sp["sections"] if sec[0] in ("Through the Liberties", "The Blackpitts tanners", "Donore Avenue, 1901")]
_sp["sections"] = [sec for sec in _sp["sections"] if sec not in _move]
_sp["place"] = "Patrick Street"
NEW_STOPS = [
 dict(slug="blackpitts", name="Blackpitts", place="Clanbrassil Street and Warrenmount",
      teaser="Tanners’ pits, mill streams and a river that marked a boundary.",
      brief="North of the canal the river runs underground past Warrenmount to Blackpitts, a district of tanners and mills named after the pits along the stream.",
      sections=_move + [("Warrenmount and the Double Mills", [
       "South of Mill Street the Poddle runs in a culvert along the northern boundary of Presentation Secondary School, Warrenmount. Just north of the school was the millpond of the Double Mills, built by St Thomas’s Abbey in the Middle Ages, which went on driving a mill into the 20th century. The Tenter Water, the side channel from Donore, ran here to feed it.",
       gal(("warrenmount-monuments-map", "The recorded monuments around Warrenmount: the Double Mills (DU018-020398) and a water mill (DU018-020092) just north of the school. Figure 15.1, sheet 16 of 27, BusConnects Tallaght/Clondalkin to City Centre scheme, An Bord Pleanála case ABP-316828-23. Base map © Ordnance Survey Ireland, licence 2023/CYAL50298388, National Transport Authority. Extract.")),
       '<p class="xlink"><a href="planning-warrenmount-school.html">What the school’s planning file says →</a></p>']),
      ("The millstone and the mill stream today", [
       "The Blackpitts student accommodation, built in 2018 between Blackpitts and the wall of Warrenmount Convent, keeps two reminders of the river. By the courtyard steps stands an old millstone, split in two, recovered during the excavation of the site. Its plaque says it was a central part of a flour and oil mill that stood here from the 16th century to the 19th, powered by the old mill stream from the Poddle, and that the stream’s route is marked by the different paving to the south of the courtyard. That is the double mill for oil and flour that gave Mill Street its name.",
       "Along the site’s western edge, under the old stone wall, the Poddle itself runs in the open for a short stretch, between gabion walls and overgrown with shrubs.",
       '<p class="xlink"><a href="mill-sites.html#mill-street">The Mill Street mill →</a> · <a href="map.html?mill=photo-blackpitts-millstone">Where the photos were taken →</a></p>'])],
      images=[("blackpitts-millstone", "The old millstone at the Blackpitts student accommodation, recovered when the site was excavated. Its plaque says it was part of a flour and oil mill on this site from the 16th to the 19th century, powered by the mill stream from the River Poddle. Photo: Mark Finegan, December 2026."),
              ("blackpitts-open-channel", "The Poddle in the open, between gabion walls, under the old stone wall at the western edge of the Blackpitts student accommodation. Photo: Mark Finegan, December 2026.")]),
 dict(slug="cross-poddle", name="Cross Poddle", place="New Row and Dean Street",
      teaser="Where six streets met at the old crossing of the river.",
      brief="The Poddle’s old crossing at Dean Street, once called Cross Poddle, and the covered channels known as the Poddle Hole.",
      sections=[], images=[]),
]
_i = STOPS.index(_sp)
STOPS[_i:_i] = NEW_STOPS
for _s in NEW_STOPS:
    _s["plan"] = []
STOP_BY = {s["slug"]: s for s in STOPS}

# ---- meanders: short detours off the main line, each its own page
MEANDERS = [
 dict(slug="meander-dolphins-barn", name="Dolphin’s Barn and the City Watercourse", parent="stone-boat", place="Rutland Avenue to James’s Street",
      teaser="Follow the third of the water that left at the Stone Boat, past Shaw’s mill and the Back of the Pipes to the City Basin.",
      ll=(53.33350, -6.29120)),
 dict(slug="meander-st-jamess-gate", name="Guinness and St James’s Gate", parent="st-patricks", place="Thomas Street and James’s Street",
      teaser="Where Guinness got its water: not the Liffey but the Poddle, diverted by the monks in 1245 into the City Watercourse by a stone boat. Plus how Arthur Guinness defended that water with a pickaxe in 1775.",
      ll=(53.34330, -6.28700), own=True),  # poddle.ie's own research, not the history group's
 dict(slug="meander-abbey-stream", name="Along the Abbey Stream", parent="mount-jerome", place="Harold’s Cross to Marrowbone Lane",
      teaser="The monks’ mill stream, from the Hospice under the canal to Donore Avenue, Mill Street and Marrowbone Lane.",
      ll=(53.33300, -6.28260)),
 dict(slug="meander-liberties", name="The Liberties", parent="cross-poddle", place="The Coombe, Cork Street and Meath Street",
      teaser="The old manors outside the walls, their weavers and the Poddle Guard.",
      ll=(53.33900, -6.27900)),
 dict(slug="meander-christ-church", name="Christ Church Cathedral", parent="ship-street-little", place="Christchurch Place",
      teaser="The cathedral on the ridge above the river, where St Patrick’s came when it flooded.",
      ll=(53.34340, -6.27140)),
 dict(slug="meander-bank-tunnel", name="The Dame Street bank tunnel, 1985", parent="palace-street", place="Dame Street and Palace Street",
      teaser="Easter 1985: a gang crawled through the tunnels under Dame Street to rob the bank beside the Poddle, and came up in the ladies’ toilet.",
      ll=(53.34418, -6.26610), own=True),  # from the clips on the Media page (Mark, 12 Nov 2026)
 dict(slug="meander-tymon-north", name="Tymon North: the beech wood and the weir", parent="tymon", place="Tymon Park, west of the M50",
      teaser="Over the M50 footbridge to the river at its wildest, winding through a beech wood past a little weir, where otters have lived since 2020.",
      ll=(53.30113, -6.34283), own=True),  # Mark's photo locations, Dec 2026
 dict(slug="meander-tymon-castle", name="A route less taken: Tymon Castle and the esker", parent="tymon", place="Tymon Lane, Tymon North",
      teaser="Along Tymon Lane on an Ice Age ridge to the site of Tymon Castle, the tower house that stood above the river until 1960.",
      ll=(53.2883, -6.3606), own=True),
 dict(slug="meander-st-andrews", name="St Andrew’s and Grafton Street", parent="palace-street", place="St Andrew Street",
      teaser="A church that began in the fields by the Poddle, and a street closed for a river it never touched.",
      ll=(53.34360, -6.26120)),
]
MEANDER_BY = {m["slug"]: m for m in MEANDERS}
for m in MEANDERS:
    m.update(sections=[], images=[], places=[])

# ---- the two Tymon North meanders (Dec 2026), also optional stops on the Tymon school walk (build_walks.py)
_tn = MEANDER_BY["meander-tymon-north"]
_tn["images"] = [("tymon-beech-wood", "The Poddle running through the beech wood in Tymon North. Photo: Mark Finegan."),
                 ("tymon-weir", "The small weir a little upstream of the beech wood. Photo: Mark Finegan.")]
_tn["sections"] = [
 ("Getting there", [
  "Tymon Park is split in two by the M50. To reach the western half, Tymon North, cross the motorway by the footbridge at the south of the park, about 1.2 km from the Limekiln lake, then follow the river back north towards the motorway. The beech wood is just west of the M50, opposite the Limekiln lake."]),
 ("The beech wood and the weir", [
  "Here the river is at its wildest in the city: a stream winding between beech trees over a carpet of leaves, with a small weir just upstream. West of the motorway the Poddle first follows its old line beside Tymon Lane, then a new course of ponds, cascades and waterfalls made in the 1980s, linked by sluices and underground channels. A dense clay called marl holds the water without a liner.",
  "Otters have moved into the upper river since 2020, and in September that year a holt, an otter’s den, was found in Tymon North. Below the wood the river leaves through a pair of arched tunnels under the M50 and carries on into the eastern park."]),
]
_tn["sections"].append(("More", ['This is also optional stop 5 on the <a href="walk-tymon.html#stop-5">Tymon Park school walk</a>. See also <a href="m50-crossing.html">the M50 crossing</a> and <a href="wildlife.html">the wildlife of the Poddle</a>.']))
_tc = MEANDER_BY["meander-tymon-castle"]
_tc["images"] = [("timon-castle-1791", "Timon Castle, Co. Dublin, an engraving of 1791.")]
_tc["sections"] = [
 ("A route less taken", [
  "From the beech wood, carry on west through Tymon North to Tymon Lane, about 2 km further. It is the quietest part of the park, and few people who follow the river come this far."]),
 ("The esker", [
  "Tymon Lane runs along the top of the Tymon and Greenhills Esker, a long ridge of sand and gravel laid down by a stream flowing under a glacier at the end of the last Ice Age, more than 10,000 years ago. For centuries the lane was the main way between Tallaght and the townlands towards Dublin. Notice how it runs higher than the ground on either side."]),
 ("Tymon Castle", [
  "Beside the lane, on the high ground above the marshy river, stood Tymon Castle, a two-storey tower house thought to date from the 12th or 15th century, built as an outpost of the Pale. It was ruinous by 1547, a place for picnics for generations, and was knocked down as unsafe in 1960. Nothing stands now, but the site is a recorded monument, and local tradition says the castle was built to guard the river’s source."]),
]
_tc["sections"].append(("More", ['The <a href="tymon.html">Tymon</a> stop has the full story of the castle and the estate. This is also the meander on the <a href="walk-tymon.html#stop-m">Tymon Park school walk</a>.']))

# ---- the Dame Street bank tunnel (meander, Nov 2026): the clips are also listed on the Media page
BANK_TUNNEL = [
 ("Television", "AIB bank robbery foiled (RTÉ News, 1985)", "Gardaí examine the tunnel dug towards the AIB on Dame Street, where the alarm foiled the raid.", "https://www.rte.ie/archives/collections/news/21193044-aib-bank-robbery-foiled/"),
 ("Article", "Bungling bank robbers tunnel into ladies’ room (UPI, 10 April 1985)", "The gang dug 25 yards from beside the Castle wall, crawled through sewers and cut into a basement washroom.", "https://www.upi.com/Archives/1985/04/10/Bungling-bank-robbers-tunnel-into-ladies-room/6614481957200/"),
 ("Video", "Dublin’s Hidden Rivers: the wall the robbers broke through", "The film goes into the culvert and shows the wall the gang tried to get through, from about 4:06.", "https://www.youtube.com/watch?v=K5ygnHSLKLY&t=246s"),
 ("Podcast", "Did you know about Dublin’s bank robbery? (98FM)", "A short episode on the Easter 1985 attempt to reach the bank through the city’s tunnels and sewers.", "https://www.98fm.com/podcasts/98fms-did-you-know/did-you-know-about-dublins-bank-robbery"),
]
_bt = MEANDER_BY["meander-bank-tunnel"]
_bt["sections"] = [
 ("Easter 1985", [
  "Over the Easter weekend of 1985 a gang set out to rob the Allied Irish Banks branch on Dame Street without going near its front door. They began on waste ground beside the wall of Dublin Castle and dug a tunnel of about 25 yards, then crawled on through the old sewers and culverts under Dame Street until they were under the bank.",
  "They cut through a basement wall and came up in the ladies’ toilet. The alarm went off, and the gang fled empty-handed. RTÉ News filmed the gardaí examining the tunnel afterwards, and the American news agency UPI sent the story round the world as the “bungling bank robbers”."]),
 ("The river under the bank", [
  "The reports of the time talk of tunnels and sewers and never name the Poddle, but the river is the reason those tunnels are there. Inside the Palace Street gate of the Castle the Poddle divides. McEntee and Corcoran describe it: the more westerly branch flows under the open space beside City Hall before going under Dame Street, and “the eastern branch flows under Palace Street, beside a bank, which a gang of would-be robbers tried to access from the culvert in the 1980s.”",
  "The film Dublin’s Hidden Rivers goes down into the culvert and shows the wall the gang tried to get through, from about 4:06 in. The 98FM podcast Did You Know? tells the story in a few minutes. Where exactly the tunnel met the river is not recorded in these sources."]),
]
_bt["links"] = [(f"{k}: {t}", u) for k, t, d, u in BANK_TUNNEL]
_bt["brief"] = ""

# ---- walk numbering: the Guinness meander is also a numbered stop on the walk (Mark, 12 Nov 2026),
# straight after its parent, St Patrick's. Its page and map pin keep the pint.
MEANDER_BY["meander-st-jamess-gate"]["stop"] = True
WALK = []
for _s in STOPS:
    WALK.append(_s["slug"])
    WALK += [m["slug"] for m in MEANDERS if m["parent"] == _s["slug"] and m.get("stop")]
WALK_N = {slug: i + 1 for i, slug in enumerate(WALK)}
WALK_TOTAL = len(WALK)
WALK_AFTER = {m["parent"]: m for m in MEANDERS if m.get("stop")}            # stop slug -> the meander-stop after it
_order = [x["slug"] for x in STOPS]
WALK_BEFORE = {_order[_order.index(m["parent"]) + 1]: m for m in MEANDERS
               if m.get("stop") and _order.index(m["parent"]) + 1 < len(_order)}   # stop slug -> the meander-stop before it
# pint drawing (our own, not a brand mark), shared with the map
PINT_SVG = ('<svg viewBox="0 0 24 32" width="24" height="32" aria-hidden="true" focusable="false">'
    '<path d="M4.2 3.5h15.6l-1.9 25.1a2 2 0 0 1-2 1.9H8.1a2 2 0 0 1-2-1.9z" fill="#1d130d" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/>'
    '<path d="M4.9 4.3h14.2l-.5 5.6H5.4z" fill="#f2e6c9"/>'
    '<path d="M4.2 3.5c1.2-1.9 3-1.4 4.2-.9 1.3-1.4 3.4-1.4 4.5-.2 1.3-1 3.4-.9 4.4.2 1.2-.4 2.2.2 2.5.9" fill="#f2e6c9" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"/></svg>')

# ---- the page of Henry S. Guinness's notes (Dec 2026). The Guinness Archive gave permission on
# 22 Dec 2026 for use on poddle.ie ONLY, credited "Guinness Archive, Diageo Ireland": never use it
# as a share image, in a map popup, on social media, in print or anywhere else.
HSG_NOTES = "img/guinness-archive-hs-guinness-notes.jpg"
HSG_CREDIT = "Guinness Archive, Diageo Ireland"
def _hsg_fig():
    alt = ("A typed page from notes compiled in the 1930s by Henry S. Guinness, describing the 1775 dispute "
           "between Arthur Guinness and Dublin Corporation over the water of the City Watercourse.")
    cap = (f"The 1775 dispute as told in notes compiled in the 1930s by Henry S. Guinness. "
           f"GDB/CO04.09/0002.04/0009. Courtesy of the {HSG_CREDIT}.")
    return (f'<figure class="fig"><a class="zoom" href="{HSG_NOTES}"><img src="{small(HSG_NOTES)}" alt="{esc(alt)}" loading="lazy"></a>'
            f'<figcaption>{esc(cap)} <a href="{HSG_NOTES}">Open full size</a></figcaption></figure>')
if os.path.exists(os.path.join(OUT, HSG_NOTES)):
    for p in PLACES:
        for h, ps in p["secs"]:
            if p["slug"] == "st-jamess-gate-brewery" and h == "The pickaxe, 1775":
                ps.insert(2, _hsg_fig())

# ---- put each place on its page
for p in PLACES:
    kind, _, target = p["home"].partition(":")
    if kind == "meander":
        MEANDER_BY[target]["sections"] += _place_secs(p)
        MEANDER_BY[target]["places"].append(p)
        p["url"] = f'{target}.html#{slug_id(p["secs"][0][0])}'
    else:
        STOP_BY[kind]["sections"] += _place_secs(p)
        STOP_BY[kind]["merged"] = True
        p["url"] = f'{kind}.html#{slug_id(p["secs"][0][0])}'

for s in STOPS:
    s.setdefault("after", "")
    ms = [m for m in MEANDERS if m["parent"] == s["slug"] and not m.get("stop")]
    if ms:
        s["after"] += ('<section class="watch meanders"><h2>Meander off the walk</h2><p class="note">A detour from this stop, off the main line of the river.</p><ul>'
                       + "".join(f'<li><a href="{m["slug"]}.html">{esc(m["name"])}</a>: {esc(m["teaser"])}</li>' for m in ms) + '</ul></section>')
    if s.get("merged"):
        s["after"] += CREDIT_NOTE

# ---- the extra history: words and phrases on the Origins page, and links from history pages to the walk
_orig = next(h for h in HISTORY if h["slug"] == "origins")
_orig["sections"].append(("Words and phrases", [
  "The river has also been written Pottle, and even, grandly, the Tiber, and in Irish Soulagh or Salach, the dirty one. It left its mark on the language of the Liberties:",
  '<ul class="phrases">'
  '<li><strong>The Poddle Act</strong>: “An Act for preventing the Inundations of the Poddle River in Dublin, and for preserving the Cathedral Church of Saint Patrick and the Houses of the adjoining Inhabitants from the Damages arising therefrom” (1840). <a href="https://www.irishstatutebook.ie/eli/1840/act/58/enacted/en/html" rel="noopener">Read it on the Irish Statute Book</a>.</li>'
  '<li><strong>The Poddle Tax</strong>: paid by houses built over the river, to keep its walls and arches in repair; later charged too on houses that drained into it. <a href="ship-street-little.html#st-nicholas-without">The ratepayers’ meeting of 1829</a>.</li>'
  '<li><strong>The Poddle Hole</strong>: the covered channels near St Patrick’s. <a href="cross-poddle.html#the-poddle-hole">Herrings and a bull</a>.</li>'
  '<li><strong>A Poddle Hole step</strong>: a sudden plunge of the foot in the gutter, to splash whoever was nearest.</li>'
  '<li><strong>The Poddle Guard</strong>: a party of about twenty soldiers kept at a barracks near St Patrick’s from 1725. <a href="meander-liberties.html#the-poddle-guard-and-the-city-sword">The guard in action</a>.</li>'
  '<li><strong>New Row on the Poddle</strong>: the 18th-century name of New Row. <a href="cross-poddle.html#new-row-on-the-poddle">New Row</a>.</li>'
  '<li><strong>Cross Poddle</strong>: the old name of Dean Street until 1826. <a href="cross-poddle.html#cross-poddle">Cross Poddle</a>.</li>'
  '<li><strong>Poddleologist</strong>: Sister Ann Dominica Fitzgerald’s word for anyone who follows the river. <a href="people.html#sister-ann-dominica-fitzgerald">Sister Ann</a>.</li>'
  '<li><strong>At the back of the pipes</strong>: Dublin for “nobody knows where”. <a href="meander-dolphins-barn.html#the-back-of-the-pipes">The Back of the Pipes</a>.</li>'
  '</ul>']))

HIST_WALK = {
 "city-watercourse": [("balrothery-weir.html#templeogue-house", "Templeogue House and the Domvilles"), ("dodder-overflow.html#mount-down-where-the-poddle-begins", "Mount Down, where the watercourse met the Tymon River"),
                      ("meander-dolphins-barn.html", "Meander: Dolphin’s Barn and the City Watercourse"), ("meander-abbey-stream.html", "Meander: along the Abbey Stream")],
 "mills": [("ravensdale.html#ravensdale-mill", "Ravensdale Mill"), ("stone-boat.html#larkfield-mill-and-the-kimmage-garrison", "Larkfield Mill"), ("mount-argus.html#loader-s-park-mill", "Loader’s Park Mill"),
           ("meander-abbey-stream.html#greenmount", "Greenmount spinning mill"), ("meander-dolphins-barn.html#rutland-avenue-and-shaw-s-mill", "Shaw’s mill, Rutland Avenue"), ("st-patricks.html#the-1990-dig-a-medieval-mill", "The medieval mill found in 1990")],
 "floods": [("mount-argus.html#kimmage-road-lower", "Kimmage Road Lower, 1910 and 1985"), ("meander-dolphins-barn.html#dolphin-s-barn", "Rutland Cottages, 1937"), ("dodder-overflow.html#willington-and-osprey", "Osprey Drive, 1978"),
            ("ravensdale.html#poddle-park-and-st-martin-s", "Poddle Park, 2002"), ("ship-street-little.html#the-pool-at-ship-street", "Ship Street and the Castle Yard, 1784")],
 "second-diversion": [("stone-boat.html#tonguefield", "Tonguefield and the two branches"), ("meander-dolphins-barn.html#st-thomas-s-abbey", "St Thomas’s Abbey")],
 "heart-of-dublin": [("ship-street-little.html#st-michael-le-pole", "St Michael le Pole"), ("dubh-linn.html#under-the-castle-yards", "Under the Castle yards")],
 "1719-act": [("balrothery-weir.html#templeogue-house", "Templeogue House, where the city’s water crossed private land")],
}
for h in HISTORY:
    h.setdefault("after", "")
    if HIST_WALK.get(h["slug"]):
        h["after"] += ('<section class="watch walk-links"><h2>On the walk</h2><ul>'
                       + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in HIST_WALK[h["slug"]]) + '</ul></section>')

# ---- pictures gathered by the history group (data/crumlin-pics.txt), shown in black and white
_pics = {}
for _l in open(os.path.join(OUT, "data", "crumlin-pics.txt"), encoding="utf-8"):
    if _l.startswith("#") or not _l.strip():
        continue
    _slug, _num, _name, _cap = [x.strip() for x in _l.split("|", 3)]
    _pics.setdefault(_slug, []).append(("crumlin/" + _name, _cap))
PICS_NOTE = '<p class="note">Pictures gathered by the Crumlin and Walkinstown History Group for their Poddle research, shown here in black and white. If you know more about any of them, or hold the rights to one, please <a href="about.html">get in touch</a>.</p>'
for _slug, _items in _pics.items():
    _t = STOP_BY.get(_slug) or MEANDER_BY.get(_slug) or next(h for h in HISTORY if h["slug"] == _slug)
    # the City Watercourse page credits the group in captions only, not in its text
    _note = PICS_NOTE.replace("Pictures gathered by the Crumlin and Walkinstown History Group for their Poddle research, shown here", "Pictures from the archive, shown") if _slug == "city-watercourse" else PICS_NOTE
    _t["sections"].append(("Pictures from the archive", [gal(*_items), _note]))

# meander pages' own notes (set before the People boxes are added)
for m in MEANDERS:
    m["brief"] = ""
    m["after"] = ("" if m.get("own") else CREDIT_NOTE) + f'<p class="xlink"><a href="map.html?meander={m["slug"]}">See this meander on the map →</a></p>'
def _stop_n(slug):
    return WALK_N[slug]
def _stop_i(slug):
    return [s["slug"] for s in STOPS].index(slug)

# ---- People: everyone whose story touches the river, from the existing pages and the group's research
PEOPLE = [
 dict(name="Sister Ann Dominica Fitzgerald", dates="died 2006", tag="The first Poddleologist",
      paras=["A Dominican nun from Blackrock who taught at Muckross Park in Donnybrook, Sister Ann made the Poddle her cause. She traced it on foot through the Liberties, falling in twice along the way, photographed stretches that were about to vanish, and argued that its meeting with the Liffey formed the Dubh Linn that gave the city its name. She coined the word “Poddleologist” for anyone who follows the river.",
             "In the early 1970s she campaigned against the building over of the City Watercourse at Templeogue, frustrated by what she saw as apathy and poor planning, and won the support of Seán Rothery, chairman of An Taisce. She wrote the narration for John Gleeson’s 16mm film of the watercourse, led walks along the river for the 1973 Dublin Arts Festival, and wrote “Down the Old Poddle” for The Liberties of Dublin (1973). She died on 10 March 2006."],
      links=[("city-watercourse.html#the-poddleologist", "Saving the watercourse"), ("ship-street-little.html#an-underground-river", "“An underground river!”"), ("dodder-overflow.html#willington-and-osprey", "Willington and the watercourse"), ("meander-abbey-stream.html#sweeney-s-terrace-and-mill-street", "Her walk to Warrenmount")]),
 dict(name="Red Hugh O’Donnell", dates="1572–1602", tag="Escaped from Dublin Castle by the river",
      paras=["Heir to the O’Donnells of Tír Chonaill, Red Hugh was kidnapped at fifteen in 1587, lured aboard a ship at Rathmullan, and held in Dublin Castle as a hostage. A first escape in 1590 failed. At Christmas 1591 he and Henry and Art O’Neill got free of their fetters, let themselves down by a rope into the Poddle where it ran under the Castle, crossed the moat and fled into the Wicklow mountains in deep snow. Art O’Neill died of cold, and Red Hugh lost his big toes to frostbite before the O’Byrnes of Glenmalure brought them to safety. He went on to lead the Nine Years’ War with Hugh O’Neill."],
      links=[("dubh-linn.html#defence", "The moat and the escape")]),
 dict(name="The Domvilles of Templeogue", dates="1688–1768", tag="Held the city’s water to ransom",
      paras=["Sir Thomas Domville took Templeogue House after the Talbots lost it in 1688, and with it control of the City Watercourse that crossed his land. His son Sir Compton Domville made the watercourse the centrepiece of his gardens, and is remembered for using it as a weapon: when his nephew Lord Santry was condemned for killing a tavern porter in 1739, Sir Compton is said to have threatened to cut off the city’s water unless Santry was spared. Santry was pardoned. The story is famous, though how much the threat decided it is debated."],
      links=[("balrothery-weir.html#guarding-the-water", "Guarding the water"), ("balrothery-weir.html#templeogue-house", "Templeogue House")]),
 dict(name="John Le Decer", dates="mayor 1302–1324", tag="The mayor who built the city’s fountain",
      paras=["Six times mayor of Dublin (1302, 1305, 1307 to 1309 and 1324), Le Decer paid for public works himself. In 1308 he had the watercourse cleaned and faced with stone, and built a marble cistern at Cornmarket, by St Audoen’s, fed from the City Watercourse. People called it Le Decer’s fountain, or the High Pipe. Tradition says he set the “Lucky Stone”, an early grave slab, beside it, and that whoever drank there had good luck."],
      links=[("balrothery-weir.html#rebuilt-over-the-centuries", "Rebuilding the watercourse"), ("city-watercourse.html#water-for-the-city", "Water for the city")]),
 dict(name="Jonathan Swift", dates="1667–1745", tag="Dean of St Patrick’s, on the river’s island",
      paras=["Swift was Dean of St Patrick’s from 1713 until his death, in a cathedral built on an island between two streams of the Poddle, with the water a few feet beneath its floor. He opposed a plan to crown its tower with a brick spire. One account says the Poddle Guard was set up in 1725 to stop him rousing the crowds of the Liberties against the government; others say it simply policed the rough ground by the cathedral. He left most of his fortune to found St Patrick’s Hospital, which still cares for patients today."],
      links=[("st-patricks.html#a-cathedral-on-wet-ground", "A cathedral on wet ground"), ("meander-liberties.html#the-poddle-guard-and-the-city-sword", "The Poddle Guard")]),
 dict(name="Arthur Guinness", dates="1725–1803", tag="Brewed with the City Watercourse",
      paras=["On 31 December 1759 Arthur Guinness took a lease of the disused brewery at St James’s Gate from Mark Rainsford, for 9,000 years at £45 a year. The lease gave him free use of “the said Pipe water or City Water Course”, the water the City Watercourse carried down from the Dodder and the Poddle to the City Basin beside the brewery.",
             "When Dublin Corporation came with the Sheriff in May 1775 to fill in his channel, he took a pickaxe from one of the workmen and told them the water was his and he would defend it. The quarrel ended in a compromise in the mid-1780s, when he agreed to pay £10 a year for the water."],
      links=[("meander-st-jamess-gate.html#arthur-guinness-s-lease", "Arthur Guinness’s lease"), ("meander-st-jamess-gate.html#the-pickaxe-1775", "The pickaxe, 1775"), ("meander-dolphins-barn.html#the-city-basin", "The City Basin")]),
 dict(name="Sir Benjamin Lee Guinness", dates="1798–1868", tag="Restored St Patrick’s on its island",
      paras=["Arthur Guinness’s grandson ran the brewery and was Lord Mayor of Dublin in 1851. Between 1860 and 1865 he paid for the great restoration of St Patrick’s Cathedral, when it was feared the building, standing on wet ground between two streams of the Poddle, might collapse. His statue stands outside the cathedral."],
      links=[("st-patricks.html#out-of-sight", "Out of sight"), ("meander-st-jamess-gate.html#the-guinness-family-by-the-poddle", "The Guinness family by the Poddle")]),
 dict(name="Lord Iveagh (Edward Cecil Guinness)", dates="1847–1927", tag="Rebuilt the Poddle valley",
      paras=["The third son of Sir Benjamin Lee Guinness, Edward Cecil Guinness ran the brewery and was made Lord Iveagh in 1891. Around 1900 the streets between St Patrick’s and Bride Street, the “Poddle valley”, were some of the worst slums in the city, with houses sinking into the river beneath them. Lord Iveagh cleared them and laid out St Patrick’s Park, opened in 1902, and his Iveagh Trust built the Bull Alley flats (1901 to 1906), the Iveagh Hostel and the Iveagh Baths on Bride Road (1906), and the Iveagh Play Centre (1915). He also paid for the Iveagh Markets on Francis Street.",
             "The Corporation moved part of the river to give the new buildings firm ground, and in 1902 thanked him for a gift of £1,400 towards completing the new channel from the cathedral to where the two branches met. During the works of 1901 the old carved stone thought to mark St Patrick’s Well was found in the culvert beside the cathedral."],
      links=[("st-patricks.html#out-of-sight", "Out of sight"), ("st-patricks.html#the-iveagh-buildings", "The Iveagh Buildings"), ("st-patricks.html#between-two-streams", "St Patrick’s Well"), ("meander-st-jamess-gate.html#the-guinness-family-by-the-poddle", "The Guinness family by the Poddle"), ("blackpitts.html#washing-rights-in-the-poddle", "Guinness workers at Blackpitts")]),
 dict(name="George Carr Shaw", dates="1814–1885", tag="The playwright’s father, a reluctant miller",
      paras=["Born in Kilkenny, a civil servant who sold his pension for £500 and went into the flour trade, George Carr Shaw ran Rutland mill on the City Watercourse with his partner Clibborn. His son, George Bernard Shaw, described a business that “did not work the industry: it worked them”, and his father laughing helplessly in an empty corner of the warehouse after a customer’s bankruptcy all but ruined them. The mill kept him until he died in 1885."],
      links=[("meander-dolphins-barn.html#rutland-avenue-and-shaw-s-mill", "Shaw’s mill, Rutland Avenue"), ("mills.html", "The mills")]),
 dict(name="Sir Frederick Shaw", dates="1799–1876", tag="Recorder of Dublin, at Kimmage",
      paras=["Recorder of Dublin from 1830 to 1876 and MP for the city and then Dublin University, Shaw lived at Kimmage House, on the Poddle, from 1829 until he died. He remodelled it in the Tudor style, built Whitehall Road as its new approach, and married Thomasina Emily Jocelyn, a granddaughter of the Earl of Roden. His granddaughter Flora Shaw named Nigeria."],
      links=[("kimmage-manor.html#frederick-shaw", "Frederick Shaw"), ("kimmage-manor.html#from-kimmage-house-to-kimmage-manor", "From Kimmage House to Kimmage Manor")]),
 dict(name="The Plunketts", dates="1914–1916", tag="Larkfield and the Kimmage Garrison",
      paras=["Countess Plunkett held the lease of Larkfield, the old mill on the Poddle by Sundrive Road, and her sons, Joseph Mary Plunkett among them, made it a base for the Volunteers: a store for the Howth guns of 1914 and, before Easter 1916, home to the Kimmage Garrison. Joseph Mary Plunkett signed the Proclamation and was executed after the Rising."],
      links=[("stone-boat.html#larkfield-mill-and-the-kimmage-garrison", "Larkfield Mill and the Kimmage Garrison"), ("ravensdale.html#mill-country", "Mill country")]),
 dict(name="Archbishops Comyn and de Loundres", dates="1181–1228", tag="Built on the river’s island",
      paras=["John Comyn, the first Norman archbishop of Dublin, built his palace of St Sepulchre beside the Poddle and made the little church on its island collegiate in 1191. His successor, Henry de Loundres, raised it to a cathedral, and was granted the manor of Tymon by King John in 1216."],
      links=[("st-patricks.html#a-cathedral-on-wet-ground", "A cathedral on wet ground"), ("cross-poddle.html#st-sepulchre-s-palace", "St Sepulchre’s Palace"), ("tymon.html#tymon-estate", "Tymon estate")]),
 dict(name="Mary Aikenhead", dates="1787–1858", tag="Founded the Hospice on the river",
      paras=["Founder of the Religious Sisters of Charity and of St Vincent’s Hospital, she bought Greenmount at Harold’s Cross in 1845, on the banks of the Poddle, and made it the congregation’s mother house. Our Lady’s Hospice grew from it."],
      links=[("meander-abbey-stream.html#our-lady-s-hospice", "Our Lady’s Hospice"), ("mount-jerome.html#greenmount-and-the-hospice", "Greenmount and the Hospice")]),
 dict(name="The Pims", dates="19th century", tag="Quaker mill owners at Greenmount",
      paras=["The Quaker Pim family, Thomas, Jonathan and Joseph Robinson Pim of Pim Brothers, enlarged the Greenmount mill on the Poddle into the Greenmount Spinning Company, making cotton, linen and Irish poplin, and were known for their work for better conditions and charity."],
      links=[("meander-abbey-stream.html#greenmount", "Greenmount")]),
 dict(name="Saint Charles of Mount Argus", dates="1821–1893", tag="The healer by the river",
      paras=["Charles Houben, a Dutch Passionist, came to the new monastery at Mount Argus in 1857, where the Poddle ran through the grounds. Crowds came to him for healing. He was canonised in 2007."],
      links=[("mount-argus.html#saint-charles", "Saint Charles"), ("mount-argus.html#the-first-mount-argus", "The first Mount Argus")]),
 dict(name="Mary Agnes Hammond", dates="died 1956", tag="Landlady with washing rights in the Poddle",
      paras=["Daughter of the builder Arthur Hammond, she inherited 150 houses around Blackpitts in 1902, many let to Guinness workers, with the right to wash in the River Poddle written into the deeds. She is remembered as a British spy during and after the First World War."],
      links=[("blackpitts.html#washing-rights-in-the-poddle", "Washing rights in the Poddle")]),
 dict(name="Zozimus (Michael Moran)", dates="c. 1794–1846", tag="The blind rhymer of the Liberties",
      paras=["The street balladeer Michael Moran, known as Zozimus, was born in Faddle Alley off Blackpitts and died in Patrick Street, both on the river’s course. A play about him, Zoz, was staged at the Olympia, over the Poddle, in 1975."],
      links=[("blackpitts.html#through-the-liberties", "Through the Liberties")]),
 dict(name="Dan Lowrey", dates="1879", tag="Built a music hall over the river",
      paras=["Dan Lowrey opened the Star of Erin music hall on Dame Street in 1879, now the Olympia. The Poddle beneath it decided where the stage went and why the audience still comes in through a tunnel."],
      links=[("palace-street.html#the-olympia-and-the-river", "The Olympia and the river")]),
 dict(name="Spencer Harty", dates="City Surveyor, 1890s–1900s", tag="The engineer who found St Patrick’s Well",
      paras=["As Dublin’s Borough Surveyor, Harty dealt with the open river at Donore Avenue and rebuilt the culverts in the Liberties. In June 1901, opening the old arched course of the Poddle in Patrick Street, he found the stone marking St Patrick’s Well."],
      links=[("blackpitts.html#donore-avenue-1901", "Donore Avenue, 1901"), ("st-patricks.html#between-two-streams", "Between two streams")]),
 dict(name="James Joyce", dates="1882–1941", tag="Put the Poddle in Ulysses",
      paras=["Joyce gave the river a sentence in Ulysses, misplacing its mouth at Wood Quay: “Poddle river hung out in fealty a tongue of liquid sewage.”"],
      links=[("liffey.html#ulysses", "Ulysses")]),
]
for pp in PEOPLE:
    pp["id"] = slug_id(pp["name"])

# ---- Portraits (Nov 2026): openly licensed / public-domain images, black and white, credited.
# Keyed by person id; a portrait is only shown once its file exists in img/people/.
# Sources and licences are also listed in img/people/SOURCES.md.
import os as _os
PORTRAITS = {}
_pj = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data", "portraits.json")
if _os.path.exists(_pj):
    PORTRAITS = _json.load(open(_pj, encoding="utf-8"))

def _portrait(pp):
    p = PORTRAITS.get(pp["id"])
    if not p or not _os.path.exists(_os.path.join(_os.path.dirname(_pj), "..", p["src"])):
        return ""
    return (f'<figure class="portrait"><img src="{esc(p["src"])}" alt="{esc(p["alt"])}" width="{p.get("w", 240)}" height="{p.get("h", 300)}" loading="lazy" decoding="async">'
            f'<figcaption>{esc(p["caption"])}. <a href="{esc(p["source_url"])}">{esc(p["credit"])}</a>' + (f', {esc(p["licence"])}' if p.get("licence") else ".") + '</figcaption></figure>')
PEOPLE_ON = {}
for pp in PEOPLE:
    for u, _t in pp["links"]:
        PEOPLE_ON.setdefault(u.split(".html")[0], []).append(pp)
for it in STOPS + HISTORY + MEANDERS:
    ps = []
    for pp in PEOPLE_ON.get(it["slug"], []):
        if pp not in ps:
            ps.append(pp)
    if ps:
        box = ('<section class="watch people-links"><h2>Poddle People</h2><ul>' + "".join(
               f'<li><a href="people.html#{pp["id"]}">{esc(pp["name"])}</a>: {esc(pp["tag"])}</li>' for pp in ps) + '</ul></section>')
        it["after"] = box + it.get("after", "")

# people with a portrait come first, otherwise in the order above
PEOPLE.sort(key=lambda pp: not _portrait(pp))
people_body = ('<div class="wrap page"><header class="page-head"><p class="kicker">People</p><h1>Poddle People</h1>'
  '<p class="dek">Archbishops and rebels, millers and nuns, a dean, a spy and a playwright’s father: the people whose lives ran alongside the river. Each links to the places on the walk and in the history where their story is told.</p></header>'
  '<nav class="arch-toc" aria-label="People on this page"><ul>' + "".join(f'<li><a href="#{pp["id"]}">{esc(pp["name"])}</a></li>' for pp in PEOPLE) + '</ul></nav>'
  '<div class="page-grid solo"><div class="text">'
  + "".join(f'<section id="{pp["id"]}" class="person"><h2>{esc(pp["name"])}</h2><p class="when">{esc(pp["dates"])} <span>·</span> {esc(pp["tag"])}</p>' + _portrait(pp)
            + "".join(f"<p>{esc(x)}</p>" for x in pp["paras"])
            + '<p class="on-site">On poddle.ie: ' + " · ".join(f'<a href="{u}">{esc(t)}</a>' for u, t in pp["links"]) + '</p></section>' for pp in PEOPLE)
  + CREDIT_NOTE + '</div></div></div>')
write("people.html", shell("people", f"Poddle People · {SITE}",
      "The people whose lives ran alongside Dublin’s River Poddle: Red Hugh O’Donnell, Dean Swift, the Domvilles, Sister Ann Dominica Fitzgerald, Lord Iveagh and more.", people_body, "people.html"))

# DCLA waterworks map extracts on stop, history and meander pages (build_dcla.py)
exec(open(os.path.join(OUT, "build_dcla.py"), encoding="utf-8").read())

# ---- meander pages
for m in MEANDERS:
    par = STOP_BY[m["parent"]]
    nxt = STOPS[_stop_i(m["parent"]) + 1] if _stop_i(m["parent"]) + 1 < len(STOPS) else None
    if m.get("stop"):
        kicker = f'Stop {WALK_N[m["slug"]]} of {WALK_TOTAL} <span>·</span> {esc(m["place"])} <span>·</span> on the City Watercourse'
        back = ("walk.html", "The river walk")
    else:
        kicker = f'Meander <span>·</span> off Stop {_stop_n(m["parent"])}, {esc(par["name"])}'
        back = (f'{par["slug"]}.html', f'Back to Stop {_stop_n(m["parent"])}: {par["name"]}')
    body = article(m, kicker, (par["slug"], par["name"]), (nxt["slug"], nxt["name"]) if nxt else None, back)
    if m.get("stop"):
        body = body.replace("<span>Upstream</span>", "<span>Previous stop</span>").replace("<span>Downstream</span>", "<span>Next stop</span>")
    else:
        body = body.replace("<span>Upstream</span>", "<span>Back to the walk</span>").replace("<span>Downstream</span>", "<span>Next stop on the walk</span>")
    if m["places"]:
        toc = '<nav class="arch-toc" aria-label="On this meander"><ul>' + "".join(f'<li><a href="#{slug_id(p["secs"][0][0])}">{esc(p["title"])}</a></li>' for p in m["places"]) + '</ul></nav>'
        body = body.replace('<div class="page-grid solo">', toc + '<div class="page-grid solo">', 1)
    write(f'{m["slug"]}.html', shell(m["slug"], f'{m["name"]} · Meander · {SITE}',
          f'{m["teaser"]} A meander off the River Poddle walk, at {m["place"]}, Dublin.', body, "walk.html", article=True))

# ---- the newspaper index, as a sub-page of Media (headlines, rolled up by theme)
NEWS = _json.loads(_arch("news-index.json"))
THEME_NAMES = {"flooding": "Floods", "churches": "Churches", "building-development": "Buildings and planning", "mills": "Mills and industry",
  "culverts": "Culverts", "river-works": "River works", "water-supply": "Water supply", "litter-pollution": "Litter and pollution", "bridges": "Bridges",
  "people": "People", "accidents": "Accidents", "crime": "Crime", "schools": "Schools", "arts": "Arts", "alcohol": "Alcohol", "tunnel": "Tunnels",
  "poddle-guard": "The Poddle Guard", "poddle-tax": "The Poddle Tax", "general-information": "General"}
for n in NEWS:
    n["themes"] = [t for t in n["themes"] if t in THEME_NAMES] or ["general-information"]
    n["title"] = n["title"].strip()
_count = {}
for n in NEWS:
    _count[n["themes"][0]] = _count.get(n["themes"][0], 0) + 1
_order = [t for t in THEME_NAMES if t in _count]
NEWS.sort(key=lambda n: n["title"].lower().lstrip("‘'\"“"))

# ---- one page per newspaper article. Before 1950: the corrected transcription in full. Later: a summary, a short quote and the citation.
ARTS = {a["slug"]: a for a in _json.loads(_arch("articles.json"))}
SCANS = _json.loads(_arch("scans.json"))  # slug -> number of pages; images of the original cuttings, pre-1950 articles only
def _cite(a):
    bits = [a["source"] or "Newspaper not identified", a["date"]]
    if a.get("page"):
        bits.append(f'page {a["page"]}')
    return ", ".join(bits)
def _news_li(n):
    a = ARTS.get(n["slug"])
    if not a:
        return f'<li>{esc(n["title"])}</li>'
    star = ' <span class="star" title="A notable story">★</span>' if a["notable"] else ""
    return (f'<li><a href="news-{a["slug"]}.html">{esc(n["title"])}</a>{star}<small class="news-meta">{esc(_cite(a))}</small>'
            f'<span class="news-sum">{esc(a["summary"])}</span></li>')
_NEWS_BY = {n["slug"]: n for n in NEWS}
_ARTS_ORDER = sorted(ARTS.values(), key=lambda a: (a["year"], a["title"].lower()))
for _i, a in enumerate(_ARTS_ORDER):
    if a["mode"] == "full":
        main = "".join(f'<p>{esc(p)}</p>' for p in a.get("text", []))
        foot = (f'<p class="note">Transcribed by volunteers of the {CWHG} and checked against the original for poddle.ie. '
                'Spelling and punctuation follow the original; words in square brackets could not be read with certainty.</p>')
    else:
        main = (f'<p class="lede">{esc(a["summary"])}</p>'
                + (f'<blockquote class="news-quote"><p>{esc(a["quote"])}</p></blockquote>' if a["quote"] else ""))
        foot = ('<p class="note">This article is still in copyright, so we give a summary and a short quotation rather than the full text. '
                'It can be read in the newspaper’s archive or on microfilm at Dublin City Library and Archive, Pearse Street.</p>')
    note = f'<p class="note">{esc(a["note"])}</p>' if a["note"] else ""
    themes = " · ".join(esc(THEME_NAMES[t]) for t in _NEWS_BY.get(a["slug"], {}).get("themes", []) if t != "general-information")
    prev = _ARTS_ORDER[_i - 1] if _i else None
    nxt = _ARTS_ORDER[_i + 1] if _i + 1 < len(_ARTS_ORDER) else None
    pn = ('<nav class="pn news-pn" aria-label="Other articles">'
          + (f'<a href="news-{prev["slug"]}.html"><span>Earlier</span>{esc(prev["title"])}</a>' if prev else '<span></span>')
          + (f'<a class="next" href="news-{nxt["slug"]}.html"><span>Later</span>{esc(nxt["title"])}</a>' if nxt else '<span></span>') + '</nav>')
    body = ('<div class="wrap page narrow"><p class="crumb"><a href="media.html?show=news">The Poddle in the newspapers</a></p>'
            '<article class="news-article"><header class="page-head news-head">'
            + (f'<a class="zoom news-thumb-link" href="img/scans/{a["slug"]}.jpg" title="See the original cutting"><img class="news-thumb scan" src="img/scans/thumb/{a["slug"]}.jpg" alt="The original cutting from the {esc(a["source"] or "newspaper")}" loading="lazy"></a>'
               if a["slug"] in SCANS else '<img class="news-thumb" src="img/newspaper-article.svg" alt="" width="120" height="150">')
            + f'<div><p class="kicker">{esc((a["source"] or "Newspaper").split(";")[0])} · {esc(a["date"])}</p><h1>{esc(a["title"])}</h1>'
            f'<p class="news-cite">{esc(_cite(a))}' + (f' · {themes}' if themes else '') + '</p>'
            + (f'<p class="news-orig"><a class="zoom" href="img/scans/{a["slug"]}.jpg">See the original cutting</a>'
               + "".join(f' · <a class="zoom" href="img/scans/{a["slug"]}-{k}.jpg">part {k}</a>' for k in range(2, SCANS.get(a["slug"], 1) + 1)) + '</p>' if a["slug"] in SCANS else '')
            + '</div></header>'
            f'<div class="news-text">{main}</div>{note}{foot}'
            f'<p class="note credit">Found by volunteers of the {CWHG} for the Poddle River History Project. '
            f'<a href="{esc(a["cwhg"])}" rel="noopener">See it on their site</a> · <a href="media.html#poddle-research">About their research</a>.</p>'
            f'</article>{pn}</div>')
    desc = f'{a["summary"]} From the {a["source"] or "newspapers"}, {a["date"]}.'
    write(f'news-{a["slug"]}.html', shell(f'news-{a["slug"]}', f'{a["title"]} ({a["year"]}) · The Poddle in the newspapers · {SITE}',
          desc[:300], body, "media.html", article=True))
NEWS_FULL = sum(a["mode"] == "full" for a in ARTS.values())
# The index of the articles is on the Media page (build_media.py); the old address redirects there.

# ---- the group's research, as a section of the Sources page
WHERE_NOW = "".join(f'<li><a href="{p["url"]}">{esc(p["title"])}</a></li>' for p in sorted(PLACES, key=lambda p: p["title"].lower().lstrip("‘’")))
SOURCES_RESEARCH = (
  '<section id="poddle-research" class="research"><h2>The Crumlin and Walkinstown Poddle research</h2>'
  f'<p>Much of the local detail on this site comes from the Poddle River History Project, a volunteer project of the {CWHG} and Crumlin Community Cleanup. '
  'Its volunteers gave more than 500 hours to finding, transcribing and sorting newspaper articles, photographs, stories and reports about the Poddle and the City Watercourse, '
  'and first published them in October 2024 at the Dublin Festival of History, in Walkinstown Library, with a talk by Cathy Scuffil. Part of the project was funded by the Local Authority Waters Programme.</p>'
  f'<p>In November 2026 the group generously agreed to bring their research together with poddle.ie, so that the river’s story can be told in one place. Their place histories are now part of the '
  '<a href="walk.html">river walk</a> and its meanders, their people are on the <a href="people.html">Poddle People</a> page, and the newspaper articles they found are on the <a href="media.html?show=news">Media</a> page, '
  f'{len(ARTS)} of them, each with its own page: the {NEWS_FULL} from before 1950 in full, transcribed and corrected, and the later ones as a summary with a short quotation.</p>'
  f'<p>Thank you to the volunteers: {VOLUNTEERS}, and to the writers and Poddleologists whose work they gathered, among them Finola Watchorn, author of <em>Crumlin and the Way it Was</em>, and Betty Brunkard, author of <em>Basin Street Harbour</em>.</p>'
  '<details class="where-now"><summary>Their places, and where to find them now</summary><ul class="links plain cols">' + WHERE_NOW + '</ul></details>'
  '<p class="note">Corrections and new material are very welcome, through the <a href="about.html#contact">contact form</a>.</p></section>')

# ---- old archive addresses (live briefly in November 2026) now redirect to where the content went
def _redirect(name, to):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(f'<!doctype html>\n<html lang="en-IE"><head><meta charset="utf-8"><title>Moved · {SITE}</title>'
                 f'<meta name="robots" content="noindex"><link rel="canonical" href="{BASE}{to}"><meta http-equiv="refresh" content="0; url={to}"></head>'
                 f'<body><p>This page has moved to <a href="{to}">{to}</a>.</p></body></html>\n')
for _f in os.listdir(OUT):
    if re.fullmatch(r'place-[\w-]+\.html', _f):
        os.remove(os.path.join(OUT, _f))
for p in PLACES:
    if p["slug"] in PLACE_LL or p["slug"] in _titles:  # only the history group's old addresses need redirects
        _redirect(f'place-{p["slug"]}.html', p["url"])
_redirect("archive.html", "media.html#poddle-research")
_redirect("archive-places.html", "media.html#poddle-research")
_redirect("archive-people.html", "people.html")
_redirect("archive-news.html", "media.html?show=news")
_redirect("media-newspapers.html", "media.html?show=news")
_redirect("archive-overview.html", "origins.html#words-and-phrases")

# Map data (read by build_extra.py): meander pins sit in the walk stops layer; places are looked up by ?at=
MEANDERS_JS = [dict(slug=m["slug"], name=m["name"], place=m["place"], teaser=m["teaser"], parent=_stop_n(m["parent"]), n=WALK_N.get(m["slug"]),
                    lat=m["ll"][0], lon=m["ll"][1],
                    pts=[[p["title"], p["ll"][0], p["ll"][1], p["url"]] for p in m["places"] if p["ll"]]) for m in MEANDERS]
