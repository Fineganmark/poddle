# The River Camac: pages for build_rivers.py (Dec 2026). DRAFT, hidden (see config.py).
# PAGES: (slug, title, description, body HTML). Links are written as if the page sat at
# the top level: "index.html" is this river's home, "shop.html" the shared shop.
#
# First full draft, 27-28 Dec 2026, written from published sources only (listed in SOURCES
# below and on sources.html). No pictures yet: Mark's own photos to come. Anything thin or
# unconfirmed carries a "To check" flag, as on the Poddle pages.

# ---- sources (key -> (title, url)); cited in the text as "(Source: ...)" and listed on sources.html
SOURCES = {
 "wiki": ("River Camac, Wikipedia", "https://en.wikipedia.org/wiki/River_Camac"),
 "brittas": ("Brittas Pond, Wikipedia", "https://en.wikipedia.org/wiki/Brittas_Pond"),
 "swift": ("Saggart: Swift Brook Mill, Ask About Ireland (South Dublin Libraries)", "https://askaboutireland.ie/reading-room/history-heritage/built-heritage-1700-today/the-mills-of-south-dublin/saggart-swift-brook-mill"),
 "clonmills": ("The Mills of Clondalkin, Ask About Ireland (South Dublin Libraries)", "https://askaboutireland.ie/reading-room/history-heritage/built-heritage-1700-today/the-mills-of-south-dublin/the-mills-of-clondalkin"),
 "corkagh": ("Oil and gunpowder mills, Corkagh, Ask About Ireland", "https://askaboutireland.ie/reading-room/history-heritage/big-houses-of-ireland/corkagh-house-and-estate-/oil-gunpowder-mills-corka/"),
 "mcgill1": ("Monica McGill, ‘The Camac played a central part from early Celtic Christian times’, The Echo", "https://www.echo.ie/?p=153048"),
 "mcgill2": ("Monica McGill on the Camac and its floods, The Echo", "https://www.echo.ie/?p=174188"),
 "inq_fas": ("Planned flood defences along the Camac in Bluebell, Inchicore and Kilmainham, Dublin Inquirer (April 2024)", "https://www.dublininquirer.com/planned-flood-defences-would-protect-homes-and-businesses-along-the-camac-in-bluebell-inchicore-and-kilmainham/"),
 "inq_stories": ("In Inchicore, sharing stories of the Camac river, Dublin Inquirer", "https://www.dublininquirer.com/in-inchicore-sharing-stories-of-the-camac-river/"),
 "niah_mill": ("Kilmainham Mill, National Inventory of Architectural Heritage, reg. 50080060", "https://www.buildingsofireland.ie/buildings-search/building/50080060/kilmainham-mill-dublin-city"),
 "niah_gold": ("Golden Bridge, Emmet Road, National Inventory of Architectural Heritage, reg. 50080383", "https://buildingsofireland.ie/buildings-search/building/50080383/golden-bridge-emmet-road-inchicore-dublin-8-dublin"),
 "wiki_mill": ("Kilmainham Mills, Wikipedia", "https://en.wikipedia.org/wiki/Kilmainham_Mills"),
 "wiki_kil": ("Kilmainham, Wikipedia", "https://en.wikipedia.org/wiki/Kilmainham"),
 "bluebell": ("History, Bluebell Waterways", "https://bluebellwaterways.ie/history/"),
 "lansdowne": ("Lansdowne Valley Park, Wikipedia", "https://en.wikipedia.org/wiki/Lansdowne_Valley_Park"),
 "grattan": ("Grattan Crescent Park, Wikipedia", "https://en.wikipedia.org/wiki/Grattan_Crescent_Park"),
 "wiki_inch": ("Inchicore, Wikipedia", "https://en.wikipedia.org/wiki/Inchicore"),
 "tower": ("Clondalkin Round Tower, Wikipedia", "https://en.wikipedia.org/wiki/Clondalkin_Round_Tower"),
 "ardagh": ("‘Ardagh calls on government to speed up Camac flood alleviation scheme’, Dublin People (December 2025)", "https://dublinpeople.com/news/southside/articles/2025/12/10/aradagh-flood-scheme"),
 "camacfas": ("River Camac Flood Alleviation Scheme (South Dublin County Council and Dublin City Council)", "https://camacfas.ie/"),
}
def src(*keys):
    return "Source: " + "; ".join(SOURCES[k][0] for k in keys) + "."

