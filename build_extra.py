# Map and live-data pages. Executed at the end of build.py, sharing its namespace.
import json, os

COORDS = {
 "fettercairn-house": (53.29208, -6.38936), "bancroft": (53.29255, -6.35076), "tymon": (53.29092, -6.33429),
 "balrothery-weir": (53.28870, -6.33191), "m50-crossing": (53.30160, -6.34200), "dodder-overflow": (53.30671, -6.31738),
 "kimmage-manor": (53.30853, -6.30862), "ravensdale": (53.31335, -6.29849), "stone-boat": (53.32015, -6.28987),
 "mount-argus": (53.32248, -6.28704), "mount-jerome": (53.32574, -6.28430), "blackpitts": (53.33570, -6.27510), "cross-poddle": (53.33900, -6.27290), "st-patricks": (53.33956, -6.27148),
 "ship-street-little": (53.34230, -6.26900), "dubh-linn": (53.34250, -6.26680), "palace-street": (53.34399, -6.26614),
 "liffey": (53.34573, -6.26541)}
MILLS = [
 ("Mount Down Mill", 53.3044, -6.3188, "Flour mill where the City Watercourse met the stream from Tallaght; shown as disused on the 1906 to 1909 Ordnance Survey map. Position after the Crumlin and Walkinstown History Group’s map, so approximate.", "mount-down"),
 ("Ravensdale Mills and Farrington’s Mill", 53.3131, -6.2994, "Corn and flour mill with pond, sluice and weir (Ravensdale, 1830s to 1940), and Farrington’s flour mill by Kimmage Cross Roads, which used a water turbine until the 1920s. Farrington’s site is approximate.", "ravensdale"),
 ("Larkfield Mills and the St Martin’s Drive mill", 53.3171, -6.2953, "Larkfield mill and pond, now Sundrive Shopping Centre, and a mill, pond and windmill on the first Ordnance Survey map near St Martin’s Drive. Approximate site.", "larkfield"),
 ("Loader’s Park Mills", 53.3207, -6.2872, "Corn mill on Kimmage Road Lower, now the Waterwheel apartments. Approximate site.", "loaders-park"),
 ("Mount Argus mills", 53.3226, -6.2841, "Paper mill, and a flour mill on Mount Argus Road that became a laundry.", "mount-argus"),
 ("Harold’s Cross Park watermill", 53.3246, -6.2789, "One of several 19th-century mills in the village.", "harolds-cross-park"),
 ("Greenmount Mills and the Hospice mill pond", 53.3283, -6.2800, "Greenmount: a corn mill, then a cotton mill by 1807, enlarged by the Pim family. Beside it, the mill pond by Our Lady’s Hospice shown on the 1910 Ordnance Survey map.", "greenmount"),
 ("Double mill, Mill Street", 53.33688, -6.27660, "Oil and flour mill linked to St Thomas’s Abbey. Its millstone, found when the Blackpitts student accommodation was built, is on show there.", "mill-street"),
 ("Medieval mill, Cross Poddle", 53.3386, -6.2725, "Beside St Nicholas’ Bridge, New Street.", "cross-poddle"),
]
WORKS = [
 ("Tymon Lake flood storage", 53.30347, -6.33598, "220m embankment and flow-control structure. In use since 20 February 2025."),
 ("Integrated constructed wetland", 53.3010, -6.3330, "Tymon Park, east of the M50."),
 ("Whitehall Park storage", 53.3072, -6.3180, "Channel realignment, embankments and walls beside the Lakelands Overflow."),
 ("Ravensdale Park storage", 53.3144, -6.2996, "Reshaped to store flood water, with flood walls and a new footbridge."),
 ("Poddle Park and St Martin’s Drive", 53.3165, -6.2955, "Walls, a sloped path, a pedestrian bridge and a right-bank wall."),
 ("Mount Argus Close wall", 53.3202, -6.2899, "A 25m flood wall on the right bank."),
]
DIGS = [
 ("Tenters Blackpitts, Mill Street", 53.3367, -6.2756, "Digs in 2005, 2007 and 2016 found a possible river channel, a red-brick culvert, tannery remains and two de-hairing barrels. The 2009 planning drawings show the culvert about two metres below the street.", "planning-tenters-blackpitts", "Archaeological dig"),
 ("Reuben Street watercourse", 53.3344, -6.2906, "A watercourse recorded by the National Monuments Service, and the medieval City Watercourse found in two investigations nearby. Position from the record’s grid reference.", "planning-dolphins-barn-street", "Recorded watercourse"),
 ("Site of Donore Castle", 53.3372, -6.2812, "A medieval castle in a borough mentioned in 1228, shown on the 1837 map. No trace is visible; the site is now a business park. The 2006 plans for the neighbouring Donore Avenue site show the Poddle culvert running diagonally across it, with a 6 m keep-clear strip.", "planning-donore-avenue", "Recorded monument"),
 ("Site of Tymon Castle", 53.2883, -6.3606, "A 15th-century tower house in Tymon Park, drawn by Beranger in 1763 and demolished in 1960.", "planning-flood-scheme", "Recorded monument"),
]
# Where the river and the City Watercourse get past the Grand Canal. Pins sit on the canal: its line taken between the NIAH grid
# references for Parnell Bridge (314374, 232507) and Camac/Dolphin's Barn Bridge (313754, 232659), Irish Grid converted to WGS84.
CROSSINGS = [
 ("The siphon under the Grand Canal", 53.33016, -6.27984, "The Poddle dips under the canal in a siphon: a pipe that drops below the canal bed and rises again on the city side, a little lower than it went in. The canal was dug across the river in the 1790s; the structure there now is late 20th century, with an overflow into the Grand Canal drainage tunnel for floods. In 2003, monitoring at 25 Parnell Road found a manhole onto a fast-flowing watercourse at least 5 m down, deep enough to pass beneath the canal. The 1876 and 1909 Ordnance Survey maps show the river reaching the canal here, from the Greenmount mill ponds, about 200 m west of Robert Emmet (Harold’s Cross) Bridge. Position approximate.", "mount-jerome.html#under-the-grand-canal", "siphon.svg"),
 ("City Watercourse at Dolphin’s Barn", 53.33212, -6.29280, "The City Watercourse reached the canal just east of Dolphin’s Barn Bridge. In 1937 it ran underground for 400 yards from above Rutland Cottages and emptied into the canal here; today the Grand Canal drainage tunnel intercepts it. Position approximate.", "mount-jerome.html#the-siphon-today", None),
]
# Mark's own photographs, pinned where they were taken (Mark's phone locations, 5 Dec 2026).
PHOTOS = [
 ("The Blackpitts millstone", 53.33696, -6.27677, "The old millstone recovered when the student accommodation was built, from the flour and oil mill that stood here from the 16th to the 19th century.", "photo-blackpitts-millstone", "blackpitts-millstone", "blackpitts.html#the-millstone-and-the-mill-stream-today"),
 ("The open Poddle at Blackpitts", 53.33632, -6.27746, "A short open stretch of the Poddle, between gabion walls at the western edge of the student accommodation.", "photo-blackpitts-open-channel", "blackpitts-open-channel", "blackpitts.html#the-millstone-and-the-mill-stream-today"),
]
GAUGES = [
 ("09010", "Waldron’s Bridge, River Dodder", 53.30582, -6.26696),
 ("09369", "Anglesea Road, River Dodder", 53.32788, -6.23091),
]

river = json.load(open(os.path.join(OUT, "data", "river.json")))
stops_js = [dict(n=WALK_N[st["slug"]], slug=st["slug"], name=st["name"], place=st["place"], teaser=st["teaser"],
                 img=share_img(st),
                 src=(small(f'img/{share_img(st)}.jpg') if share_img(st) else None),
                 lat=COORDS[st["slug"]][0], lon=COORDS[st["slug"]][1])
            for i, st in enumerate(STOPS)]
