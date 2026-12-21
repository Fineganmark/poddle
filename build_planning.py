# Planning files (Dec 2026): planning-record.html is the map and the menu; each application we have read has its own page.
# Run from build.py right after HISTORY: the written-up sections of the planning-record chapter are shared out here by
# heading, and that chapter's own sections become the hub. Old links to planning-record.html#<section> are sent to the
# page that now holds the section (plan_relink, used by write(), and a small script on the hub for links from outside).

_PR = next(h for h in HISTORY if h["slug"] == "planning-record")
_SEC = dict(_PR["sections"])

NTA_CR = "National Transport Authority, BusConnects Kimmage to City Centre Core Bus Corridor Scheme, An Bord Pleanála case ABP-317660-23"
KIMMAGE_SECTIONS = [
 ("An approved scheme", [
   "The BusConnects Kimmage to City Centre scheme, by the National Transport Authority, brings bus lanes and cycle tracks from Kimmage into the city along Kimmage Road Lower, Harold’s Cross and Clanbrassil Street. It was lodged with An Bord Pleanála in July 2023 and approved with conditions in May 2025 (ABP-317660-23), and the compulsory purchase order was confirmed in June 2025. The next stage is detailed design and then construction.",
   "Two parts of it are on the Poddle itself: a cycle route that follows the river on quiet streets, and a new boardwalk beside the Stone Boat, where the medieval City Watercourse leaves the river."]),
 ("A cycle route along the river", [
   "West of Kimmage Road Lower the scheme signs a quiet-street cycle route that keeps close to the Poddle. It runs from Ravensdale Park along Poddle Park, which is closed to through traffic but open to bikes, then by Bangor Road and Blarney Park to Sundrive Road, where 200 m of new cycle track is built. From there it goes through the Sundrive Road car park, over the new boardwalk beside the Stone Boat, and on by Mount Argus Way and Mount Argus View, rejoining Kimmage Road Lower about 200 m north of Sundrive Cross.",
   "Most of the route is signs, road markings and traffic filters, so the river and its parks are left as they are. Earlier designs ran the route through Poddle Park and Mount Argus Park; the approved route uses the streets instead. The Greater Dublin Area Cycle Network Plan shows it as a feeder link.",
   gal(("busconnects-route-overview", "The scheme around Sundrive Cross, with the cycle route to the west past Poddle Park and the river at Mount Argus. Figure 17.1, " + NTA_CR + "."))]),
 ("The boardwalk at the Stone Boat", [
   "The boardwalk is a steel deck, 4 m wide and about 42 m long, for people walking and cycling. It runs from the back of the Sundrive Road car park to Mount Argus Way, along the river rather than across it, over the west bank. The deck stands about 3 m above the riverbed and about 0.6 to 1 m above the top of the Stone Boat, and it is perforated, so you can look down through it to the Stone Boat below.",
   "It rests on 13 supports, each on a single concrete pile 0.5 m across and about 10 m deep, drilled into the bank. The piling rig works from the car park of the Mount Argus Square apartments, so no machines go into the river, and the piling takes about two to six weeks. Part of the back wall of the car park is taken down to make the link, and the car park serves as a construction compound while the work goes on. The design keeps the piles clear of the existing box culvert under the car park. The boardwalk’s estimated cost is about €415,000.",
   gal(("busconnects-stone-boat-today", "Looking north from the Sundrive Road car park towards Mount Argus: the river by the Stone Boat today. Figure 17.2, " + NTA_CR + "."),
       ("busconnects-stone-boat-boardwalk", "The same view with the boardwalk, as proposed. Photomontage, Figure 17.2, " + NTA_CR + "."),
       ("busconnects-boardwalk-plan", "Plan of the boardwalk beside the river, with the Stone Boat and the existing culvert marked below the deck. Structure Kimmage 02, sheet 1, " + NTA_CR + "."),
       ("busconnects-boardwalk-sections", "Long section and cross-sections of the boardwalk; section C-C shows the deck passing over the Stone Boat with its pile set back in the bank. Structure Kimmage 02, sheet 2, " + NTA_CR + "."))]),
 ("Looking after the Stone Boat", [
   "The Stone Boat, the Tongue of the old records, is Recorded Monument DU018-043003, a weir on the City Watercourse (DU018-043004). The scheme does no work at the weir itself. An archaeologist is to monitor all the piling and all digging, a condition of the Board’s approval, and the same care applies where the wider works along Kimmage Road Lower and Mount Argus Road cross the zone of the City Watercourse and a recorded mill race.",
   "Information panels go at both ends of the boardwalk, telling the story of the City Watercourse, the Poddle and the Dodder, with the wording to be agreed between the National Transport Authority and Dublin City Council. The environmental report expects them to have a lasting positive effect, bringing the monument to many more people as they pass.",
   "Dublin City Council’s City Archaeologist looked closely at the setting of the monument and suggested other layouts, such as glass panels directly above it. The inspector for An Bord Pleanála supported the National Transport Authority’s layout as the less intrusive option, and the finishes, lighting and detail of the deck are settled at detailed design, where the City Archaeologist and the City Architects asked to be involved. Several public submissions on the scheme dated the Stone Boat to 1245."]),
 ("The river and flooding", [
   "The scheme crosses the Poddle four times, each time at an existing road crossing, so no new culverts are needed. The flood risk assessment, by Roughan & O’Donovan, notes that parts of the route lie in the Poddle’s flood zone and finds that the scheme’s effect on flooding is negligible. During building, silt fences and treatment tanks keep runoff from the piling out of the river."]),
 ("Wildlife and trees", [
   "The scheme’s aquatic survey, in July 2022, looked at the Poddle at Mount Argus Park, where the river runs in a concrete-bedded channel. It graded the water Q3 and found three-spined sticklebacks. The survey found no signs of otters along the scheme and notes that otters use the river mainly in Tymon Park. Three-cornered garlic, an invasive plant, was recorded on the river at Bangor Road and Blarney Park, and the weeping willows on the Poddle at Mount Argus are kept.",
   "The Board’s conditions provide for a project ecologist, bat checks before any tree is felled, no clearing of vegetation between 1 March and 31 August, and a plan for invasive species."]),
]