# ---- the 12 walk stops, source to Liffey.
# Pins sit on the river line nearest the place (OpenStreetMap, 27 Dec 2026); Kilmateed is approximate
# (no named feature in OSM), pinned where the river passes under the N7.
STOPS = [
 dict(slug="mount-seskin", name="Mount Seskin and the Slade of Saggart", place="Brittas", lat=53.2492, lon=-6.42439,
  teaser="The Camac rises on the slopes of Mount Seskin and runs down past the Brittas ponds into the wooded Slade of Saggart.",
  brief="The source of the Camac, and the ponds that mill owners built to keep its water flowing in summer.",
  sections=[
   ("The source", [
    "The Camac rises on Mount Seskin, also called Knockannavea, in the foothills of the Dublin Mountains north-east of Brittas. From there it runs north and west, picking up small streams, towards Brittas and the head of the Slade of Saggart. " + src("wiki"),
   ]),
   ("The Brittas ponds", [
    "In 1836 John McDonnell, owner of the paper mills at Saggart, and the other mill owners on the river dammed the Camac at Aughfarrell and sent part of its water into an artificial channel, the Slade Mór. In 1847 McDonnell bought the lands at Brittas and flooded them to make a lake. The ponds held a reserve of water for dry summers and raised the pressure for the mills downstream, at Saggart about 4 km away and as far down as Clondalkin. " + src("brittas"),
    "The ponds have been fished since at least 1881, when the Brittas Ponds Fly-Fishing Club was founded. " + src("brittas"),
   ]),
   ("The Slade", [
    "Below Brittas the river runs through the Slade of Saggart, a steep wooded valley. The county development plan names the Slade for its ecological interest, and a planned heritage trail would link Rathcoole and Brittas through it. " + src("brittas"),
   ]),
  ],
  flag="The Slade is often described as a glacial meltwater channel. That still needs a geological source. Exact source point on Mount Seskin taken from OpenStreetMap."),
 dict(slug="saggart", name="Saggart and the Swift Brook mill", place="Saggart and Kingswood", lat=53.27851, lon=-6.45197,
  teaser="For two hundred years the Camac turned the wheels of the Swift Brook paper mill at Saggart, which made paper for banknotes and stamps.",
  brief="A paper mill that worked from the mid-1700s until 1971.",
  sections=[
   ("Swift Brook paper mill", [
    "The Swift Brook mill at Saggart was set up in the middle of the 18th century and worked for more than two hundred years. It made high-quality paper, including paper for banknotes and stamps. It is shown on John Taylor’s map of 1816. " + src("swift"),
    "The Brittas ponds upstream were built to keep the mill supplied. The Saggart mills ran from about 1760 until they closed in 1971. " + src("brittas"),
    "Kit Brady, who started at the mill in 1947 and was a machine man there for eleven years, remembered its closing in 1971. " + src("swift"),
   ]),
   ("Down to Kingswood", [
    "From Saggart the river turns north-east, under the Naas Road (N7) near Kingswood, towards Kilmateed and Corkagh. The Camac flood scheme has looked at holding back flood water at the Saggart lakes. " + src("wiki", "inq_fas"),
   ]),
  ],
  flag="Who founded the mill and when the McDonnells took it over are not yet confirmed. South Dublin Libraries’ Swiftbrook book is the next source to read."),
 dict(slug="kilmateed", name="Kilmateed", place="Kilmateed, near the Naas Road", lat=53.30527, lon=-6.42275,
  teaser="Below the Naas Road the Camac fed a string of gunpowder mills and mill ponds, whose remains still survive at Kilmateed.",
  brief="Gunpowder country: four mill remains and two mill ponds.",
  sections=[
   ("The powder mills", [
    "Gunpowder was made along the Camac near Clondalkin from 1716 until the end of the Napoleonic Wars in 1815. The remains of four gunpowder mills and two mill ponds survive at Kilmateed, and there may have been about nine powder mills in the area in all. " + src("clonmills"),
    "Nicholas Grueber ran mills here from 1716 to 1733, when an explosion stopped production for a while. The Arabin family were making powder in the 1790s. " + src("clonmills"),
    "Monica McGill writes that Clondalkin gunpowder was used by British forces in the American War of Independence (1775 to 1783). " + src("mcgill1"),
   ]),
  ],
  flag="The pin is approximate: the mill sites at Kilmateed are not marked on OpenStreetMap. A walk with photos would fix the place."),
 dict(slug="corkagh", name="Corkagh Park", place="Clondalkin", lat=53.3115, lon=-6.41955,
  teaser="Corkagh Park was once an estate with gunpowder, oil and corn mills on the Camac. Its ponds are now part of the plan to hold back flood water.",
  brief="An old estate with mills, now a public park and a place to store flood water.",
  sections=[
   ("Mills on the estate", [
    "A small corn mill at Fairview, on the Corkagh estate, ground local grain. It was already recorded as ruinous in 1663. An oil mill making linseed oil is listed in Griffith’s Valuation in the 1850s, held by Peter McNally and Joseph Henry. By the Ordnance Survey plan of 1870 both are marked ‘Old’. " + src("clonmills"),
    "Another gunpowder mill and mill pond lie at the southern edge of the park, beside Kilmateed. " + src("corkagh"),
   ]),
   ("Ponds and floods", [
    "Man-made ponds in the park were built to hold flood water, but they are no longer thought big enough. " + src("mcgill2"),
    "The first option in the Camac flood scheme adds three flood storage areas in Corkagh Park. " + src("inq_fas"),
   ]),
  ]),
 dict(slug="clondalkin", name="Clondalkin village", place="Clondalkin", lat=53.32343, lon=-6.39484,
  teaser="Clondalkin grew up beside the Camac around a monastery founded before 630. Later the river powered its paper mill until 1987.",
  brief="An early Christian monastery, nine mills, and a paper mill that coloured the river.",
  sections=[
   ("The monastery", [
    "St Crónán Mochua founded a monastery near the Camac at Clondalkin before he died in 630. Its round tower, built in the late 8th or early 9th century and 25.6 m tall, still stands in the village and is a national monument. " + src("tower") + " Monica McGill writes that the river mattered to the place even before Christianity, for water, building stone and watering crops. " + src("mcgill1", "mcgill2"),
    "The name Camac is usually linked to the Irish word cam, meaning bent or crooked; McGill gives it as ‘wandering’. " + src("mcgill1"),
   ]),
   ("Nine mills", [
    "From about the 1600s the Camac turned mill wheels at Clondalkin, and the village once had nine mills, making gunpowder, flour, oil and animal feed. Mill races, ponds and sluice gates served mills at the Old Nangor Road, Corkagh and Mill Lane. " + src("mcgill1", "mcgill2"),
    "William Caldbeck had a powder mill on the Camac near where the Mill Shopping Centre stands now. " + src("clonmills"),
   ]),
   ("The paper mill", [
    "Thomas Seery and Son set up the Clondalkin paper mill in the early 19th century on a site leased from William Caldbeck. The Becker company bought it in 1913. It did well in the First World War, closed in 1922, reopened in 1936 and finally closed in 1987. The Mill Shopping Centre is on the site. " + src("clonmills", "mcgill1"),
    "Tommy Keogh, who worked at the mill for over 25 years, remembered that the colour of the river showed which paper was being made that week. " + src("inq_stories"),
   ]),
  ],
  ),
 dict(slug="bluebell", name="Bluebell and Robinhood", place="Bluebell", lat=53.32937, lon=-6.34593,
  teaser="Between Clondalkin and the city the Camac runs past an old graveyard, industrial estates and the homes of Bluebell, where new flood walls are planned.",
  brief="A medieval graveyard, factories, and the planned flood walls.",
  sections=[
   ("Bluebell’s old church", [
    "Bluebell’s old graveyard and church ruins are mentioned as early as 1254, when the area was probably part of the Barnewalls’ Drimnagh Castle estate. Church of Ireland burials went on there from 1742 to 2001, and in 1905 the graveyard was extended north as far as the Camac. " + src("bluebell"),
    "Until the 1950s Bluebell was mostly market gardens and farms. After the war Dublin Corporation built housing here, and from the 1960s industrial estates grew up around the old graveyard. " + src("bluebell"),
   ]),
   ("Industry", [
    "Factories here included Lambs, Roadstone, Nugget, McInerneys, Fiat and Volkswagen. " + src("bluebell"),
    "Further down from the paper mill, the Nugget shoe polish factory on the Long Mile Road also let its waste into the river. " + src("mcgill1", "mcgill2"),
   ]),
   ("Flood walls", [
    "The second option in the Camac flood scheme adds flood walls at Labre Park and Bluebell Avenue to the storage areas upstream. " + src("inq_fas"),
   ]),
  ],
  flag="Robinhood and its mill sites still need a source. Local memories of the river here would help."),
 dict(slug="drimnagh", name="Lansdowne Valley, Drimnagh", place="Drimnagh", lat=53.33147, lon=-6.32879,
  teaser="In Drimnagh the Camac runs through Lansdowne Valley Park, where the flood scheme would build two low dams.",
  brief="A river valley park, chosen to hold back flood water.",
  sections=[
   ("Lansdowne Valley Park", [
    "Lansdowne Valley Park is a linear park of about 7 hectares that follows the Camac through Drimnagh. It is part of the Green Loop trail and has a pitch and putt course. " + src("lansdowne"),
    "From here the river runs north-east into Inchicore. " + src("wiki_inch"),
    "Under the flood scheme’s first option, two dams about 30 m wide and 4 m high would be built in the park to hold back flood water. " + src("inq_fas"),
   ]),
  ],
  flag="When the park was laid out, and how the valley looked before housing, still need a source."),
 dict(slug="inchicore", name="Inchicore and Goldenbridge", place="Inchicore", lat=53.33657, lon=-6.32467,
  teaser="At Inchicore the Camac passes under the Grand Canal and the railway works, then under the old Golden Bridge on Emmet Road.",
  brief="A river tunnelled under a canal, and the bridge that named Goldenbridge.",
  sections=[
   ("Under the canal and the railway", [
    "At Inchicore the Camac is taken under the Grand Canal in a tunnel. Much of the river here runs in culverts under roads and railways. " + src("wiki", "inq_stories"),
    "The Great Southern and Western Railway built its works at Inchicore in 1846, and many local men worked there. " + src("wiki_inch", "inq_stories"),
    "The name Inchicore comes from Inse Chór or Inse Chaoire; some say it means sheep island, where sheep were watered before market. " + src("wiki_inch"),
   ]),
   ("The Golden Bridge", [
    "The Golden Bridge carries Emmet Road over the Camac. It is a single stone arch built about 1760, widened to the north in the 20th century. It is on John Rocque’s map of 1773, gave access from the west to Richmond Barracks, and gave its name to the Goldenbridge townlands. " + src("niah_gold"),
    "Seosamh Ó Broin believes one side of the bridge is still original and has suggested a plaque. The flood scheme may lower the high wall on Emmet Road at Goldenbridge. " + src("inq_stories", "inq_fas"),
   ]),
  ],
  ),
 dict(slug="richmond-park", name="Richmond Park and Grattan Crescent", place="Inchicore", lat=53.34132, lon=-6.31733,
  teaser="The Camac runs beside Richmond Park, home of St Patrick’s Athletic, and past a small park that was once the mill pond for Kilmainham Mill.",
  brief="A football ground and an old mill pond.",
  sections=[
   ("Richmond Park", [
    "St Patrick’s Athletic, founded in 1929, have played in Inchicore since 1930, at Richmond Park beside the river. Richmond Barracks nearby was built in 1810. The ground is one of the places the flood scheme would protect. " + src("wiki_inch", "inq_fas"),
   ]),
   ("Grattan Crescent Park", [
    "Grattan Crescent Park, a small council park on the Camac, was once a mill pond. An early 20th-century Ordnance Survey map shows a mill race carrying its water down to Kilmainham Mill. It is named after Henry Grattan (1746 to 1820), and since 2013 it has had allotments. " + src("grattan"),
   ]),
  ],
  flag="A 1900s Ordnance Survey map of the mill pond and race would be a good picture here (Dublin City Library and Archive)."),
 dict(slug="kilmainham-mill", name="Kilmainham Mill", place="Kilmainham", lat=53.34136, lon=-6.30658,
  teaser="The last of the Camac’s working mills: a flour mill, then a textile mill, that stopped in 2000 and is now owned by Dublin City Council.",
  brief="A mill built around 1800 to 1820 that worked until 2000.",
  sections=[
   ("Flour", [
    "Dublin City Council dates the mill to about 1800. The National Inventory of Architectural Heritage puts it at about 1820, because it is not on maps of 1816. It passed in 1822 to Patrick Dowling, a chandler, who is listed as a flour merchant in 1836. " + src("niah_mill"),
    "William Brophy bought it in 1867 and put in a 30 horsepower steam engine in 1868; the chimney was probably built for it. In the late 1880s he rerouted the head race to a new water wheel at the south end, with a cast-iron aqueduct and cast-iron columns stamped ‘M Byrne Dublin 1886’. " + src("niah_mill"),
   ]),
   ("Cloth", [
    "C. H. Bates and Company, Yorkshire textile makers, bought the mill in 1903. In 1973 Norrin Kennedy and John O’Loughlin Kennedy took it over as The Weavers Shed, a woollen mill that did every stage of making cloth. Production stopped in 2000. " + src("niah_mill", "wiki_mill"),
   ]),
   ("Saving the mill", [
    "Plans to turn it into apartments in the 2000s were opposed and never started. After a long campaign by the Save Kilmainham Mill group, Dublin City Council bought the mill in 2018 to restore it for heritage use, and essential repairs were done by 2023. The mill race and surviving machinery are described as technically significant. " + src("wiki_mill", "niah_mill"),
   ]),
  ],
  flag="Dublin City Council (about 1800) and the National Inventory (about 1820) differ on the date. Both are given."),
 dict(slug="kilmainham", name="Kilmainham", place="Kilmainham", lat=53.34226, lon=-6.29676,
  teaser="Kilmainham grew where the Camac meets the Liffey: an early monastery, Viking graves, the Knights Hospitaller, the Royal Hospital and the Gaol.",
  brief="Fourteen hundred years of history on the ridge above the river.",
  sections=[
   ("Church of St Maighneann", [
    "Kilmainham, in Irish Cill Mhaighneann, is named for St Maighneann’s church. The monastery was there by 606, on the ridge where the Liffey and the Camac meet. Dozens of 9th-century Viking burials with grave goods have been found at the monastery site and at Islandbridge nearby. " + src("wiki_kil"),
   ]),
   ("Knights and soldiers", [
    "In the 12th century the lands along the Liffey were granted to the Knights Hospitaller. The Royal Hospital, now the Irish Museum of Modern Art, was later built on the site of their priory. Kilmainham Gaol, where the leaders of the 1916 Rising were executed, is nearby. " + src("wiki_kil"),
    "New Kilmainham was a township of its own, run by commissioners from 1867, until it was joined to the city in 1900. " + src("wiki_kil"),
   ]),
   ("Bow Bridge", [
    "Below the mill the river passes under Bow Bridge on its way to Heuston. Much of it here is culverted. " + src("wiki_inch"),
   ]),
   ("Floods in 2011", [
    "In October 2011 the Camac burst its banks and flooded the streets between the river and Old Kilmainham, including Lady’s Lane, Kearn’s Place and Shannon Terrace. Some people nearly lost their lives. " + src("inq_fas"),
   ]),
  ],
  flag="Bow Bridge, which carries Bow Lane over the river, still needs a history."),
 dict(slug="heuston", name="Heuston and the Liffey", place="Heuston", lat=53.347, lon=-6.29261,
  teaser="The Camac’s last stretch runs in a culvert under Heuston Station into the Liffey.",
  brief="Under the station and into the Liffey.",
  sections=[
   ("Under the station", [
    "When the railway terminus at Kingsbridge, now Heuston, was built in 1846, the Camac was put in a culvert under it. It joins the Liffey just beside the station. " + src("wiki", "mcgill2"),
    "The river is about 55 km long if its tributaries are counted. Two thirds of it is in South Dublin and the rest in the city. " + src("inq_fas"),
   ]),
  ],
  flag="A photo of the outfall on the Liffey wall would help here."),
]
for _i, _s in enumerate(STOPS):
    _s["n"] = _i + 1
    _s.setdefault("images", [])