# Channels drawn on top of the river line. The Abbey Stream from Greenmount to the Roaring Meg, and the old Tenter Water on to
# Warrenmount, are now part of the main river line in data/river.json (Dec 2026: that is the way the water goes today). ABBEY is
# what is left: the silted stretch from the Roaring Meg to Emerald Terrace, from the 2013 watercourse map in Archaeology Plan's
# 2019 St Teresa's Gardens report (data/stteresas-waters-2013.json, also the Hangman's Stream). k="historic" lines carry no water today; the City Watercourse follows OSM way 1495732873 to Dolphin's Barn; the rest are schematic routes, labelled approximate on the map.
ABBEY = [[[53.335075, -6.285929], [53.335182, -6.286604], [53.335183, -6.287392], [53.335259, -6.287955], [53.335495, -6.288685], [53.335675, -6.289303], [53.335729, -6.289528]]]
CHANNELS = [
 dict(k="abbey", n="The Abbey Stream, St Teresa’s Gardens to Cork Street", approx=True, slug="city-watercourse", c=ABBEY,
      note="A medieval diversion of the Poddle, made to carry water through the lands of St Thomas’s Abbey, and later called the Earl of Meath’s Watercourse. From Greenmount at Harold’s Cross, under the Grand Canal at Parnell Road and past Griffith College to St Teresa’s Gardens, its course is the way the river itself runs today, so the map draws that part as the Poddle. This is the stretch that curved on across the St Teresa’s Gardens lands to Emerald Terrace on Cork Street, which the 1909 Ordnance Survey labels ‘Poddle River’. The 2019 dig found the old open course filled in when the flats were built in the 1940s or 1950s, with the water moved into a pipe round the edges of the lands. That culvert is now a backwater: a 2014 survey found it silted, with a probable collapse about 40 m before the manhole at Emerald Terrace, and the Donore Project planning report (An Bord Pleanála ABP-315306-22) says the stretch under St Teresa’s Church grounds is always full of water and works as storage, fed only by an overflow from the Donore Avenue culvert. The main flow goes on down Donore Avenue. Traced from the 2013 watercourse map in Archaeology Plan’s 2019 report. Approximate."),
 dict(k="citywc", n="The City Watercourse", approx=True, slug="city-watercourse",
      c=[[[53.32031, -6.29067], [53.32035, -6.29063], [53.32039, -6.29053], [53.32044, -6.29041], [53.32051, -6.29022], [53.32077, -6.29037], [53.32156, -6.29059], [53.32172, -6.29059], [53.32180, -6.29052], [53.32187, -6.29044], [53.32196, -6.29034], [53.32239, -6.29014], [53.32248, -6.28998], [53.32273, -6.28942], [53.32281, -6.28942], [53.32431, -6.28960], [53.32520, -6.28975], [53.32587, -6.28998], [53.32638, -6.28991], [53.32663, -6.29003], [53.32694, -6.29022], [53.32734, -6.29044], [53.3277, -6.29067], [53.32815, -6.29089], [53.32851, -6.29116], [53.32883, -6.29142], [53.32901, -6.29161], [53.32914, -6.29176], [53.32959, -6.29195], [53.32986, -6.29213], [53.33002, -6.29267], [53.33103, -6.29285], [53.33165, -6.29282]], [[53.33242, -6.29247], [53.33282, -6.29188], [53.33327, -6.29127], [53.33362, -6.29082], [53.33394, -6.29061], [53.33435, -6.29059], [53.33507, -6.29100], [53.33560, -6.29126], [53.33614, -6.29156], [53.33654, -6.29178], [53.33699, -6.29134], [53.33775, -6.29059], [53.33853, -6.28979], [53.33880, -6.28938], [53.34071, -6.28936], [53.34209, -6.28600], [53.34210, -6.28451], [53.34301, -6.28068], [53.34278, -6.27903], [53.34274, -6.27763], [53.34303, -6.27604], [53.34320, -6.27444], [53.34269, -6.27173]]],
      note="The artificial channel that took a third of the flow from the Stone Boat past Eamonn Ceannt Park and along Rutland Avenue to Dolphin’s Barn, then on to Basin Lane, James’s Street and Thomas Street. From the Stone Boat along Rutland Avenue the line follows the OpenStreetMap route, which its mappers drew from the 1912 Ordnance Survey six-inch map, the 1870 one-inch map and Taylor’s 1816 map, except between Clogher Road and Rutland House, where it is redrawn to the channel shown on the 1876 and 1909 Ordnance Survey sheets. It crosses the Grand Canal just east of Dolphin’s Barn Bridge and runs up the east side of Dolphin’s Barn Street, then north behind the houses on Reuben Street along the Back of the Pipes to the back of Herberton Walk, where it turns north-east, after the 1909 Ordnance Survey sheets at Dublin City Library and Archive; beyond that, past the James’s Street basin and along Thomas Street and High Street to Christ Church, it follows the hand-drawn map of the Crumlin and Walkinstown History Group, which gives no source for its lines. The line stops there because the open channel did: from about 1308 the water fed public cisterns at Cornmarket and High Street and a conduit by Christ Church, and lead pipes, later timber ones, carried it on to Dublin Castle and to houses that paid for a supply. After the 1660s works it also ran underground to a cistern at New Row, with a pipe over the old bridge to the north side. Those pipes were never mapped as one route, so none is drawn. All of it is approximate."),
 dict(k="citywc", n="The City Watercourse, from the Dodder", approx=True, slug="balrothery-weir",
      c=[[53.28877, -6.33132], [53.28873, -6.33060], [53.28884, -6.32931], [53.28896, -6.32895], [53.28929, -6.32763], [53.28951, -6.32674], [53.28993, -6.32593], [53.29066, -6.32479], [53.29124, -6.32389], [53.29202, -6.32287], [53.29287, -6.32187], [53.29343, -6.32155], [53.29411, -6.32072], [53.29423, -6.32035], [53.29428, -6.31990], [53.29418, -6.31858], [53.29437, -6.31768], [53.29520, -6.31674], [53.29570, -6.31638], [53.29602, -6.31631], [53.29731, -6.31980], [53.29751, -6.32002], [53.29838, -6.31945], [53.29864, -6.31922], [53.29911, -6.31883], [53.30125, -6.31857], [53.30233, -6.31876], [53.30308, -6.31958], [53.30348, -6.31960], [53.30433, -6.31899], [53.30461, -6.31877], [53.30479, -6.31898]],
      note="The first stretch of the City Watercourse, from the sluices at Balrothery (Firhouse) Weir past Templeogue House to the stream from Tallaght near Mount Down. Drawn after the hand-drawn map of the Crumlin and Walkinstown History Group, which joins the two at Mount Down; older accounts put the meeting a little further north, near Whitehall. Route approximate."),
 dict(k="tenter", n="Drain off the City Watercourse at Rutland Avenue", approx=True, slug="city-watercourse",
      c=[[53.32638, -6.28991], [53.32667, -6.28954], [53.32689, -6.28909], [53.32712, -6.28856], [53.32734, -6.28811], [53.32761, -6.28785], [53.32788, -6.2877], [53.32806, -6.28766], [53.32874, -6.28777], [53.32941, -6.28788], [53.32999, -6.288], [53.33062, -6.28811], [53.3308, -6.28815], [53.33098, -6.28803]],
      note="A narrow channel that left the City Watercourse at a footbridge on Rutland Avenue, about where Clogher Road meets it today, and ran north-east and then north along the old city boundary, past Parnell House, to the bank of the Grand Canal. Traced from the 1909 Ordnance Survey sheet; the 1876 town plan shows the same channel north of Rutland Mills. Neither map shows it crossing the canal, so it seems to have been a field drain that ended there. No written source names it."),
 dict(k="tenter", n="The Hangman’s Stream", approx=True, slug="city-watercourse",
      c=[[53.332685, -6.285956], [53.332923, -6.285887], [53.333287, -6.28566], [53.333754, -6.285431], [53.334084, -6.285204], [53.334297, -6.285033]],
      note="A natural stream that rose near Hangman’s Lane (now Sundrive Road) and flowed north-east until the Abbey Stream cut across it at the south-east corner of the St Teresa’s Gardens lands; its lower course became the Tenter Water (Sweeney, 1991). Only the stretch shown on the 2013 watercourse map in Archaeology Plan’s 2019 report is drawn. Route approximate."),
 dict(k="commons", n="The Commons Water", approx=True, slug="st-patricks",
      c=[[53.33662, -6.29141], [53.33742, -6.28986], [53.33787, -6.28751], [53.33856, -6.28484], [53.33860, -6.28375], [53.33877, -6.28160], [53.33881, -6.28073], [53.33897, -6.27970], [53.33937, -6.27993], [53.33970, -6.27936], [53.33994, -6.27797], [53.33973, -6.27580], [53.33900, -6.27267]],
      note="The Poddle’s one real tributary, also called the Common Water. It rose in Crumlin and joined the Poddle near the corner of the Coombe and Patrick Street. Only the city stretch is drawn, from the Back of the Pipes along the Cork Street area to Cross Poddle, after the hand-drawn map of the Crumlin and Walkinstown History Group, which gives no source. Clair Sweeney’s The Rivers of Dublin describes the same ending: under the Abbey Stream at Byrne’s Hill on Ardee Street, along the south side of the Coombe, joining the Poddle at New Street and Kevin Street. Route approximate."),
 dict(k="historic", n="The Abbey Stream, lower course (historic)", approx=True, slug="city-watercourse",
      c=[[[53.335729, -6.289528], [53.33664, -6.29145], [53.33803, -6.28972], [53.33941, -6.28696], [53.34051, -6.28460], [53.34082, -6.28470], [53.34120, -6.28130], [53.34005, -6.28058], [53.33676, -6.27819], [53.33687, -6.27723]]],
      note="Where the Abbey Stream went on from Cork Street: round by Marrowbone Lane and Pimlico towards St Thomas’s Abbey, then down by Ardee Street to rejoin the Poddle near New Row. This is a historic course. The culvert leading to it, under St Teresa’s Church grounds, is silted up and now only stores overflow water from Donore Avenue, and no planning drawing or drainage record we have seen shows water running this way today; the drawings for the Mill Street sites show no channel coming in from Ardee Street. A flood on a ‘Poddle tributary’ at Marrowbone Lane in January 1941 suggests something still ran here into the 20th century. Joined up by eye from the fragments on the hand-drawn map of the Crumlin and Walkinstown History Group, which gives no source. Route approximate."),
 dict(k="historic", n="The ancient course of the Poddle (historic)", approx=True, slug="city-watercourse",
      c=[[[53.32779, -6.28003], [53.32849, -6.27815], [53.32924, -6.27735], [53.33099, -6.27672], [53.33264, -6.27646], [53.33398, -6.27617], [53.33432, -6.27613], [53.33472, -6.27589], [53.33522, -6.27529], [53.33545, -6.27516], [53.33565, -6.27519], [53.33597, -6.27513], [53.33611, -6.27506], [53.33663, -6.27509], [53.33707, -6.27495]], [[53.3342, -6.27615], [53.334197, -6.27627], [53.334509, -6.276372], [53.334643, -6.276526], [53.335041, -6.277442], [53.335086, -6.2775], [53.335064, -6.277611], [53.335068, -6.277625], [53.335691, -6.277984], [53.336143, -6.27805]]],
      note="Where the Poddle is thought to have run before the monks of St Thomas’s Abbey turned it west in the 13th century: almost due north from Greenmount to Blackpitts, as the boundary between the abbey’s lands and the Archbishop’s Liberty of St Sepulchre (Ronan, 1927; Jackson, 1959). Ronan says that by 1927 it could be traced south only as far as the Hospice. On the 1847 and 1876 Ordnance Survey maps this line is only a boundary, with no water drawn on it. The 1909 map labels the western branch, from the Greenmount mill ponds to the canal at Parnell Place, ‘Poddle River’; the culvert found at 25 Parnell Road in 2003, the flood scheme’s catchment map and the drainage drawings for the sites from Donore Avenue to Blackpitts all put today’s river on that western line. So the river now goes west, by the Abbey Stream, and this line is historic. The short branch round the west side of Warrenmount school, from an OpenStreetMap line, is shown here too, as no drainage record we have seen shows water coming that way. Route approximate."),
 dict(k="overflow", n="The Dodder Overflow", approx=True, slug="dodder-overflow",
      c=[[53.30671, -6.31738], [53.30664, -6.31572], [53.30672, -6.31447], [53.3068, -6.3138], [53.3069, -6.3127], [53.3065, -6.3117], [53.3055, -6.3112], [53.3056, -6.3108], [53.3060, -6.3068], [53.30495, -6.29968], [53.30530, -6.29880], [53.30585, -6.29760]],
      note="Traced from the flood scheme’s map of the Lakeland Overflow: it leaves the Poddle where the river bends north-east beside Whitehall Park, runs past Wainsfort Manor and along College Drive, crosses Wainsfort Road, turns north-east at Fortfield Road and ends at the lake in the grounds of Terenure College (the Lakelands), which drains to the Dodder at Bushy Park. The 1911 Ordnance Survey map shows the same lake at Lakelands Park, and appears to show a small stream taken off the Poddle near Whitehall and flowing east past Wainsfort, an older version of the same idea. Route traced by eye, so approximate."),
]
# Planning applications we have read, for the map's "Planning applications" layer and the planning-record page map.
# outline: site boundary as [[lat, lon], ...] (None = pin only); approx: True if the outline is drawn by us, not the council's red line.
DCC_PORTAL = "https://planning.agileapplications.ie/dublincity"
SDCC_PORTAL = "https://sdcc.ie/en/services/planning-building-control/online-planning/"
ACP_CASE = "https://www.pleanala.ie/en-ie/case/"
PLANNING = [
 dict(id="plan-abp-306725-20", ref="ABP-306725-20", council="ABP", name="River Poddle Flood Alleviation Scheme", addr="Tymon Park to Mount Argus, Harold’s Cross", lat=53.30410, lon=-6.33720, date="Lodged 21 February 2020; granted",
      what="The flood scheme by South Dublin County Council and Dublin City Council, with the OPW: storage at Tymon Lake, walls and channel works down to Mount Argus.",
      why="The whole river: its planning report is the source for much of this site, from flood history to culverts, mills and archaeology. The pin is at the Tymon Lake storage; the works are on the map as Flood scheme works.",
      short="", anchor="where-this-comes-from", outline=None, approx=True, acp="306725"),
 dict(id="plan-abp-317660-23", ref="ABP-317660-23", council="ABP", name="BusConnects Kimmage to City Centre: Stone Boat boardwalk", addr="Sundrive Road car park to Mount Argus Way, Kimmage", lat=53.32015, lon=-6.28987, date="Lodged July 2023; approved May 2025",
      what="The National Transport Authority’s bus and cycle scheme from Kimmage to the city, with a quiet-street cycle route along the Poddle.",
      why="Boardwalk: a 4 m wide steel boardwalk about 42 m long along the west bank beside the Stone Boat, with a perforated deck to see the Stone Boat through, and information panels at both ends. The outline follows the streets the scheme covers, from Kimmage Cross Roads along Kimmage Road Lower, Harold’s Cross Road and Clanbrassil Street to New Street South, plus the cycle route by Poddle Park, Bangor Road, Blarney Park, Sundrive Road and Mount Argus.",
      short="Approved 2025: a cycle route along the river and a boardwalk beside the Stone Boat, with information panels.",
      anchor="the-boardwalk-at-the-stone-boat", outline=[[r] for r in json.load(open(os.path.join(OUT, "data", "busconnects-kimmage-outline.json"), encoding="utf-8"))], approx=True, acp="317660"),
 dict(id="plan-abp-316828-23", ref="ABP-316828-23", council="ABP", name="BusConnects Tallaght/Clondalkin to City Centre: Cork Street", addr="Clogher Road, Crumlin Road, Dolphin’s Barn, Cork Street, Dean Street and Patrick Street", lat=53.3378, lon=-6.2830, date="Lodged April 2023; approved 17 October 2024",
      what="The National Transport Authority’s bus and cycle scheme from Tallaght and Clondalkin to Christchurch, by Dolphin’s Barn, Cork Street, Dean Street and Patrick Street.",
      why="Culvert: crosses the culverted Poddle at St Luke’s Avenue, with no work in the river. Archaeology: Spring Bridge, where a Poddle branch still runs in a concrete culvert, the City Watercourse at Cork Street, St Nicholas’ Bridge and the Patrick Street mill; an archaeologist monitors the digging. The outline, drawn by us from the street lines, covers only the city end, from Clogher Road and Crumlin Road to Christchurch.",
      short="Approved 2024: the bus route along Cork Street and Patrick Street crosses the Poddle’s old channels, bridges and mills.",
      anchor="where-the-scheme-meets-the-poddle", outline=[[r] for r in json.load(open(os.path.join(OUT, "data", "busconnects-tallaght-clondalkin-outline.json"), encoding="utf-8"))], approx=True, acp="316828"),
 dict(id="plan-4802-22", ref="4802/22", council="DCC", name="Presentation Secondary School, Warrenmount", addr="Presentation Secondary School, Warrenmount, Clarence Mangan Road, Dublin 8", lat=53.33601, lon=-6.27772, date="Lodged September 2022; granted March 2023",
      what="A single-storey special education classroom, play area and wider gate at the school.",
      why="Culvert: the culverted Poddle runs along the school’s northern boundary. Archaeology: just south of the Double Mills millpond (DU018-020398); test trenches in 2023 found about 1.2 m of fill and nothing older. Pin at the centre point given on the site location map.",
      short="2023: the Poddle in its culvert along the school’s northern boundary, beside the millpond of the Double Mills.",
      anchor="the-poddle-on-the-north-boundary", outline=None, approx=True, acp=None),
 dict(id="plan-2768-09", ref="2768/09", council="DCC", name="Tenters, Blackpitts", addr="Tenters, Blackpitts, Dublin 8", lat=53.3367, lon=-6.2756, date="Lodged 9 April 2009",
      what="Tenters development for BAM Property: housing on the old tannery ground at Blackpitts and Mill Street.",
      why="Culvert: the engineers’ drawings show long sections through two existing Poddle culverts about 2 m below the street, and a new 1.8 m wide concrete box to reroute it. Archaeology: digs on the site found a brick culvert, river channel deposits and tannery remains.",
      short="Drawings for the Tenters development, 2009: long sections through the culverts about 2 m below the street.",
      anchor="blackpitts-the-culvert-on-the-drawings", outline=None, approx=True, acp=None),
 dict(id="plan-4156-06", ref="4156/06", council="DCC", name="Donore Avenue", addr="Donore Avenue, Dublin 8 (old printing works)", lat=53.3372, lon=-6.2812, date="Lodged 21 July 2006",
      what="Mixed-use development on the site of a printing works beside the White Swan Business Park.",
      why="Culvert: the drainage drawing shows the culverted Poddle running diagonally across the site, with a strip marked “Poddle keep 6 m distance”.",
      short="2006 plans: culvert crossing the old printing works, with a 6 m keep-clear strip.",
      anchor="donore-avenue-keeping-clear-of-the-culvert", outline=None, approx=True, acp=None),
 dict(id="plan-4423-19", ref="4423/19", council="DCC", name="27–29 New Row South", addr="27–29 New Row South, Dublin 8", lat=53.3371, lon=-6.2769, date="Lodged 2019; planner recommended grant, 30 March 2020",
      what="Hotel and shared living, 4 to 8 storeys, round a protected former laundry, for TC Fumbally Properties.",
      why="Culvert: the Poddle runs in a culvert along the site’s eastern edge, with a culverted mill race; 3 m kept clear each side. Flooding: small strip in Flood Zone B. Archaeology: three late 17th-century Dutch Billy houses found below the slab.",
      short="2019 plans: culvert and culverted mill race under the site; 3 m clear each side; Dutch Billy houses found below the slab.",
      anchor="new-row-south-the-culvert-and-the-mill-race", outline=None, approx=True, acp=None),
 dict(id="plan-3853-17", ref="3853/17", council="DCC", name="43–50 Dolphin’s Barn Street", addr="43–50 Dolphin’s Barn Street, Dublin 8 (Aldi)", lat=53.3349, lon=-6.2900, date="Lodged 2017; granted on appeal (ABP-302149-18), 31 October 2018",
      what="Aldi shop with apartments above and a basement.",
      why="Watercourse: the City Watercourse (“the Pipes”) runs just outside the west boundary; a dig 40 m south found it 1 m wide inside, between limestone walls, with a sewer laid down its middle. Archaeology: the report’s old maps show a branch labelled “Poddle” crossing the street at Spring Bridge.",
      short="2017 plans: the City Watercourse runs just west of the site; a dig nearby found it 1 m wide inside, between limestone walls, with a sewer laid down its middle.",
      anchor="dolphin-s-barn-street-the-pipes-behind-the-shop", outline=None, approx=True, acp="302149"),
 dict(id="plan-4223-18", ref="4223/18", council="DCC", name="Ship Street Great", addr="Ship Street Great and Chancery Lane, Dublin 8", lat=53.3416, lon=-6.2692, date="Lodged 22 October 2018",
      what="Office and convention centre between Ship Street Great and Chancery Lane.",
      why="Culvert: the engineering report describes the Poddle’s piped line past the city wall and round Dublin Castle, and includes a Dublin City Council drainage record map of the streets around the site.",
      short="2018 plans: the Poddle’s line through the city near the Castle, with a Dublin City Council drainage record map.",
      anchor="ship-street-and-the-castle-the-line-through-the-city", outline=None, approx=True, acp=None),
 dict(id="plan-sd168-0003", ref="SD168/0003 (as printed)", council="SDCC", name="Castletymon Library", addr="Castletymon Road, Tallaght", lat=53.2968, lon=-6.345, date="Built 2019 to 2020",
      what="Public library (council Part VIII scheme).", why="The flood scheme’s planning report says the site is “adjacent to the River Poddle”. The reference as printed could not be matched in the council’s records, so the pin is placed by us.", anchor=None, outline=None, approx=True, acp=None),
 dict(id="plan-sd16a-0257", ref="SD16A/0257 and SD19A/0289", council="SDCC", name="Scoil Aonghusa, Balrothery", addr="Balrothery, Tallaght", lat=53.2862, lon=-6.344, date="Granted 2016 and 2019",
      what="School extension (done December 2017) and a temporary prefab classroom.", why="Listed in the flood scheme’s planning history; mostly more than 100 m from the river.", anchor=None, outline=None, approx=True, acp=None),
 dict(id="plan-sd18a-0360", ref="SD18A/0360", council="SDCC", name="Terenure Badminton Club", addr="Whitehall Road, Dublin 12", lat=53.3062, lon=-6.305, date="Deemed withdrawn",
      what="Seven houses.", why="Listed in the flood scheme’s planning history.", anchor=None, outline=None, approx=True, acp=None),
 dict(id="plan-sd24a-0059", ref="SD24A/0059 and SD23A/0111", council="SDCC", name="180 Whitehall Road", addr="180 Whitehall Road, Dublin 12", lat=53.307, lon=-6.316, date="Refused 2023 and 14 May 2024; appeal ABP-319916-24",
      what="A house to the rear of No. 180.", why="Flooding: “located adjacent to the River Poddle and within the fluvial Flood Zone A and B”, overlapping the Poddle riparian corridor; refused for flood risk.", anchor=None, outline=None, approx=True, acp='319916'),
 dict(id="plan-sd22a-0094", ref="SD22A/0094", council="SDCC", name="42 Whitehall Road", addr="42 Whitehall Road, Terenure, Dublin 12", lat=53.3083, lon=-6.309, date="Refused 26 May 2022; appeal ABP-313855-22",
      what="Infill house.", why="Flooding: a third party said it is “within the fluvial flood zone of the River Poddle”.", anchor=None, outline=None, approx=True, acp='313855'),
 dict(id="plan-3193-19", ref="3193/19", council="DCC", name="KCR Estate, Ravensdale Park", addr="Unit 1, KCR Estate, Ravensdale Park, Kimmage", lat=53.3128, lon=-6.2985, date="Lodged 2019",
      what="12 apartments.", why="The flood scheme report says it is “in the vicinity of the River Poddle”.", anchor=None, outline=None, approx=True, acp=None),
 dict(id="plan-lrd6018-22-s3", ref="LRD6018/22-S3", council="DCC", name="Carlisle site, 208 apartments", addr="Kimmage Road West, Dublin 12", lat=53.315, lon=-6.304, date="Granted 2023, quashed May 2025, granted again October 2025 (ACP-322982-25)",
      what="208 apartments.", why="Flooding: residents raised “flooding from the Poddle River”.", anchor=None, outline=None, approx=True, acp='322982'),
 dict(id="plan-weblrd6073-25-s3b", ref="WEBLRD6073/25-S3", council="DCC", name="Carlisle site, 145 apartments", addr="Kimmage Road West, Dublin 12", lat=53.3146, lon=-6.3032, date="DCC granted August 2025; appeal ACP-323664-25",
      what="145 apartments.", why="Flooding: residents cited “the flooding history of the Poddle River”.", anchor=None, outline=None, approx=True, acp='323664'),
 dict(id="plan-mount-argus-lands", ref="No reference found", council="DCC", name="Mount Argus church lands", addr="Kimmage Road Lower, Harold’s Cross", lat=53.3222, lon=-6.2862, date="Being built in 2020",
      what="Large housing scheme.", why="Culvert and channel: the river runs through the site, with “two new road bridges and concrete channels”.", anchor=None, outline=None, approx=True, acp=None),
 dict(id="plan-3739-20", ref="3739/20", council="DCC", name="Lot 1, Mount Argus Road", addr="Kimmage Road Lower and Mount Argus Road", lat=53.3214, lon=-6.2878, date="Granted 17 November 2021",
      what="Retention of gates and railings.", why="The file does not mention the Poddle; it is on the river’s line at Mount Argus.", anchor=None, outline=None, approx=True, acp='309422'),
 dict(id="plan-2643-21", ref="2643/21 (appeal ABP-312274-21)", council="DCC", name="Mount Argus, former monastery lands", addr="Former Mount Argus Monastery lands, Kimmage Road Lower, Dublin 6W", lat=53.3229, lon=-6.285, date="Not known",
      what="22 apartments in the church grounds.", why="Named in the flood scheme inspector’s report; what it says about the river is not checked yet.", anchor=None, outline=None, approx=True, acp='312274'),
 dict(id="plan-3400-23", ref="3400/23 and 2027/17", council="DCC", name="69D Donore Avenue", addr="69D Donore Avenue, Dublin 8", lat=53.3356, lon=-6.2838, date="Refused by DCC (river setback); appeal ABP-318518-23",
      what="68 apartments and two shops (2023); an earlier scheme in 2017.", why="Culvert: “a culverted section of the River Poddle crosses the site” for about 20 m; the Abbey Stream setback was about 5 m in 2017.", anchor=None, outline=None, approx=True, acp='318518'),
 dict(id="plan-4261-03", ref="4261/03", council="DCC", name="White Swan Business Park", addr="Donore Avenue / South Circular Road, Dublin 8", lat=53.3376, lon=-6.2798, date="Granted 2003",
      what="Business park works.", why="Included a “new guardrail to the River Poddle”.", anchor=None, outline=None, approx=True, acp=None),
 dict(id="plan-2475-18", ref="2475/18", council="DCC", name="St Teresa’s Gardens", addr="Donore Avenue, Dublin 8", lat=53.3346, lon=-6.2864, date="Part 8, approved 11 June 2018; later LDA scheme ABP-315306-22",
      what="Council regeneration: 54 new homes, two flat blocks demolished, and a new park with a pitch (later, an LDA scheme of 543 homes).", why="Culvert: the Abbey Stream runs under the site in a 1.4 m concrete culvert, surveyed from inside in 2014. Flooding: a detention pond at the Donore Avenue end of the park. Archaeology: monitoring of all groundworks along the old watercourse lines.",
      short="2018 scheme over the Abbey Stream: a survey inside its 1.4 m culvert, a flood pond, and the old streams on the maps.", anchor="the-abbey-stream-under-the-site", outline=None, approx=True, acp=None),
 dict(id="plan-abp-315306-22", ref="ABP-315306-22", council="ABP", name="The Donore Project, St Teresa’s Gardens", addr="Former St Teresa’s Gardens, Donore Avenue, Dublin 8", lat=53.3340, lon=-6.2878, date="Lodged December 2022; approved 27 June 2023",
      what="Land Development Agency scheme: 543 apartments, a café, community and artist workspace and a crèche.",
      why="Archaeology: 2014, 2019 and 2021 digs for the Abbey Stream, which lies just outside the site. Culvert: an old 1,030 mm culvert under St Teresa’s Church grounds stays full of water as storage. Flooding: Poddle flood levels of 18.37 m (1 in 100) and 18.49 m (1 in 1,000) near the site. Pin placed by us.",
      short="Approved 2023: 543 homes, the search for the Abbey Stream, a culvert that stays full, and the flood levels on Donore Avenue.", anchor="looking-for-the-abbey-stream", outline=None, approx=True, acp='315306'),
 dict(id="plan-3826-22", ref="3826/22", council="DCC", name="Sweeney’s Terrace", addr="Sweeney’s Terrace, Dublin 8", lat=53.336, lon=-6.2772, date="DCC granted 7 October 2022; appeal ABP-314978-22",
      what="25 apartments.", why="Culvert: Irish Water records show the Poddle in a 1,200 mm culvert from Clarence Mangan Road along the south of the site. The revised plans open up a longer stretch of the river, repair its walls and add gabions, with 360 sq m of open space along it.",
      short="Granted on appeal 2024: the culvert from Clarence Mangan Road on the Irish Water records, and a longer stretch of the river opened up.", anchor="sweeney-s-terrace-the-river-at-the-back-of-the-lane", outline=None, approx=True, acp='314978'),
 dict(id="plan-abp-303436-19", ref="ABP-303436-19", council="DCC", name="Sweeney’s Corner", addr="Mill Street and Clarence Mangan Road, Dublin 8", lat=53.3363, lon=-6.276, date="Granted April 2019 (not checked)",
      what="Student beds and 37 build-to-rent flats.", why="Culvert: the Poddle runs east–west at the south end of the site and enters a culvert at the eastern boundary; flood wall recladding.", anchor=None, outline=None, approx=True, acp='303436'),
 dict(id="plan-3475-14", ref="3475/14 and 3389/05", council="DCC", name="New Mill, Mill Street", addr="Mill Street, Dublin 8", lat=53.337, lon=-6.277, date="DCC granted April 2015; An Bord Pleanála granted on appeal PL29S.244805, September 2015",
      what="Student housing and offices (2014), on the same lands as earlier permissions in 2005.", why="Culvert: the Poddle open in the south-west corner, then a 1.5 m pipe; an overflow built after the 1998 flood runs into the old mill race brick culvert of the Double Mills, partly replaced by a new box culvert. Archaeology: mill floors, a wheel pit and a 12th or 13th-century oak beam. A 2005 condition gave public access to the exposed river from the Sweeney’s Terrace laneway.",
      short="2015: the overflow built after the 1998 flood, the old mill race brick culvert of the Double Mills, and a 12th-century oak beam.", anchor="new-mill-student-homes-on-the-double-mills", outline=None, approx=True, acp='244805'),
 dict(id="plan-2182-16", ref="2182/16", council="DCC", name="Mill Street and Blackpitts", addr="Mill Street and Blackpitts, Dublin 8", lat=53.3369, lon=-6.2754, date="Granted June 2016",
      what="303 student bedspaces beside the permitted hotel, for BAM Property.", why="Culvert: the mill race from Mill Street meets the Poddle’s culvert about 35 m east of Warrenmount Lane; the river moved into a new 1.6 m by 1 m box culvert under a new street. Flooding: JBA flood risk assessment, the block in a local hollow.",
      short="2016: the drawings show the mill race from Mill Street meeting the Poddle’s culvert, and a new box culvert under a new street.", anchor="mill-street-and-blackpitts-where-the-mill-race-meets-the-river", outline=None, approx=True, acp=None),
 dict(id="plan-4685-05", ref="4685/05", council="DCC", name="Tenters archway", addr="Tenters, Blackpitts, Dublin 8", lat=53.3364, lon=-6.2752, date="2005",
      what="Underpinning to keep an old archway.", why="Named on the 2009 culvert drawings for the Tenters development. The council’s record under this number is a site in Ballymun, so the number on the drawings may be misprinted; pin placed by us.", anchor=None, outline=None, approx=True, acp=None),
]
# Site boundaries (13 Dec 2026): Dublin City Council MapZone planning map (DCC files from 2003) and the national
# Planning Application Sites layer (SDCC files, and DCC from 2019), read on Mark's PC. Keyed by the first reference of each entry.
_OUT = json.load(open(os.path.join(OUT, "data", "planning-outlines.json"), encoding="utf-8"))
_OUT_KEY = {"4156/06": "4156/06", "3400/23 and 2027/17": "4156/06", "2643/21 (appeal ABP-312274-21)": "ABP-312274-21", "3475/14 and 3389/05": "3475/14",
            "SD16A/0257 and SD19A/0289": "SD16A/0257", "SD24A/0059 and SD23A/0111": "SD24A/0059", "WEBLRD6073/25-S3": "LRD6018/22-S3"}
