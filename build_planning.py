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

STT_CR = "Dublin City Council City Architects Division, St Teresa’s Gardens Regeneration, Part 8 planning ref 2475/18."
STT_SECTIONS = [
 ("The scheme", [
   "St Teresa’s Gardens, off Donore Avenue, was a Dublin City Council flat complex from the 1940s. In 2018 the council’s housing department brought forward a Part 8 scheme (2475/18) as part of the area’s regeneration: 54 new homes in place of the 50 permitted earlier (2033/14), changes to 12 more, the demolition of two flat blocks with 56 flats, a temporary grass pitch, and later a new park with a full-size pitch. The city council approved it on 11 June 2018. The regeneration lands cover about six hectares.",
   "The file is a useful one for the Poddle, because the Abbey Stream, the branch that leaves the river near Mount Jerome and loops through Donore before rejoining it at Blackpitts, runs right under the site.",
   "The layout keeps the street pattern of the earlier permission: new two- and three-storey houses and apartments along a new street on the north side, facing a new public park with a playground, while the two flat blocks along Donore Avenue come down to make way for the park and a temporary multi-sport pitch.",
   gal(("stteresas-site-layout", "Site layout plan: the new homes along the north side, the park and playground, the temporary pitch, and the two flat blocks on Donore Avenue to be demolished. Drawing CA1122/02, January 2018. " + STT_CR),
       ("stteresas-elevations", "Contextual elevations: the new terraces and apartments seen from Donore Avenue, the park and the surrounding streets. Drawing CA1122/04, January 2018. " + STT_CR),
       ("stteresas-block-plan", "Ground and typical floor plans of the rear flat block, recorded before demolition. Drawing CA1122/24, January 2018. " + STT_CR))]),
 ("The Abbey Stream under the site", [
   "A drainage survey for the scheme by USA Ltd, in January 2014, found the stream running in a concrete culvert 1.4 m wide and 1.4 m high, with straight walls and a curved roof. It crosses the site from a manhole beside the priest’s house in the grounds of St Teresa’s Church to one beside Emerald Terrace on Cork Street. Upstream, an overflow manhole on Donore Avenue is where the flow coming down the avenue divides.",
   "The surveyors went into the culvert. They found it silted, with what looked like a partial collapse about 40 m upstream of the Emerald Terrace manhole, and removed three to four tonnes of silt, stones and timber from the first 20 m. The council was to clean the remaining 200 m or so, and the plan was to survey it on foot, trace its line with a locator and add a new manhole at the collapse. The council’s drainage conditions for the 2018 scheme asked for the status of the Abbey Stream and its connections to be confirmed and the camera surveys reviewed.",
   "The flood risk assessment, by J.J. Campbell & Associates, explains that the watercourse under the site is the Abbey Stream rather than the main Poddle, and quotes Clair Sweeney’s Rivers of Dublin on its course: under the canal and Dufferin Road to the White Swan Laundry, open for about 35 m, then under St Teresa’s Gardens and the east side of the Coombe."]),
 ("Flooding", [
   "The flood risk assessment used the draft Eastern CFRAM flood map of 2013, which showed that in a 1-in-100-year flood on the Poddle, water could come onto the site from Donore Avenue. The ground falls about half a metre from the south boundary towards the avenue, so the design adds a detention pond at the Donore Avenue end of the park, 35 m by 25 m and 0.4 m deep, holding about 350 cubic metres, which can be enlarged if needed. The 2018 scheme was to update the assessment and use sustainable drainage, with run-off limited to 2 litres a second per hectare.",
   "There was no recorded river flooding on the site itself. The Office of Public Works listed 30 flood events within 2.5 km between 1931 and 2011; the nearest in October 2011 was at Parnell Road, Harold’s Cross, about 700 m away. In 1982 heavy rain and blocked drains flooded part of the flats for weeks."]),
 ("How the waters were shared out", [
   "Two planning files describe the water under this ground: the council’s Part 8 scheme of 2018 (2475/18) and the Land Development Agency’s later scheme for 543 homes on the southern and western part of the lands, approved in June 2023 (ABP-315306). The archaeologists’ report on the 2019 dig for the first new homes adds the clearest map of the old channels, drawn in 2013 by Antoine Giacometti and Siobhán Duffy. The map below traces those channels over today’s streets and adds what the planning files say about the culvert.",
   "<figure class=\"fig\"><a class=\"zoom\" href=\"img/stteresas-streams.svg\"><img src=\"img/stteresas-streams.svg\" alt=\"Map, to scale, of the old watercourses under St Teresa’s Gardens over today’s streets and the site boundary: the Abbey Stream crossing the site from the south-east to Emerald Terrace on Cork Street, Hangman’s Stream joining it, the Roaring Meg channel and the Tenter Water, two mill channels and a laundry channel, the later diversions along Donore Avenue, the late 1700s building with its cistern and pump, and the manholes of the 2014 culvert survey.\" loading=\"lazy\" width=\"1200\" height=\"1854\"></a><figcaption>How the waters were shared out, drawn by poddle.ie to scale over today’s streets. The channels are traced from the 2013 watercourse map in Archaeology Plan’s 2019 monitoring report; the notes add the council’s Part 8 file (2475/18) and the Land Development Agency’s application (ABP-315306). Positions are approximate. <a href=\"img/stteresas-streams.svg\">Open full size</a></figcaption></figure>",
   "The Land Development Agency’s engineers describe the culvert from Donore Avenue across the lands towards the Coombe as 1,030 mm, from the council’s records; the 2014 survey for the Part 8 scheme measured 1.4 m by 1.4 m. The stretch in the grounds of St Teresa’s Church stays full of water and acts as storage, fed by the overflow from the Donore Avenue culvert and draining out through a 225 mm pipe, and the council reports no flooding there. The scheme leaves it as it is. Rain from the new homes is held in a tank and then goes to the sewer under Donore Avenue, which reaches the Poddle about 0.65 km to the north-east.",
   "The archaeologists for that scheme add to the picture. They read a silted-up channel in a 2014 test pit as the Abbey Stream, filled in by the 18th century, and a second watercourse as the Tenter Water; the 2019 report reads the 2014 channel as a branch of the Tenter Water. Trenches in 2021 found timber stakes, planks and posts in one old channel, and another that may be an early 20th-century channel taken off the Abbey Stream to the laundry to the west; the Abbey Stream itself had been moved to the edges of that part of the site in the mid-20th century. An archaeologist monitors all excavation there."]),
 ("What the 2019 dig found", [
   "In 2019, before the first 54 homes were built behind Eugene Street, archaeologists from Archaeology Plan, led by Antoine Giacometti, watched the whole site being dug down about 1.5 m, and dug by hand where old remains appeared. Their report is the fullest account of the waters on this ground.",
   "<p><strong>The Abbey Stream.</strong> At the western end of the new homes the old line of the stream turned up as a trench about 4 m wide and 1.9 m deep, running east to west, filled with rubble, brick and concrete from the middle of the 20th century, over the stream’s own silts. The report concludes that the open stream was filled in when the flats were built in the 1940s or 1950s, and its water taken round the edges of the lands, probably in a concrete pipe. That fits two earlier digs: at Emerald Terrace on Cork Street, where a 20th-century concrete culvert cut through older channels lined with timber and stone, and at the former Player Wills factory to the south-east. Sweeney’s <em>Rivers of Dublin</em> also records that the Abbey Stream’s water was turned into the Tenter Water near St Teresa’s Church, leaving the Hangman’s Stream to feed the rest of the old course.</p>",
   "<p><strong>The Tenter Water.</strong> The Hangman’s Stream, a natural stream from the high ground by Sundrive Road, met the Abbey Stream at the south-east corner of the lands. Just below the meeting, a sluice later known locally as the Roaring Meg let water into a channel that ran north-east to Donore Avenue, turned south and then east, and followed the old stream bed through the Tenter Fields to the Double Mills at Warrenmount. This was the Tenter Water. It first appears on Rocque’s map of 1756.</p>",
   "<p><strong>The Oxmore Fields.</strong> In the 1700s this ground was the Oxmore Fields, between the Abbey Stream and Donore Avenue. Two deeds of 1708 name Thomas Barton of Marrowbone Lane, a ‘glewboiler’, who boiled down animal waste from the tanneries to make glue. In 1724 Bernard Brown, a property dealer who may have been a Quaker, leased the northern two-thirds of the fields from the Earl of Meath; Brown Street opposite is probably named after him.</p>",
   "<p><strong>The building on Wilson’s map.</strong> Wilson’s map of 1798 shows a large building on Donore Avenue, straddling a channel of the Tenter Water, and it was long thought to be a mill. The dig found its half-basement: walls about 9 m by 17 m, a floor of red earthenware tiles, a cobbled back room, a stone-lined well and drains, one of them full of cow horns left from the glue-making. No mill workings turned up, although the front of the building, where a wheel would have been, did not survive. It may have been a workshop of some kind; by 1847 it was a house called Brookfield, with landscaped gardens.</p>",
   "<p><strong>The cistern and the hydraulic ram.</strong> Behind the house, a ditch brought water from the Abbey Stream, about 100 m to the south-east, into a stone-lined cistern sunk about 1.5 m below the ground of the time. Timber pipes and a hand pump lifted it to the yard. Among the finds in the cistern were a chamber pot of the 1770s or 1780s with the cipher of King George III and the neck of a large glass demijohn. In the early 1800s the system was rebuilt: the cistern was partly taken down and a pair of wooden barrels was sunk into the channel, joined by a timber pipe. The archaeologists think this may have been a hydraulic ram, a pump invented in 1797 that uses the force of the flowing water itself to push some of it uphill, with no other power. The 1864 Ordnance Survey marks two pumps here, and 19th-century maps show sluice gates and a pump house.</p>",
   "Report: Antoine Giacometti, <em>St Teresa’s Gardens, Donore Avenue, Dublin 8: Archaeological Monitoring</em>, Archaeology Plan, September 2019 (licence 19E0035)."]),
 ("Streams, mills and maps", [
   "The archaeological report, by Archaeology Plan (Siobhán Duffy and Antoine Giacometti, August 2013), traces the old waters across the site. The Abbey Stream curves through the middle, from south-east to north-west, before going under Cork Street at Emerald Square. Channels taken off it fed the Tenter Water: one, by a sluice known as the Roaring Meg, crossed the site to meet a channel on Donore Avenue opposite Brown Street, and another ran along the north-west boundary. The Hangman’s Stream followed the east boundary and joined the Abbey Stream where it entered the site, and the old parish boundary of St Catherine’s follows these lines.",
   "The maps show the change. The Down Survey of 1656 shows the Poddle dividing at the Tongue and the Abbey Stream circling “Ropers Rest”. Wilson’s map of 1798 shows a large building straddling the channel on Donore Avenue, inside the site, which the report took for a mill. The 1876 Ordnance Survey labels the Abbey Stream “Poddle River”. In 1911 it is still open, with a small bridge, a channel to the Mirror Laundry, a fireworks factory and the Brook Lawn house nearby; by 1943 only the short stretch at the White Swan is open.",
   "The site lies just outside the zone of archaeological interest, with Recorded Monument DU018-043004 on its north-eastern edge. The report rates its potential as moderate, higher along the old watercourse lines, and recommends that an archaeologist monitor all groundworks and all work on the underground water systems, with test trenches in the open southern areas. The city archaeologist agreed. A conservation study by Kelly & Cogan Architects suggested the new design take account of the routes of the Abbey Stream and the Tenter Water, and bring them into the scheme “to give a sense of place”."]),
]