# ---- home: introduction and the walk
_list = "".join(f'<li><a href="{s["slug"]}.html"><strong>{esc(s["name"])}</strong></a> {esc(s["brief"])}</li>' for s in STOPS)
HOME = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>The River Camac</h1>
<p class="dek">The Camac rises on Mount Seskin near Brittas and flows through Saggart, Clondalkin, Inchicore and Kilmainham to the Liffey beside Heuston Station.</p></header>
<p>For three hundred years the Camac was one of Dublin’s hardest-working rivers. It turned the wheels of paper mills, gunpowder mills, flour mills and woollen mills from Saggart to Kilmainham. Today much of it runs through parks, and parts of it run underground.</p>
<p><a href="map.html">See the river on the map</a>, read the <a href="history.html">short history</a> or the <a href="floods.html">floods page</a>.</p>
<h2>A walk down the river</h2>
<p>Twelve stops, from the source to the Liffey.</p>
<ol class="stoplist">{_list}</ol>
<p class="note">This section is a draft. It is hidden from search engines and not linked from the rest of the site. Every fact is from a published source, listed on the <a href="sources.html">sources page</a>.</p>
<p><a href="../index.html">Back to the River Poddle</a></p>
</div>'''

# ---- history: a short timeline from the stop pages
TIMELINE = [
 ("Before 606", "A monastery is founded at Kilmainham, on the ridge where the Camac meets the Liffey.", "kilmainham"),
 ("Before 630", "St Crónán Mochua founds a monastery beside the Camac at Clondalkin.", "clondalkin"),
 ("800s", "Viking burials at Kilmainham and Islandbridge.", "kilmainham"),
 ("1100s", "Lands at Kilmainham granted to the Knights Hospitaller.", "kilmainham"),
 ("1663", "The corn mill at Fairview, Corkagh, is recorded as ruinous.", "corkagh"),
 ("1716 to 1815", "Gunpowder is made along the Camac near Clondalkin.", "kilmateed"),
 ("1733", "An explosion stops powder making for a time.", "kilmateed"),
 ("Mid-1700s", "The Swift Brook paper mill starts at Saggart.", "saggart"),
 ("About 1760", "The Golden Bridge is built.", "inchicore"),
 ("About 1800 to 1820", "Kilmainham Mill is built as a flour mill.", "kilmainham-mill"),
 ("Early 1800s", "Thomas Seery and Son set up the Clondalkin paper mill.", "clondalkin"),
 ("1836", "The mill owners dam the river at Aughfarrell for the Brittas ponds.", "mount-seskin"),
 ("1846", "The Camac is culverted under the new terminus at Kingsbridge (Heuston).", "heuston"),
 ("1847", "John McDonnell floods the lands at Brittas to make a lake.", "mount-seskin"),
 ("1903", "Yorkshire textile makers buy Kilmainham Mill.", "kilmainham-mill"),
 ("1971", "The Saggart paper mill closes.", "saggart"),
 ("1987", "The Clondalkin paper mill closes for good.", "clondalkin"),
 ("2000", "Kilmainham Mill, the last working mill on the river, stops.", "kilmainham-mill"),
 ("2011", "Floods in Kilmainham.", "floods"),
 ("2018", "Dublin City Council buys Kilmainham Mill.", "kilmainham-mill"),
]
_rows = "".join(f'<tr><th scope="row">{esc(d)}</th><td>{esc(t)} <a href="{s}.html">More</a></td></tr>' for d, t, s in TIMELINE)
HISTORY = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>A short history of the Camac</h1>
<p class="dek">Monasteries, mills and floods, from the 600s to today.</p></header>
<p>The Camac was a river for working. Its fall from the hills to the Liffey, steady through the year once the Brittas ponds were built, made it ideal for mills. At least nine worked around Clondalkin alone, making gunpowder, paper, flour, linseed oil and animal feed, and the paper mills at Saggart and Clondalkin lasted into living memory.</p>
<p>The mills brought pollution too: people remember the river running the colour of the week’s paper, and waste from a shoe polish factory further down. As the city grew over the river, long stretches were put into culverts under roads, railways and Heuston Station.</p>
<table class="timeline"><caption>Timeline</caption><tbody>{_rows}</tbody></table>
<p class="note">From the sources on the <a href="sources.html">sources page</a>. Dates for the earliest events are as the sources give them.</p>
</div>'''