for f in PLANNING:
    ring = _OUT.get(_OUT_KEY.get(f["ref"], f["ref"]))
    if ring:
        f["outline"], f["approx"] = ring, False
        f["lat"] = round(sum(p[0] for p in ring[:-1]) / (len(ring) - 1), 5)
        f["lon"] = round(sum(p[1] for p in ring[:-1]) / (len(ring) - 1), 5)
for f in PLANNING:
    f["page"] = PLAN_PAGE_BY_ID.get(f["id"])
assert all(f["page"] for f in PLANNING if f.get("short"))
# Read files last, so their outlines sit on top where sites overlap.
PLANNING.sort(key=lambda f: bool(f.get("short")))
# Old Ordnance Survey maps as switchable layers (13 Dec 2026). Each image is a north-up mosaic made from the sheet
# photos, stretched to today's streets from pins (project files dcla-maps/through-the-years); expect errors of 10-30 m,
# more near a book's spine. Colour, as the archive maps are (exception to the B&W rule).
_UCD = 'Ordnance Survey Ireland, published by <a href="https://digital.ucd.ie/c0055/timeline.html">UCD Library</a>, CC BY-NC-SA 4.0'
_DCLA = 'Ordnance Survey sheets annotated by the Dublin Corporation Waterworks Department, {ref}. Courtesy of Dublin City Library &amp; Archive'
OLDMAPS = [
 dict(name="1847", title="1847 OS five-foot town plan", img=[["img/oldmaps/1847.webp", [[53.3288598634567, -6.2843732201714255], [53.3461298957959, -6.255056524420573]]]],
      short="1847 map: UCD Library, CC BY-NC-SA",
      credit="1847 five-foot town plan of Dublin, sheets 20, 21, 26 and 31: " + _UCD),
 dict(name="1876", title="1876 OS city and Rathmines sheets", img=[["img/oldmaps/1876-rathmines.webp", [[53.32000700682716, -6.3000318555109], [53.3315323392023, -6.270722680718425]]],
                       ["img/oldmaps/1876.webp", [[53.325159, -6.301333], [53.331905, -6.272347]]],
                       ["img/oldmaps/1876-kimmage.webp", [[53.30851, -6.300037], [53.320031, -6.285356]]]],
      short="1876 maps: UCD Library, CC BY-NC-SA; Dublin City Library &amp; Archive",
      credit="1876 Rathmines and Rathgar township plan, sheets XVIII.85, .95, .96, XXII.5 and XXII.15: " + _UCD + ". 1876-77 city sheets XVIII.85 and XVIII.86 (Rutland, Greenmount and Portobello): " + _DCLA.format(ref="WW/12/17–18")),
 dict(name="c.1890", title="c.1890 OS city sheets", img=[["img/oldmaps/c1890.webp", [[53.33063, -6.301859], [53.349, -6.255004]]],
                         ["img/oldmaps/1888-dolphins-barn.webp", [[53.331514, -6.300023], [53.337286, -6.285342]]]],
      short="c.1890 maps: Courtesy of Dublin City Library &amp; Archive; UCD Library, CC BY-NC-SA",
      credit="City sheets revised or reprinted c.1886–94, from Wellington Quay and Trinity south to the canal: " + _DCLA.format(ref="WW/12/17–18") + ". 1888 city sheet XVIII.75, 2nd edition (Dolphin’s Barn): " + _UCD),
 dict(name="1907–11", title="1907–11 OS city and county sheets", img=[["img/oldmaps/1907-11.webp", [[53.304240, -6.320006], [53.349191, -6.255236]]],
                          ["img/oldmaps/1909-wellington-quay.webp", [[53.34419857312723, -6.267626353790614], [53.345787395957196, -6.264059115523466]]]],
      short="1907–11 maps: Courtesy of Dublin City Library &amp; Archive",
      credit="City sheets revised 1907–09 (Kingsbridge and Steevens’ Lane, sheet XVIII.55, added January 2027) and county sheets XVIII.15 and XXII.2, published 1911: " + _DCLA.format(ref="WW/12/17–19")),
]
# More old maps as tile layers loaded from Dublin Historic Maps (dublinhistoricmaps.ie, compiled by Brian Hollinshead),
# added 21 Dec 2026. The site states no licence; Mark chose to show them with full credit and a link back. Tiles come
# were taken from the compiler's own server (static.hollinshead.net) and mapwarper.net; each "courtesy" line is the one they give.
_HS = "https://static.hollinshead.net/mapdata/{}/tiles/{{z}}/{{x}}/{{y}}.png"
def _t(src, lo=None, hi=None):
    t = dict(url=_HS.format(src) if "/" not in src else src)
    if lo: t["minNativeZoom"] = lo
    if hi: t["maxNativeZoom"] = hi
    return t