# One page per application, in order from source to sea. pid: the entry's id in PLANNING (build_extra.py).
PLAN_PAGES = [
 dict(slug="planning-flood-scheme", pid="plan-abp-306725-20", ref="ABP-306725-20", name="The River Poddle Flood Alleviation Scheme", when="Lodged 2020, approved 2023",
      teaser="The flood scheme’s planning report and environmental impact report: the river in numbers, its floods, the works place by place, and a history of the river from the maps and the digs.",
      secs=["Where this comes from", "The river in numbers", "Flood history in the report", "The scheme, place by place", "Options and the edge of the scheme",
            "Culverts, and where the river comes up", "The river’s history, from the heritage chapter", "What the digs found",
            "The official record of the watercourses", "The mills in the report"], links=_PR.get("links", [])),
 dict(slug="planning-kimmage-busconnects", pid="plan-abp-317660-23", ref="ABP-317660-23", name="BusConnects Kimmage: the Stone Boat boardwalk", when="Approved May 2025",
      teaser="The approved BusConnects Kimmage to City Centre scheme brings a quiet-street cycle route along the Poddle and a boardwalk beside the Stone Boat, with panels telling the story of the City Watercourse.",
      sections=KIMMAGE_SECTIONS,
      links=[("Kimmage to City Centre scheme: planning documents (National Transport Authority)", "https://kimmagescheme.ie/"),
             ("An Bord Pleanála case ABP-317660-23", "https://www.pleanala.ie/en-ie/case/317660"),
             ("The Stone Boat", "stone-boat.html")]),
 dict(slug="planning-dolphins-barn-street", pid="plan-3853-17", ref="3853/17", name="43–50 Dolphin’s Barn Street", when="Granted 2018",
      teaser="A shop and apartments beside the City Watercourse, where the archaeologists’ report gathers what is known of the Pipes and the branch at Spring Bridge.",
      secs=["Dolphin’s Barn Street: the Pipes behind the shop"], links=[("Dolphin’s Barn and the City Watercourse", "meander-dolphins-barn.html")]),
 dict(slug="planning-donore-avenue", pid="plan-4156-06", ref="4156/06", name="Donore Avenue", when="Lodged 2006",
      teaser="A mixed-use scheme on an old printing works, designed around the culverted Poddle with a 6 m strip kept clear.",
      secs=["Donore Avenue: keeping clear of the culvert"], links=[]),
 dict(slug="planning-tenters-blackpitts", pid="plan-2768-09", ref="2768/09", name="Tenters, Blackpitts", when="Lodged 2009",
      teaser="Engineering drawings of the culverts about two metres below the street at Blackpitts, and the box that would reroute them.",
      secs=["Blackpitts: the culvert on the drawings"], links=[("Blackpitts on the river walk", "blackpitts.html")]),
 dict(slug="planning-new-row-south", pid="plan-4423-19", ref="4423/19", name="27–29 New Row South", when="Lodged 2019",
      teaser="A hotel and shared-living scheme above the culvert and a culverted mill race, with Dutch Billy houses found below the slab.",
      secs=["New Row South: the culvert and the mill race"], links=[]),
 dict(slug="planning-ship-street", pid="plan-4223-18", ref="4223/18", name="Ship Street Great", when="Lodged 2018",
      teaser="The Poddle’s line through the city past the Castle, a council drainage record map, and a list of floods back to 1905.",
      secs=["Ship Street and the Castle: the line through the city", "Floods back to 1905"], links=[("Ship Street Little on the river walk", "ship-street-little.html")]),
]
for _pg in PLAN_PAGES:
    if "secs" in _pg:
        _pg["sections"] = [(h, _SEC[h]) for h in _pg["secs"]]