# ---- floods
FLOODS_LIST = [
 ("1932", "Some houses in Clondalkin flooded.", "mcgill2"),
 ("1982", "Severe flooding across Dublin after hours of heavy rain, Clondalkin included.", "mcgill2"),
 ("October 2011", "The Camac burst its banks in Kilmainham, flooding Lady’s Lane, Kearn’s Place and Shannon Terrace.", "inq_fas"),
 ("2021", "Flooding in the Clondalkin area.", "mcgill1"),
]
_fl = "".join(f'<li><strong>{esc(d)}</strong> {esc(t)} <span class="note">({esc(SOURCES[k][0])})</span></li>' for d, t, k in FLOODS_LIST)
FLOODS = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>Floods on the Camac</h1>
<p class="dek">A fast river squeezed into pipes and culverts, and the scheme to protect nearly a thousand homes.</p></header>
<h2>Why it floods</h2>
<p>The Camac falls quickly from the hills, and in many places it has been forced into pipes and culverts that are too small, and under bridges whose headroom was lowered. In heavy rain debris catches in these narrow openings and the water backs up. ({esc(src("mcgill2"))})</p>
<h2>Known floods</h2>
<ul>{_fl}</ul>
<h2>The flood scheme</h2>
<p>South Dublin County Council and Dublin City Council are working on a flood scheme for the whole river, from Mount Seskin to the Liffey. In April 2024 the council’s engineers said a 1 in 100 year flood would put 841 homes and 141 other buildings at risk today, and 1,352 homes and 200 other buildings if rainfall rises by a fifth by 2100. ({esc(src("inq_fas"))})</p>
<p>The options shown then were: flood storage in Corkagh Park and Yellow Meadows and two dams in Lansdowne Valley Park; the same with flood walls at Labre Park, Bluebell Avenue, Turvey Park and Old Kilmainham; or storage at the Saggart lakes with walls at Ballymount, Gallanstown and Goldenbridge. The councils hoped to apply for planning in 2025. ({esc(src("inq_fas"))})</p>
<p>By December 2025 the scheme was delayed by problems with the hydraulic model and was still being designed, with no start date. It was then costed at €50 million, to protect about 413 properties. ({esc(src("ardagh"))})</p>
<p><a href="https://camacfas.ie/">The scheme’s own website</a> has the latest news.</p>
<aside class="flag"><strong>To check</strong> The 2024 risk figures (841 homes) and the 2025 figure (413 properties) count different things; camacfas.ie may explain. Hurricane Charlie (August 1986) flooded much of south Dublin; whether it hit the Camac still needs a source.</aside>
</div>'''

# ---- sources
_src = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in SOURCES.values())
SOURCES_PAGE = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>Sources for the Camac pages</h1>
<p class="dek">Where the facts on these pages come from.</p></header>
<ul>{_src}</ul>
<h2>Still to read</h2>
<ul><li>Clair L. Sweeney, <em>The Rivers of Dublin</em> (1991), the Camac chapter.</li>
<li>Joe Doyle’s history of the Camac, and Hoare (1976), as cited by Wikipedia.</li>
<li>South Dublin Libraries’ local studies collection: the Swiftbrook and Clondalkin paper mill histories.</li>
<li>Dublin City Library and Archive: Kilmainham Township minutes (1868 to 1900), sewer and culvert maps for Kilmainham, Inchicore and Heuston, and reports on the Camac floods.</li>
<li>Dublin City Council’s Kilmainham Mill conservation plan (2002).</li></ul>
</div>'''