DHMAPS = [
 dict(name="1756 Rocque, city", tiles=[_t("1756_rocque_sw", None, 16), _t("1756_rocque_se", None, 16)], courtesy="Andrew Bonar-Law"),
 dict(name="1760 Rocque, County Dublin", tiles=[_t("29087", 7, 15), _t("31932", 7, 15)], courtesy="Andrew Bonar-Law"),
 dict(name="1776 Plan of Dublin", tiles=[_t("60627", 12, 17)], courtesy="South Dublin Libraries Local Studies"),
 dict(name="1797 Dublin City, with wards", tiles=[_t("29097", 7, 16)], courtesy="Trinity College Map Library"),
 dict(name="1816 Taylor, Environs of Dublin", tiles=[_t("44570", 7, 14)], courtesy="Andrew Bonar-Law"),
 dict(name="1818 Precincts of St Patrick’s", tiles=[_t("34110", 15, 19)], courtesy="Brian Hollinshead"),
 dict(name="1831 Plan of the City of Dublin", tiles=[_t("1831_plan_of_city", 12, 14)], courtesy="Dublin City Library and Archive"),
 dict(name="1838–47 OS five-foot sheets 19, 27, 32", tiles=[_t("32474", 7, 16), _t("28804", 14, 19), _t("32472", 7, 16)], courtesy="Roger Jermyn"),
 dict(name="1912 OS six-inch, city", tiles=[_t("44716", 7, 16)], courtesy="Morrough Lacey"),
 dict(name="1914 South City, 12 inches to the mile", tiles=[_t("32482", 7, 16)], courtesy=""),
 dict(name="1937 OS six-inch", tiles=[_t("https://mapwarper.net/layers/tile/147/{z}/{x}/{y}.png"), _t("19500")], courtesy="OpenStreetMap Ireland and Brian Hollinshead"),
 dict(name="1948 OS 1:25,000", tiles=[_t("33905", 7, 14)], courtesy="Morrough Lacey"),
]
DHM_LINK = '<a href="https://www.dublinhistoricmaps.ie/">Dublin Historic Maps</a>'
# Local copies (21 Dec 2026, Mark asked): tiles along the river corridor, zoom 12-17, downloaded once into img/dhm/<map>-<sheet>/
# as webp (script kept in project files dhm-tiles/fetch.py). The site no longer loads anything from the source servers.
for i, m in enumerate(DHMAPS):
    for j, t in enumerate(m["tiles"]):
        d = f"img/dhm/{i}-{j}"
        zs = sorted(int(z) for z in os.listdir(d)) if os.path.isdir(d) else []
        t["src"] = t["url"]
        t["url"] = d + "/{z}/{x}/{y}.webp"
        if zs: t["minNativeZoom"], t["maxNativeZoom"] = zs[0], zs[-1]
    m["tiles"] = [t for t in m["tiles"] if os.path.isdir(t["url"].split("/{z}")[0])]