# The flood scheme page opens on its own application, not the list of five that the old single page had.
_fs = PLAN_PAGES[0]["sections"]
_fs[0] = (_fs[0][0], [_fs[0][1][0].split(" It also draws on five")[0]])
_used = {h for _pg in PLAN_PAGES for h, _ in _pg["sections"]}
assert _used >= set(_SEC) - {"Where the files are"}, set(_SEC) - _used

PLAN_ANCHORS = {re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-"): _pg["slug"] for _pg in PLAN_PAGES for h, _ in _pg["sections"]}
PLAN_PAGE_BY_ID = {_pg["pid"]: _pg["slug"] for _pg in PLAN_PAGES}
_RELINK = re.compile(r'planning-record\.html#([\w-]+)')
def plan_relink(page):
    return _RELINK.sub(lambda m: f'{PLAN_ANCHORS[m.group(1)]}.html#{m.group(1)}' if m.group(1) in PLAN_ANCHORS else m.group(0), page)

def plan_menu(current=None):
    li = "".join(f'<li><a href="{p["slug"]}.html"{" aria-current=\"page\"" if p["slug"] == current else ""}><span class="ref">{esc(p["ref"])}</span> {esc(p["name"])}</a></li>' for p in PLAN_PAGES)
    return (f'<nav class="plan-menu" aria-label="Planning files"><p class="pm-h"><a href="planning-record.html">All planning files and the map</a></p><ul>{li}</ul></nav>')

# The hub: the map, the list of applications, and where it all comes from.
_redirect = ('<script>(function(){var m={' + ",".join(f'"{a}":"{s}"' for a, s in PLAN_ANCHORS.items()) +
             '};var h=location.hash.slice(1);if(m[h])location.replace(m[h]+".html#"+h);})();</script>')
_cards = ('<ol class="tl plan-list">' + "".join(
    f'<li><a href="{p["slug"]}.html"><span class="when">{esc(p["ref"])} · {esc(p["when"])}</span><strong>{esc(p["name"])}</strong><span>{esc(p["teaser"])}</span></a></li>'
    for p in PLAN_PAGES) + '</ol>')
_PR["sections"] = [
 ("Where the files are", [
   "Planning applications are public records, and the drawings, surveys and reports behind them say a great deal about a river that is mostly out of sight. The map shows the sites of the applications along the Poddle, using the same lines as the main map. Applications with a page of their own are in orange: select one to open it, or choose from the list below. Those in grey are on our list to read.",
   _redirect]),
 ("The applications", [_cards,
   "The River Poddle Flood Alleviation Scheme was a joint application by South Dublin County Council and Dublin City Council, with the Office of Public Works, to An Bord Pleanála, and its reports are the source for much of this site. The BusConnects Kimmage scheme brings a cycle route and a boardwalk to the Stone Boat. The others are Dublin City Council applications whose files describe the culverted river and the old watercourses under their sites."]),
]
_PR["links"] = []

def write_plan_pages():
    for i, p in enumerate(PLAN_PAGES):
        prev = (PLAN_PAGES[i - 1]["slug"], PLAN_PAGES[i - 1]["name"]) if i else None
        nxt = (PLAN_PAGES[i + 1]["slug"], PLAN_PAGES[i + 1]["name"]) if i + 1 < len(PLAN_PAGES) else None
        links = list(p["links"]) + [("See this site on the map", f'map.html?mill={p["pid"]}')]
        item = dict(name=p["name"], teaser=p["teaser"], sections=p["sections"], images=[], links=links)
        body = article(item, f'Planning file <span>·</span> {esc(p["ref"])} <span>·</span> {esc(p["when"])}', prev, nxt, ("planning-record.html", "What the planning files say"))
        body = body.replace("<span>Upstream</span>", "<span>Previous file</span>").replace("<span>Downstream</span>", "<span>Next file</span>")
        body = body.replace("</header>", "</header>" + plan_menu(p["slug"]), 1)
        write(f'{p["slug"]}.html', shell(p["slug"], f'{p["name"]} · Planning files · {SITE}',
              f'{p["teaser"]} Planning file {p["ref"]} on the River Poddle, Dublin.', body, "history.html", article=True))