# ---- map: the same map code as the Poddle map (map.js), with the river line and the 12 stops.
# river.json: OpenStreetMap ways named "Camac" (fetched 27 Dec 2026), plus the unnamed stream that links the
# Mount Seskin headwater to them near Brittas, joined source to mouth and simplified to about 4 m; t=1 where OSM marks it as a tunnel or culvert of 60 m or more.
RIVER_LINE = json.load(open(os.path.join(RIVER_DIR, "river.json"), encoding="utf-8"))
STOPS_JS = [dict(n=s["n"], slug=s["slug"], name=s["name"], place=s["place"], teaser=s["brief"], lat=s["lat"], lon=s["lon"]) for s in STOPS]
MAPDATA = json.dumps(dict(river=RIVER_LINE, riverName="The Camac", trimPanel=True, fitRiver=True, stops=STOPS_JS, mills=[], works=[], gauges=[]), ensure_ascii=False)
MAP = ('<div class="wrap page"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>The Camac on today’s map</h1>'
 '<p class="dek">The river from Mount Seskin to the Liffey at Heuston, with the twelve walk stops. Solid where it runs open, dotted where it goes underground.</p></header>'
 '<div class="map-shell"><div id="map" role="region" aria-label="Map of the River Camac"></div>'
 '<div id="layers" class="map-panel" aria-label="Choose what to show on the map"></div></div>'
 '<details class="map-notes note" id="map-notes"><summary>How the line was drawn</summary>'
 '<p>River line © OpenStreetMap contributors. From its source on Mount Seskin the line follows the stream that OpenStreetMap names Camac, then an unnamed stretch past the ponds near Brittas where the named river begins. Short culverts under roads are drawn as open river. The Kilmateed pin is approximate.</p>'
 '</details>'
 '<noscript><p>The map needs JavaScript.</p></noscript></div>'
 '<link rel="stylesheet" href="vendor/leaflet.css">'
 '<script src="vendor/leaflet.js"></script>'
 '<script>const DATA = ' + MAPDATA + ';</script>'
 '<script src="mapsafe.js?v=' + ASSET_V + '"></script><script src="flow.js?v=' + ASSET_V + '"></script><script src="map.js?v=' + ASSET_V + '"></script>')