for m in DHMAPS:
    m["short"] = m["name"] + ": " + DHM_LINK + (", courtesy " + m["courtesy"] if m["courtesy"] else "")
MAPDATA = json.dumps(dict(oldmaps=OLDMAPS, dhmaps=[dict(name=m["name"], short=m["short"], tiles=[{k: v for k, v in t.items() if k != "src"} for t in m["tiles"]]) for m in DHMAPS], pint=PINT_SVG.replace('width="24" height="32"', 'width="14" height="19"'), pintStop=WALK_N["meander-st-jamess-gate"], river=river, stops=stops_js, mills=MILLS, works=WORKS, digs=DIGS, gauges=GAUGES, channels=CHANNELS, crossings=CROSSINGS, meanders=MEANDERS_JS, photos=[p[:5] + (small('img/' + p[5] + '.jpg'),) + p[6:] for p in PHOTOS], planning=[{k: f[k] for k in ('id', 'ref', 'council', 'name', 'addr', 'lat', 'lon', 'date', 'what', 'why', 'page', 'outline', 'approx', 'acp')} for f in PLANNING], portals=dict(DCC=DCC_PORTAL, SDCC=SDCC_PORTAL, ACP=ACP_CASE)), ensure_ascii=False)

map_body = (
 '<div class="wrap page"><header class="page-head"><p class="kicker">Map</p><h1>The Poddle on today’s map</h1>'
 '<p class="dek">The river, its old branches, the walk stops, mills and flood works on today’s streets, with old maps underneath if you want them. '
 'Tap anything on the map to read about it. Use the panel to choose what to show.</p></header>'
 '<div class="map-shell"><div id="map" role="region" aria-label="Map of the River Poddle"></div>'
 '<div id="layers" class="map-panel" aria-label="Choose what to show on the map"></div></div>'
 '<details class="map-notes note" id="map-notes"><summary>How the lines were drawn, and where the old maps come from</summary>'
 '<p>Old maps: choose a map from the list at the top right of the map to lay it under the river lines, use the slider to fade it, and press Today to take it away. Four of them are Ordnance Survey sheets fitted for this site. Each one is pieced together from photographs of the sheets and stretched to fit today’s streets, so expect errors of 10 to 30 metres, more where a sheet crossed the spine of the book. ' + ' '.join(m['credit'] + '.' for m in OLDMAPS) + '</p>'
 '<p>The other maps in the list are copies of maps from ' + DHM_LINK + ', compiled by Brian Hollinshead, who scanned and fitted them to today’s streets with other collectors and libraries. We keep copies only for the area around the river. Shown with thanks: ' + '; '.join(m['name'] + (' (courtesy ' + m['courtesy'] + ')' if m['courtesy'] else '') for m in DHMAPS) + '. Some cover only part of the river, and the older surveys are less accurate than the Ordnance Survey sheets.</p>'
 '<p>River line © OpenStreetMap contributors. The City Watercourse, the Abbey Stream and Dodder Overflow are approximate routes, not surveyed lines. The City Watercourse as far as the Grand Canal follows the OpenStreetMap line, which was drawn from old Ordnance Survey and Taylor maps, except between Clogher Road and Rutland House, where it is redrawn from the 1876 and 1909 Ordnance Survey sheets; from the canal at Dolphin’s Barn up the Back of the Pipes it is traced from the 1909 Ordnance Survey sheets. The drain off the City Watercourse at Rutland Avenue is traced from the 1909 Ordnance Survey sheet. From Greenmount the river is drawn along the western branch, the old Abbey Stream, because that is where the water goes today (1909 Ordnance Survey, the 2003 Parnell Road find, the flood scheme’s catchment map and the planning drawings along the way); the straight line north to Blackpitts is shown in grey as the ancient, historic course. Around St Teresa’s Gardens the river, the silted Abbey Stream culvert and the Hangman’s Stream follow the 2013 watercourse map in Archaeology Plan’s 2019 report on the site. From the Roaring Meg sluice the river follows the old Tenter Water, an 18th-century channel that took the Hangman’s Stream’s bed through the Tenter Fields: the 2013 map as far as Donore Avenue, then the OpenStreetMap line to the culvert that crosses Clarence Mangan Road (Irish Water records in the Sweeney’s Terrace flood report, planning ref 3826/22). Through the Mill Street and Blackpitts sites the culverts are traced by eye from the planning drawings (3475/14 drawing 115; 2182/16 drawing C-004 and the JBA flood report), and past New Row South from drawing C2 of 4423/19. The rest of the City Watercourse, the Commons Water and the lower Abbey Stream follow the hand-drawn map of the <a href=\"media.html#poddle-research\">Crumlin and Walkinstown History Group’s Poddle project</a>, which gives no source for its lines. The underground Poddle from Patrick Street to Wellington Quay, including the City Hall branch, is redrawn along today’s streets from written descriptions and a plan in D. McEntee and M. Corcoran’s Dublin City Council book <a href="media.html#src-mcentee">The Rivers Dodder and Poddle</a>, the 1927 paper by the priest and historian <a href="media.html#src-ronan">Rev. Myles V. Ronan</a>, and the 1973 essay “Down the Old Poddle” by <a href="people.html#sister-ann-dominica-fitzgerald">Sister Ann Dominica Fitzgerald</a>; the route is theirs, but the exact line under each street is our best fit. Some mill sites are approximate too, and say so.</p>'
 '</details>'
 '<noscript><p>The map needs JavaScript. The river walk is also listed on the <a href="walk.html">river walk page</a>.</p></noscript></div>'
 '<link rel="stylesheet" href="vendor/leaflet.css">'
 '<script src="vendor/leaflet.js"></script>'
 '<script>const DATA = ' + MAPDATA + ';</script>'
 '<script src="mapsafe.js?v=' + ASSET_V + '"></script><script src="flow.js?v=' + ASSET_V + '"></script><script src="map.js?v=' + ASSET_V + '"></script>')