DONORE_SECTIONS = [
 ("The scheme", [
   "The Donore Project is the Land Development Agency’s scheme for the rest of the former St Teresa’s Gardens lands, off Donore Avenue: 543 apartments in buildings of up to 15 storeys, with a café, a mobility hub, community and artist workspace and a crèche, around new streets and a park. It lies between the Coombe hospital, the old Player Wills factory and Margaret Kennedy Road. It was lodged with An Bord Pleanála in December 2022, with an environmental impact report, and approved with conditions on 27 June 2023 (ABP-315306-22).",
   "Its reports add to what the council’s 2018 scheme for the same lands told us about the Abbey Stream, the drains under Donore Avenue and the floods."]),
 ("Looking for the Abbey Stream", [
   "The Record of Monuments marks the Abbey Stream (DU018-043004) across these lands. The Abbey Stream was dug in the late 12th or early 13th century to carry Poddle water through the lands of St Thomas’s Abbey, later the Liberty of Donore. In 2014, when engineers dug test pits on the old flats site, the archaeologist found its silted-up channel. A single sherd of 17th-century mottled ware in the layer that sealed it shows the channel here had filled in by the 1700s. A second test pit found what is thought to be the Tenter Water, the straightened continuation of the Hangman’s Water.",
   "In 2019, on the new homes next door, there was no sign of the stream, which is thought to have been moved to the edges of the site in the mid-20th century. That dig did uncover an unusual 18th-century building, marked as a mill on Wilson’s map of 1798. By the 1800s it was a house with its own water supply, worked by a hydraulic ram, and there were signs of tanning and glue-making on the site.",
   "In August 2021 the Irish Archaeological Consultancy dug 14 trenches across this site, two of them aimed at the north-east corner where the stream was expected. The Abbey Stream turned out to lie just outside the site boundary. Instead they found about ten old channels in the north of the site, up to 1.25 m wide, and in one of them wooden stakes, planks and posts still in place. Another channel, filled with clinker and rubble, may be the early 20th-century channel that took water from the Abbey Stream to a laundry to the west. An archaeologist is to monitor all digging on the site."]),
 ("The culvert that stays full", [
   "Council drainage records show a 1,030 mm concrete culvert running north-west from Donore Avenue, across the lands and into the grounds of the Coombe hospital. Where the flats once stood it has been taken out of use, but beyond them it is still part of the system. The stretch under the grounds of St Teresa’s Church is always full of water and now works as a storage tank. It is fed by an overflow from the Donore Avenue culvert, set 700 mm above the bottom of that culvert, and it empties slowly through a 225 mm pipe. The council reports no flooding there. The scheme leaves this culvert as it is.",
   "The rain from the new homes will pass through green roofs, permeable paving and an underground storage tank, and then into the large surface-water sewer in Donore Avenue. That sewer reaches the Poddle about 650 m to the north-east. The Poddle itself runs in a culvert from the Grand Canal to the Liffey, about 600 m east of the site."]),
 ("Flood levels", [
   "The OPW’s Eastern CFRAM flood model has a point on the Poddle near the site (SO14324909). There it predicts water levels of 18.27 m in a 1-in-10-year flood, 18.37 m in a 1-in-100-year flood and 18.49 m in a 1-in-1,000-year flood. The 2016 flood maps showed a small part of the old flats site at risk, with the water coming from Donore Avenue.",
   "Since the flats were taken down the ground has been raised to about 19 m, so in a big flood the water would run along Donore Avenue and Brown Street instead. The new ground floors are set at 19.1 m, above the 1-in-1,000-year level. The city’s 2022 flood assessment notes that the Poddle Flood Alleviation Scheme will adapt parts of the drainage network to reduce flood risk in this area."]),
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
 dict(slug="planning-st-teresas-gardens", pid="plan-2475-18", ref="2475/18", name="St Teresa’s Gardens", when="Approved 2018",
      teaser="A council regeneration scheme on Donore Avenue, above the Abbey Stream: a survey inside its 1.4 m culvert, the flood design, and the old streams and mills on the maps.",
      sections=STT_SECTIONS, links=[("The Abbey Stream meander", "meander-abbey-stream.html"), ("The Donore Project: the Land Development Agency’s later scheme (ABP-315306-22)", "planning-donore-project.html"), ("Archaeology Plan: St Teresa’s Gardens monitoring report, 2019 (PDF)", "https://static1.squarespace.com/static/61b0b814414fb8020e89e9d1/t/61d6cef46e503578589c34ed/1641467667525/Teresas+Gardens+Monitoring.pdf")]),
 dict(slug="planning-donore-project", pid="plan-abp-315306-22", ref="ABP-315306-22", name="The Donore Project, St Teresa’s Gardens", when="Approved 2023",
      teaser="The Land Development Agency’s 543 homes on the old flats site: the search for the Abbey Stream in 2014, 2019 and 2021, a culvert that stays full of water, and the flood levels on Donore Avenue.",
      sections=DONORE_SECTIONS,
      links=[("An Bord Pleanála case ABP-315306-22", "https://www.pleanala.ie/en-ie/case/315306"),
             ("St Teresa’s Gardens, the council’s 2018 scheme", "planning-st-teresas-gardens.html"),
             ("The Abbey Stream meander", "meander-abbey-stream.html")]),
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
   "The River Poddle Flood Alleviation Scheme was a joint application by South Dublin County Council and Dublin City Council, with the Office of Public Works, to An Bord Pleanála, and its reports are the source for much of this site. The BusConnects Kimmage scheme brings a cycle route and a boardwalk to the Stone Boat, and the Land Development Agency’s Donore Project builds homes on the old St Teresa’s Gardens lands, over the line of the Abbey Stream. The others are Dublin City Council applications whose files describe the culverted river and the old watercourses under their sites."]),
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