PAGES = [
 ("index", "The River Camac, Dublin (draft)", "Draft of a poddle.ie section on the River Camac, from Mount Seskin to the Liffey at Heuston.", HOME),
 ("map", "Map of the River Camac (draft)", "Draft map of the River Camac, from the hills above Saggart to the Liffey at Heuston.", MAP),
 ("history", "A short history of the River Camac (draft)", "Monasteries, mills and floods on the River Camac, from the 600s to today.", HISTORY),
 ("floods", "Floods on the River Camac (draft)", "Known floods on the River Camac and the flood scheme for the river.", FLOODS),
 ("sources", "Sources for the Camac pages (draft)", "Where the facts on the Camac pages of poddle.ie come from.", SOURCES_PAGE),
]
for _i, _s in enumerate(STOPS):
    _prev = (STOPS[_i - 1]["slug"], STOPS[_i - 1]["name"]) if _i else None
    _next = (STOPS[_i + 1]["slug"], STOPS[_i + 1]["name"]) if _i + 1 < len(STOPS) else None
    _body = article(_s, f'Stop {_s["n"]} of {len(STOPS)} · {esc(_s["place"])} · Draft', _prev, _next, ("index.html", "The Camac"), top_nav=True)
    PAGES.append((_s["slug"], f'{_s["name"]} · River Camac (draft)', _s["teaser"], _body))