write("map.html", shell("map", f"Map · {SITE}", "Interactive map of the River Poddle: river walk stops, mill sites and flood works.", map_body, "map.html"))

live_body = '''<div class="wrap page"><header class="page-head"><p class="kicker">Live data</p><h1>River levels, flood maps and models</h1>
<p class="dek">What the water is doing now, and where to explore the flood models behind the scheme.</p></header>
<div class="page-grid solo"><div class="text">
<section><h2>Is there a gauge on the Poddle?</h2>
<p>Not one that publishes live readings. The Office of Public Works runs Ireland’s network of river gauges, and none of its public stations is on the Poddle; nor is any of the council gauges that the EPA publishes on its HydroNet site. The nearest are on the Dodder, the river the monks borrowed water from at Balrothery, and the one the Lakelands Overflow still sends flood water back to. When the Dodder is high after heavy rain on the Dublin Mountains, the Poddle is usually rising too.</p></section>
<section><h2>The Dodder and the Liffey now</h2>
<p>The Poddle ends in the Liffey at Wellington Quay, where the river is tidal. The Office of Public Works has no live gauge on the Liffey in the city, so the Liffey reading here is the Marine Institute’s tide gauge at Dublin Port, a few kilometres downstream, which shows the tide the Poddle’s outfall meets.</p>
<div id="gauges" class="gauges"><p class="muted">Loading the latest readings…</p></div>
<p class="note">Dodder: water level in metres above each gauge’s staff zero, over the last seven days; provisional data from the Office of Public Works via waterlevel.ie. Liffey: sea level at Dublin Port in metres above Ordnance Datum (Malin), from the Marine Institute’s Irish National Tide Gauge Network. Refreshed on this site every hour. Not for flood warning.</p></section>
<section><h2>Flood warnings</h2>
<p>For live weather and rain warnings, check <a href="https://www.met.ie/warnings" rel="noopener">Met Éireann’s warnings page</a>. South Dublin County Council and Dublin City Council post flood alerts on their own channels during events.</p></section>
<section><h2>Explore the flood models</h2>
<p>The flood scheme was designed with a computer model of the river: a hydraulic model that works out how deep and how fast the water runs in floods of different sizes. The model itself isn’t public, but its results are.</p>
<ul class="links">
<li><a href="https://www.floodinfo.ie/map/floodmaps/" rel="noopener">floodinfo.ie flood maps</a>: the national interactive flood map. Zoom to Harold’s Cross, Kimmage or Templeogue and switch on the river flood extents to see the modelled flood outlines along the Poddle.</li>
<li><a href="https://www.floodinfo.ie/map/floodplans/" rel="noopener">floodinfo.ie flood plans</a>: the flood risk management plans and the schemes proposed for each area.</li>
<li><a href="https://www.poddlefas.ie/" rel="noopener">poddlefas.ie</a>: the flood alleviation scheme’s own site, with the project background and updates.</li>
<li><a href="https://data.gov.ie/dataset/wfd-river-waterbody-status-2016-2021" rel="noopener">River water quality status, 2016 to 2021</a>: the EPA’s ecological status for every river, the Poddle included.</li>
<li><a href="https://waterlevel.ie/" rel="noopener">waterlevel.ie</a>: all the Office of Public Works’ live gauges, with downloads.</li>
<li><a href="https://epawebapp.epa.ie/Hydronet/#09009" rel="noopener">EPA HydroNet: Willbrook Road</a>: the council gauge on the Owendoher in Rathfarnham, a Dodder tributary under 2 km east of the Poddle at Templeogue. HydroNet also has the other council gauges in the Dodder and Liffey catchments.</li>
</ul>
<p>A 1-in-100-year flood is a flood with a 1% chance of happening in any one year. It is the standard the Poddle scheme is built to.</p></section>
</div></div></div>
<script src="levels.js?v=''' + ASSET_V + '''"></script>'''
live_body = re.sub(r'<a href="(https?://[^"]+)"( rel="noopener")?>', r'<a href="\1" target="_blank" rel="noopener noreferrer">', live_body)
write("river-data.html", shell("river-data", f"Live data · {SITE}", "Live river levels near the Poddle, flood maps and flood model data.", live_body, "river-data.html"))


# ------------------------------------------------------------ mill sites page
WM = "https://upload.wikimedia.org/wikipedia/commons/thumb/"
CUR = {
 "poddle-park": (WM + "9/9e/River_Poddle_at_Poddle_Park.jpg/960px-River_Poddle_at_Poddle_Park.jpg", "The Poddle at Poddle Park, Kimmage, today", "O’Dea, CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:River_Poddle_at_Poddle_Park.jpg"),
 "kimmage": ("https://upload.wikimedia.org/wikipedia/commons/d/d2/The_Poddle_River%2C_Kimmage_-_geograph.org.uk_-_447191.jpg", "The Poddle in Kimmage, 2007", "JP, CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:The_Poddle_River,_Kimmage_-_geograph.org.uk_-_447191.jpg"),
 "jerome": (WM + "3/35/River_Poddle_by_Mount_Jerome_Cemetery_%28geograph_3544859%29.jpg/960px-River_Poddle_by_Mount_Jerome_Cemetery_%28geograph_3544859%29.jpg", "The Poddle by Mount Jerome Cemetery, 2013", "jwd, CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:River_Poddle_by_Mount_Jerome_Cemetery_(geograph_3544859).jpg"),
 "blackpitts-millstone": ("img/blackpitts-millstone.jpg", "The millstone from this mill, recovered when the Blackpitts student accommodation was built, December 2026", "Photo: Mark Finegan", "img/blackpitts-millstone.jpg"),
 "greenmount": (WM + "d/dd/GREENMOUNT_LANE-AVENUE-COURT_%28HOME_TO_A_NUMBER_OF_ENTERPRISING_BUSINESSES%29-200255.jpg/960px-GREENMOUNT_LANE-AVENUE-COURT_%28HOME_TO_A_NUMBER_OF_ENTERPRISING_BUSINESSES%29-200255.jpg", "Greenmount Lane today, home to small businesses", "William Murphy, CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:GREENMOUNT_LANE-AVENUE-COURT_(HOME_TO_A_NUMBER_OF_ENTERPRISING_BUSINESSES)-200255.jpg"),
}
HIST = {
 "valuation": ("img/grifiths-valution.jpg", "Griffith’s Valuation map of Dublin, mid-19th century"),
 "ronan": ("img/mount-jerome-diversion.jpg", "Rev. Myles Ronan’s 1927 map of the Poddle at Harold’s Cross, marking the Wood Mill and a mill pond"),
 "os1848": ("img/1848-os-map-small.jpg", "Ordnance Survey map, 1848"),
 "duncan": ("img/duncan-1821-poddle.jpg", "Duncan’s map of the County of Dublin, 1821, showing the Poddle flowing north-east from Tallaght. Figure 11-6. From the River Poddle flood scheme environmental impact assessment report, Chapter 11 (An Bord Pleanála case 306725)."),
 "os1843k": ("img/os-1843-kimmage.jpg", "Ordnance Survey six-inch map, 1843, showing the Poddle through Kimmage, with the Mount Down flour mill at lower left. Figure 11-7. From the River Poddle flood scheme environmental impact assessment report, Chapter 11 (An Bord Pleanála case 306725)."),
 "os1843h": ("img/os-1843-harolds-cross.jpg", "Ordnance Survey six-inch map, 1843, from Kimmage towards Harold’s Cross. Figure 11-8. From the River Poddle flood scheme environmental impact assessment report, Chapter 11 (An Bord Pleanála case 306725)."),
 "os1876t": ("img/os-1876-tinker-mill.jpg", "Ordnance Survey five-foot map, 1876, showing Tinker Mill and Brook Lawn. Figure 11-9. From the River Poddle flood scheme environmental impact assessment report, Chapter 11 (An Bord Pleanála case 306725)."),
 "os1876l": ("img/os-1876-larkfield.jpg", "Ordnance Survey five-foot map, 1876, showing Larkfield Mill and its ponds. Figure 11-10. From the River Poddle flood scheme environmental impact assessment report, Chapter 11 (An Bord Pleanála case 306725)."),
 "os1906mj": ("img/os-1906-mount-jerome.jpg", "Ordnance Survey 25-inch map, 1906 to 1909, showing Mount Jerome and Harold’s Cross. Figure 11-11. From the River Poddle flood scheme environmental impact assessment report, Chapter 11 (An Bord Pleanála case 306725)."),
 "taylor": ("img/taylor-1816-tongue.jpg", "Taylor’s map of the environs of Dublin, 1816, from Kimmage to Harold’s Cross, with the Tongue and a mill. Figure 11-5. From the River Poddle flood scheme environmental impact assessment report, Chapter 11 (An Bord Pleanála case 306725)."),
}
MILL_PAGES = [
 ("mount-down", "Mount Down Mill (Domville Mill)", "Templeogue", "Approximate site", "Duncan’s 1821 map of Dublin shows Domville Mill at Templeogue, upstream of Kimmage. Old accounts of the City Watercourse say the Poddle joined it at Mount Down Flour Mills. The 1906 to 1909 Ordnance Survey map labels it Mount Down Mill and shows it as disused. Local histories use the mill to mark the end of the Tymon River section, where the City Watercourse joins. In 1952 the Irish Independent reported its owner, Peter Cullen, suing Dublin Corporation for £20,000 over the mill’s old water right; the Crumlin and Walkinstown History Group says the Cullens held it from 1916 to 1969 and dates the demolition to 1973, but Sister Ann Dominica Fitzgerald wrote in the Irish Press on 1 May 1972 that the mill had already been razed.", ["duncan", "os1843k"], []),
 ("ravensdale", "Ravensdale Mills and Farrington’s Mill", "Kimmage Road Lower and Kimmage Cross Roads", "Farrington’s site approximate", "Two mills worked side by side on this stretch. Ravensdale Mills was a corn and flour mill with its own pond, sluice and weir, on maps from the 1830s until 1940. Farrington’s Mill, beside Kimmage Cross Roads, was a flour mill that worked by water turbine until the 1920s. The 1843 Ordnance Survey map also shows Cutlers Mill and its millrace, and a flour mill with a pond in the Kimmage demesne, and the flood scheme’s heritage report says remains of the Ravensdale mill and Cutlers millrace may survive below ground. Ravensdale Park, beside the site, is one of the places being reshaped to store flood water in the flood alleviation scheme.", ["os1843k"], ["kimmage"]),
 ("larkfield", "Larkfield Mills and the St Martin’s Drive mill", "Sundrive Shopping Centre and St Martin’s Drive", "Approximate site", "Larkfield Mills, a mill with its pond, stood where the Sundrive Shopping Centre is now, and the name Larkfield survives in the area. Close by, near St Martin’s Drive, the first Ordnance Survey map shows another mill, a pond and a windmill together. The 1876 map names Tinker Mill and Larkfield Mill in the Brook Lawn and Sundrive Road area.", ["os1876t", "os1876l"], ["poddle-park"]),
 ("loaders-park", "Loader’s Park Mills", "Kimmage Road Lower", "Approximate site", "Local histories describe a corn mill on Kimmage Road Lower, and the building survives as the Waterwheel apartments. The flood scheme’s heritage report lists Loader’s Park Mill as a paper mill on the 1906 to 1909 map, south-east of Mount Argus, so the site may have changed use over time. The report finds no significant impact on its millrace.", ["valuation"], []),
 ("mount-argus", "Mount Argus mills", "Mount Argus Road", "", "In the 19th century there was a paper mill here, and a flour mill on Mount Argus Road that later became a laundry. The Stone Boat, where the river divides, is nearby.", ["taylor"], ["jerome"]),
 ("harolds-cross-park", "Harold’s Cross Park watermill", "Harold’s Cross Park", "", "One of several 19th-century watermills in Harold’s Cross village. Another was a flour mill by the gates of Mount Jerome.", ["os1843h"], ["jerome"]),
 ("greenmount", "Greenmount Mills and the Hospice mill pond", "Greenmount and Our Lady’s Hospice, Harold’s Cross", "", "The National Monuments Service records a mill site here. Greenmount was a corn mill that became a cotton mill by 1807 and was enlarged by the Quaker Pim family for cotton and linen. Beside it, a mill pond by Our Lady’s Hospice is shown on the 1910 Ordnance Survey map, and the priest and historian Rev. Myles V. Ronan’s 1927 map shows a mill pond and a Wood Mill on this part of the river, with the dotted line of an older water course beside them. Greenmount’s mill pond was among the last to disappear, covered over in the late 1960s. The lanes around it now hold small businesses.", ["ronan", "os1906mj"], ["greenmount"]),
 ("mill-street", "Double mill, Mill Street", "Mill Street and Blackpitts", "", "An oil and flour mill, linked to St Thomas’s Abbey, which gave Mill Street its name. Mill Street is first mentioned in 1711. By 1830 the street had several tanners and a fancy weaver, and by 1880 five tanners and a parchment maker. A split millstone recovered during the excavation for the Blackpitts student accommodation now stands by its courtyard steps; its plaque says the flour and oil mill worked on that site from the 16th century to the 19th, and the paving to the south of the courtyard marks the line of its mill stream.", ["valuation"], ["blackpitts-millstone"]),
 ("cross-poddle", "Medieval mill, Cross Poddle", "New Street, beside St Nicholas’ Bridge", "", "A medieval mill beside St Nicholas’ Bridge, outside St Nicholas’ Gate, at the junction of New Street, Patrick Street and Kevin Street. The old Cross Poddle ran beside it. In 1990 an excavation near Patrick Street led by the archaeologist Claire Walsh uncovered the timbers of a 13th-century corn mill.", ["valuation"], []),
]
def mill_fig(kind, key):
    if kind == "h":
        src, cap = HIST[key]
        return f'<figure class="fig"><img src="{src}" alt="{esc(cap)}" loading="lazy"><figcaption>Historic: {esc(cap)}</figcaption></figure>'
    src, cap, credit, page = CUR[key]
    return (f'<figure class="fig"><img src="{src}" alt="{esc(cap)}" loading="lazy" referrerpolicy="no-referrer"><figcaption>Today: {esc(cap)}. '
            f'<a href="{page}" rel="noopener">{esc(credit)}</a></figcaption></figure>')
cards = ""
for mid, name, where, flag, text, hist, cur in MILL_PAGES:
    figs = "".join(mill_fig("h", k) for k in hist) + "".join(mill_fig("c", k) for k in cur)
    mc = next((m for m in MILLS if m[4] == mid), None)
    links = (f' <p class="xlink"><a href="map.html?mill={mid}">Show on the map →</a> · <a href="https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={mc[1]},{mc[2]}" rel="noopener">Street View →</a></p>') if mc else ""
    tag = f' <span class="mill-flag">{esc(flag)}</span>' if flag and flag != "Now" else ""
    cards += (f'<article class="mill-card" id="{mid}"><div class="mill-text"><p class="kicker">{esc(where)}{tag}</p><h2>{esc(name)}</h2>'
              f'<p>{esc(text)}</p>{links}</div>'
              f'<div class="mill-figs">{figs}</div></article>')
mills_body = (
 '<div class="wrap page"><p class="crumb"><a href="history.html">History</a> · <a href="mills.html">The mills</a></p>'
 '<header class="page-head"><p class="kicker">Mill sites</p><h1>The mills of the Poddle, one by one</h1>'
 '<p class="dek">Nine mill sites, some of them groups of neighbours, from Templeogue to New Street, in order from source to sea. Select a mill marker on the <a href="map.html">map</a> to land on its entry here.</p></header>'
 + cards +
 '<p class="note">Almost nothing of these mills is left to see, so the “today” photographs show the river or the street at or near each site, not the mill itself. '
 'Sites marked approximate are placed from old maps and local histories. If you have a photograph or a memory of any of them, <a href="about.html">get in touch</a>.</p></div>')
write("mill-sites.html", shell("mill-sites", f"Mill sites · {SITE}", "The mills on the River Poddle, one by one, with historic maps and photographs of the sites today.", mills_body, "history.html"))

# ---- planning-record page: the main map, opened on the Planning files layer (map.js with MAPOPTS.planning)
_pm = ('<div class="map-shell plan-shell"><div id="map" role="region" aria-label="Map of the planning files along the Poddle"></div>'
       '<div id="layers" class="map-panel" aria-label="Choose what to show on the map"></div></div>'
       '<p class="note">River line © OpenStreetMap contributors. Site outlines are the councils’ site boundaries where we have them; a square pin means the position is taken from the address, so approximate. The same layer is on the <a href="map.html">main map</a>.</p>'
       '<noscript><p>The map needs JavaScript. The planning files are listed below.</p></noscript>'
       '<link rel="stylesheet" href="vendor/leaflet.css"><script src="vendor/leaflet.js"></script>'
       '<script>const DATA = ' + MAPDATA + '; const MAPOPTS = {planning: true};</script><script src="mapsafe.js?v=' + ASSET_V + '"></script><script src="flow.js?v=' + ASSET_V + '"></script><script src="map.js?v=' + ASSET_V + '"></script>')
_p = os.path.join(OUT, "planning-record.html")
_t = open(_p, encoding="utf-8").read()
assert _t.count("</header>") >= 2
_h = _t.index("</header>", _t.index('<article'))
open(_p, "w", encoding="utf-8").write(_t[:_h] + "</header>" + _pm + _t[_h + len("</header>"):])
