# The River Camac: pages for build_rivers.py (Dec 2026). DRAFT, hidden (see config.py).
# PAGES: (slug, title, description, body HTML). Links are written as if the page sat at
# the top level: "index.html" is this river's home, "resources.html" the shared Resources page.
#
# First full draft, 27-28 Dec 2026, written from published sources only (listed in SOURCES
# below and on sources.html). No pictures yet: Mark's own photos to come. Anything thin or
# unconfirmed is hedged in the text; open questions live in ACTION-LOG.md (Mark, 1 Jan 2027).

# ---- sources (key -> (title, url)); cited in the text with src(), shown as numbered footnotes
# (see footnotes() at the end of this file), and listed on sources.html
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
 "ifi2017": ("Fish stock survey of the Camac, 2017, Inland Fisheries Ireland", "https://www.fisheriesireland.ie/sites/default/files/2019-03/ERBD_Camac_2017.pdf"),
 "crayfish": ("Outbreak of plague affecting crayfish confirmed at River Camac, South Dublin County Council (June 2026)", "https://sdcc.ie/en/news/outbreak-of-plague-affecting-crayfish-confirmed-at-river-camac.html"),
 "ripples_film": ("Anne Cleary and Denis Connolly (School of Looking), Ripples on the Camac, film, about 15 minutes (2026), on Vimeo", "https://vimeo.com/1229483549"),
 "sol_camac": ("School of Looking, Catchments: the River Camac (project page, 2026)", "https://www.schooloflooking.org/CATCHMENTS/Camac.html"),
 "ccc_film": ("Clondalkin Camera Club, The River Camac, film, about 6 minutes (2025), on YouTube", "https://www.youtube.com/watch?v=6tGN8wOPD8c"),
 "cleancoasts": ("Clean Coasts, Instagram post on the Friends of the Camac film evening (24 November 2026)", "https://www.instagram.com/p/DgH59iXF6Jd/"),
 "anglers_event": ("Remembering the Clondalkin Anglers Association, film evening, South Dublin County Council (August 2026)", "https://www.sdcc.ie/en/events/popular-events/remembering-the-clondalkin-anglers-association.html"),
 "arcade_mill": ("Arcade Film for Dublin City Council Culture Company, Industry by the River: Kilmainham Mills Dublin, documentary of about 25 minutes", "https://arcadefilm.com/work/documentary/kilmainham"),
 "dfh_mill": ("Dublin Festival of History: Kilmainham Mill film screening (2 October 2025)", "https://dublinfestivalofhistory.ie/event/dublin-festival-of-history-kilmainham-mill-film-screening/"),
 "tcb_mill": ("Three Castles Burning (Donal Fallon), Instagram post on the Kilmainham Mills film (15 September 2026)", "https://www.instagram.com/p/DdTnEKPorVe/"),
 "houlihan": ("Con Houlihan on Inchicore, Kilmainham and the Camac, as quoted by Three Castles Burning (Donal Fallon), Instagram (18 October 2025)", "https://www.instagram.com/p/DP9ljedDOB9/"),
 "tcb_con": ("Three Castles Burning (Donal Fallon), podcast: ‘The Press, The Pubs, The Camac: The Dublin of Con Houlihan’ (1 July 2021)", "https://threecastlesburning.libsyn.com/the-press-the-pubs-the-camac-the-dublin-of-con-houlihan"),
 "tcb_colossus": ("Three Castles Burning, ‘Castle Island Colossus: Remembering Con (With Roy Curtis and Brendan Conroy)’ (30 September 2025), on YouTube", "https://www.youtube.com/watch?v=EEM7QIxviS0"),
 "aai_corkagh_house": ("Corkagh House, Ask About Ireland (South Dublin Libraries): pre-1850 houses in South Dublin", "https://www.askaboutireland.ie/reading-room/history-heritage/architecture/pre-1850-houses-in-south-/clondalkin/corkagh-house/"),
 "aai_corkagh_people": ("People of Corkagh, Ask About Ireland (South Dublin Libraries)", "https://askaboutireland.ie/reading-room/history-heritage/big-houses-of-ireland/corkagh-house-and-estate-/people-of-corkagh/"),
 "archiseek_corkagh": ("Paul Clerkin, ‘1714 – Corkagh House, Clondalkin, Co. Dublin’, Archiseek", "https://www.archiseek.com/?p=565159"),
 "echo_corkagh": ("‘Rewind: Corkagh House and Gunpowder Mills’, The Echo", "https://www.echo.ie/?p=120179"),
 "wiki_corkagh": ("Corkagh Park, Wikipedia", "https://en.wikipedia.org/wiki/Corkagh_Park"),
 "porter1912": ("Porter’s Guide and Directory for North County Dublin (1912): Clondalkin", "https://www.dublin1850.com/porter1912/page07.html"),
 "sdl_wheel": ("‘Mill Wheel at Swiftbrook Paper Mills, 1896’, South Dublin Libraries (Source), from Kit Brady", "https://source.southdublinlibraries.ie/handle/10599/4109"),
 "nli_mason_wheel": ("T. H. Mason, ‘Ireland at work. Early industry, water wheel. Swiftbrook Mill, Saggart’ (c.1890–1910), National Library of Ireland", "https://catalogue.nli.ie/Record/vtls000543404"),
 "nli_mason_saggart": ("T. H. Mason, photographs of Saggart (Swiftbrook) Paper Mills: machine house, power house, cutting department (c.1890–1910), National Library of Ireland", "https://catalogue.nli.ie/Record/vtls000519447"),
 "nli_morgan_clond": ("Alexander Campbell Morgan, aerial photographs of Clondalkin Paper Mills (April and June 1956), National Library of Ireland", "https://catalogue.nli.ie/Record/vtls000737238"),
 "bfa_clond": ("Aerofilms, Clondalkin Paper Mills, 1933 (ten oblique aerial photographs), Britain from Above", "https://www.britainfromabove.org.uk/image/XPW042272"),
 "newsgroup_downshire": ("Downshire Bridge in the Slade of Saggart, Newsgroup (South Dublin local news)", "https://www.newsgroup.ie/?p=5450"),
 "fallon_pub": ("Donal Fallon, The Dublin Pub (New Island Books, 2025); extract in The Irish Times, 19 October 2025", "https://www.irishtimes.com/food/drink/2025/10/19/dublin-pubs-book-donal-fallon-con-houlihan-john-b-keane-palace-bar-grogans-flowing-tide/"),
 "ucd_exhib": ("Sophie von Maltzan, River Camac exhibition by UCD landscape architecture students, Small Changes, Inchicore (5 March to 5 April 2026), Instagram", "https://www.instagram.com/p/DVPGhh4DN-e/"),
 "ripples": ("Screening of the documentary film ‘Ripples on the Camac’, South Dublin County Council (November 2026)", "https://sdcc.ie/en/news/screen-premier-of-documentary-of-film-on-the-river-camac.html"),
 "ball": ("F. Elrington Ball, A History of the County Dublin, part 4 (1906): the parish of Clondalkin", "https://chaptersofdublin.ie/ball1-6/Ball4/ball4.11.htm"),
 "echo_swift": ("‘Rewind: Swiftbrook Paper Mills’, The Echo", "https://www.echo.ie/?p=119532"),
 "echo_oil": ("‘Residents determined to try and preserve Oilmills site’, The Echo", "https://www.echo.ie/?p=136268"),
 "lca": ("South Dublin County Development Plan 2022 to 2028, Appendix 9: Landscape Character Assessment", "https://www.sdcc.ie/en/devplan2022/adopted-plan/appendices/appendix-9-landscape-character-assessment.pdf"),
 "logainm_robin": ("Robinhood townland, logainm.ie (Placenames Database of Ireland)", "https://www.logainm.ie/en/17393"),
 "guinness2": ("Arthur Guinness II, Wikipedia", "https://en.wikipedia.org/wiki/Arthur_Guinness_II"),
 "hibernia": ("Hibernia Mills, Kilmainham, Grace’s Guide to British Industrial History (sale notice, 1852)", "https://www.gracesguide.co.uk/Hibernia_Mills"),
 "bowlane": ("Bow Lane West, Wikipedia", "https://en.wikipedia.org/wiki/Bow_Lane_West"),
 "thack": ("‘Small Stream, Mighty River: the Camac in Inchicore-Kilmainham’, walk with Francis Thackaberry, Culture Date with Dublin 8", "https://www.culturedatewithdublin8.ie/whats-on/small-stream-mighty-river-the-camac-in-inchicore-kilmainham"),
 "inq_lansdowne": ("‘In Drimnagh, a push to reopen a park that’s been locked up for years’, Dublin Inquirer (2024)", "https://www.dublininquirer.com/in-drimnagh-a-push-to-reopen-a-park-thats-been-locked-up-for-years/"),
 "drimcastle": ("Drimnagh Castle, Wikipedia", "https://en.wikipedia.org/wiki/Drimnagh_Castle"),
 "drimres": ("‘Ancient Lands’, Drimnagh Residents Association", "https://www.drimnaghresidents.ie/?p=389"),
 "panel_clondalkin": ("‘Clondalkin on the River Camac’, information panel in Clondalkin village", ""),
 "plaque_kearns": ("Plaque at Kearn’s Bridge, Kilmainham", ""),
 "plaque_mill": ("Plaque (2015) and painted window panels at Kilmainham Mill", ""),
 "plaque_hartnett": ("Dublin Tourism plaque to Michael Hartnett, Inchicore", ""),
 "niah_oil": ("Fairview Oil Mills, National Inventory of Architectural Heritage, reg. 11209010", "https://www.buildingsofireland.ie/buildings-search/building/11209010/fairview-oil-mills-cherrywood-crescent-fairview-clondalkin-dublin"),
 "ruins_oil": ("‘Old Oil Mill, Corkagh Park’, Ireland In Ruins (2025)", "https://irelandinruins.blogspot.com/2025/06/old-oil-mill-corkagh-park-co-dublin.html"),
 "echo_oilfund": ("‘Funds set aside towards preserving Oil Mills site’, The Echo", "https://www.echo.ie/funds-set-aside-towards-preserving-oil-mills-site/"),
 "otters": ("Study of Dublin’s waterways finds 200 signs of otters, The Echo", "https://www.echo.ie/?p=119981"),
 "sweeney": ("Clair L. Sweeney, The Rivers of Dublin, revised edition (Irish Academic Press, 2017)", ""),
 "camacfas": ("River Camac Flood Alleviation Scheme (South Dublin County Council and Dublin City Council)", "https://camacfas.ie/"),
 # added 31 Dec 2026
 "lewis_drim": ("Samuel Lewis, A Topographical Dictionary of Ireland (1837): Drimnagh, via A Vision of Britain through Time", "https://visionofbritain.org/descriptions/4013970"),
 "lewis_clon": ("Samuel Lewis, A Topographical Dictionary of Ireland (1837): Clondalkin, via A Vision of Britain through Time", "https://test.visionofbritain.org.uk/descriptions/4009950"),
 "lewis_kil": ("Samuel Lewis, A Topographical Dictionary of Ireland (1837): Kilmainham, via A Vision of Britain through Time", "https://test.visionofbritain.org.uk/place/29336"),
 "lewis_sag": ("Samuel Lewis, A Topographical Dictionary of Ireland (1837): Saggard or Tassaggard, via A Vision of Britain through Time", "https://test.visionofbritain.org.uk/descriptions/4034940"),
 "niah_holly": ("Hollybrook House, 55 Naas Road, National Inventory of Architectural Heritage, reg. 50080441", "https://www.buildingsofireland.ie/buildings-search/building/50080441/hollybrook-house-55-naas-road-bluebell-dublin-12-dublin"),
 "day_fruitfield": ("Stephen Day, ‘Fruitfield Jam Factory, Richhill’, History Armagh no. 19 (January 2024)", "http://www.history-armagh.org/dox/historyarmagh2024.pdf"),
 "boards_lambs": ("‘Fruitfield & Lambs’, memories of the factory posted on boards.ie", "https://www.boards.ie/discussion/2055671873/fruitfield-lambs"),
 "exc_drim": ("Eoin Sullivan, Drimnagh Castle, Drimnagh, excavation report 04E1673, excavations.ie", "https://excavations.ie/report/2006/Dublin/0015340/"),
 "echo_heritage": ("William O’Connor, ‘River heritage: a living thing with a past, present and future’, The Echo", "https://www.echo.ie/?p=111106"),
 # added 1 Jan 2027: local history sources
 "joyce20": ("Weston St John Joyce, The Neighbourhood of Dublin (1912; 3rd ed. 1921), ch. 20: Jobstown, Mount Seskin and the Tallaght Hills", "https://chaptersofdublin.ie/Neighbourhood/chapter20.html"),
 "joyce21": ("Weston St John Joyce, The Neighbourhood of Dublin (1912; 3rd ed. 1921), ch. 21: Ballymount, Clondalkin, the Corkagh Powder Mills", "https://chaptersofdublin.ie/Neighbourhood/chapter21.html"),
 "joyce22": ("Weston St John Joyce, The Neighbourhood of Dublin (1912; 3rd ed. 1921), ch. 22: Saggart, Rathcoole, Newcastle and Celbridge", "https://chaptersofdublin.ie/Neighbourhood/chapter22.html"),
 "joyce33": ("Weston St John Joyce, The Neighbourhood of Dublin (1912; 3rd ed. 1921), ch. 33: Kilmainham, Chapelizod, Palmerston, Lucan and Esker", "https://chaptersofdublin.ie/Neighbourhood/chapter33.html"),
 "brittas_hist": ("‘The History of Brittas’, Brittas Community website", "https://brittascommunity.com/history-of-brittas-community"),
 "ball_drim": ("F. Elrington Ball, A History of the County Dublin, part 4 (1906): the parish of Drimnagh", "https://chaptersofdublin.ie/ball1-6/Ball4/ball4.12.htm"),
 "corkagh_blog": ("‘Gunpowder mills’, Corkagh Snapshots blog (February 2009)", "https://corkagh.blogspot.com/2009/02/gunpowder-mills.html"),
 "niah_kilbr": ("Kilmainham Bridge, South Circular Road, National Inventory of Architectural Heritage, reg. 50080059", "https://www.buildingsofireland.ie/buildings-search/building/50080059/kilmainham-bridge-south-circular-road-kilmainham-dublin-8-dublin"),
 "exc_kearns": ("Claire Walsh, Kearn’s Place, Kilmainham, test excavation 03E0251 (2003), excavations.ie", "https://excavations.ie/?p=55629"),
 "ih_bow": ("Bow Bridge over the Cammock, site listing DU01222, IrishHistory.com (2026)", "https://irishhistory.com/?p=60638"),
 "mcnally_well": ("Frank McNally, ‘All Well and Good’, An Irish Diary, The Irish Times (14 May 2026)", "https://www.irishtimes.com/opinion/an-irish-diary/2026/05/14/all-well-and-good-frank-mcnally-on-the-holy-and-unholy-waters-of-kilmainham/"),
 "jackson1950": ("Val. Jackson, ‘The Glib Water and Colman’s Brook’, Dublin Historical Record, vol. 11 (1950), pp. 17 to 28 (Old Dublin Society)", "https://www.jstor.org/stable/30083932"),
 "obrennan1940": ("Lily M. O’Brennan, ‘Little Rivers of Dublin’, Dublin Historical Record, vol. 3, no. 1 (1940), pp. 19 to 25 (Old Dublin Society)", "https://www.jstor.org/stable/30083879"),
 "ehd_thack": ("‘The Camac in Inchicore-Kilmainham: Small Stream, Mighty River’, walk listing for Heritage Week 2025, European Heritage Days", "https://www.europeanheritagedays.com/fr/node/432408"),
 "thack_talk": ("‘Kilmainham-Inchicore: the routes and networks of Dublin’s south-western suburb’, talk by Francis Thackaberry, Richmond Barracks (August 2024)", "https://www.richmondbarracks.ie/news/kilmainham-inchicore-heritage-group-present-a-talk-for-national-heritage-week/"),
 "plan_4392": ("Planning file 4392/24, Goldenbridge Walk, Inchicore (Dublin City Council), and appeal ACP-323439-25 (An Coimisiún Pleanála, December 2026): Waterways Ireland letter of 9 May 2025, CS Consulting topographical survey and flood risk assessment (2024), Roger Goodwillie ecology screening (2024)", "https://www.pleanala.ie/en-ie/case/323439"),
 # added 1 Jan 2027 (evening): Old Dublin Society papers read on JSTOR, notes in project files jstor-camac/
 "barrow1985": ("G. Lennox Barrow, ‘The Knights Hospitaller of St. John of Jerusalem at Kilmainham’, Dublin Historical Record, vol. 38, no. 3 (1985), pp. 108 to 112 (Old Dublin Society)", "https://www.jstor.org/stable/30100662"),
 "odea1965": ("Laurence O’Dea, ‘The Hospitals of Kilmainham’, Dublin Historical Record, vol. 20, no. 3/4 (1965), pp. 82 to 99 (Old Dublin Society)", "https://www.jstor.org/stable/30083962"),
 "barrow1983": ("Lennox Barrow, ‘The Franchises of Dublin’, Dublin Historical Record, vol. 36, no. 2 (1983), pp. 68 to 80 (Old Dublin Society)", "https://www.jstor.org/stable/30100733"),
 "jacob1945": ("W. J. Jacob, ‘Grand Canal Bridges’, Dublin Historical Record, vol. 7, no. 4 (1945), pp. 153 to 154 (Old Dublin Society)", "https://www.jstor.org/stable/30082519"),
 "dhr1964": ("‘Old Rivers of Dublin’, editorial, Dublin Historical Record, vol. 19, no. 4 (1964), p. 103 (Old Dublin Society)", "https://www.jstor.org/stable/30083953"),
 "map_os1937": ("Ordnance Survey six-inch map, 1937 edition, on Dublin Historic Maps (courtesy OpenStreetMap Ireland and Brian Hollinshead)", "https://www.dublinhistoricmaps.ie/"),
 "map_dcla1908": ("Ordnance Survey 1:1056 city sheets XVIII.55 (1909) and XVIII.65 (1908), surveyed 1837, revised 1907, annotated by the Dublin Corporation Waterworks Department. Dublin City Library and Archive, WW/12/18 (photographed December 2026)", ""),
 "map_os1912": ("Ordnance Survey six-inch map of the city, 1912, on Dublin Historic Maps (courtesy Morrough Lacey)", "https://www.dublinhistoricmaps.ie/"),
 "map_rocque": ("John Rocque, An Actual Survey of the County of Dublin, 1760, on Dublin Historic Maps (courtesy Andrew Bonar-Law)", "https://www.dublinhistoricmaps.ie/"),
 "map_rocque1756": ("John Rocque, An Exact Survey of the City and Suburbs of Dublin, 1756, on Dublin Historic Maps (courtesy Andrew Bonar-Law)", "https://www.dublinhistoricmaps.ie/"),
 # added 1 Jan 2027: building Kingsbridge (Heuston) station
 "wiki_heuston": ("Heuston station, Wikipedia (dates from W. J. Jacob, ‘Kingsbridge Terminus’, Dublin Historical Record, vol. 6 no. 3, 1944, and the Registry of Deeds)", "https://en.wikipedia.org/wiki/Heuston_station"),
 "jacob1944": ("W. J. Jacob, ‘Kingsbridge Terminus’, Dublin Historical Record, vol. 6, no. 3 (1944), pp. 107 to 120 (Old Dublin Society)", "https://www.jstor.org/stable/30105471"),
 "dia_wood": ("Sancton Wood, Dictionary of Irish Architects 1720 to 1940 (Irish Architectural Archive)", "https://www.dia.ie/architects/view/5712/wood,+sancton+"),
 "ballyknockan": ("‘Ballyknockan granite and Dublin’s mid-nineteenth century railway stations’, Blessington heritage pages, Wicklow Heritage", "https://blessington.wicklowheritage.org/places/ballyknockan-granite-and-dublins-mid-nineteenth-century-railway-stations-draft"),
 "niah_heuston": ("Heuston Station train shed, St John’s Road West, National Inventory of Architectural Heritage, reg. 50080031", "https://www.buildingsofireland.ie/buildings-search/building/50080031/heuston-station-saint-johns-road-west-dublin-8-dublin"),
 "niah_quay": ("Quay wall at Heuston Station, National Inventory of Architectural Heritage, reg. 50080032, as quoted in ‘Architectural Heritage Designations within the Rail Corridor’, DART+ Programme heritage memo (January 2021)", "https://www.dartplus.ie/getattachment/e26f32cf-7def-4212-96e1-a41db6605ac5/Appendix-B-Heritage-Memo.pdf"),
 "courtney_parkgate": ("Lisa Courtney and Edmond O’Donovan, Archaeological Assessment Report: No. 42A Parkgate Street (former Hickey’s Fabric Factory), licence 19E0781 (March 2020), An Bord Pleanála case 310567", "https://www.pleanala.ie/publicaccess/EIAR-NIS/310567/EIAR/Volume%203/Appendix%2011.4-%20Archaeological%20Assessment%20Report.pdf"),
 "dart_fra": ("DART+ South West, Site Specific Flood Risk Assessment (Iarnród Éireann, An Bord Pleanála case 316119, 2023), section 5 (Heuston)", "https://www.pleanala.ie/publicaccess/EIAR-NIS/316119/7%20Flood%20Risk%20Assessment%20Report/Site%20Specific%20Flood%20Risk%20Assessment.pdf"),
 "map_taylor": ("John Taylor, Map of the Environs of Dublin, 1816, on Dublin Historic Maps (courtesy Andrew Bonar-Law)", "https://www.dublinhistoricmaps.ie/"),
}
def src(*keys):
    """A citation marker, turned into numbered footnotes for the page by footnotes() below."""
    for k in keys:
        assert k in SOURCES, k
    return "[[fn:" + ",".join(keys) + "]]"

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
    "The Slade is a deep valley cut into the rock, far bigger than the small river in it now. It was probably carved at the end of the last Ice Age by meltwater pouring off a melting ice cap on Slievethoul, the hill above it (the geologist P. G. Hoare, 1976). The county’s landscape study calls it a glaciated valley, with steep sides now covered in planted trees, and proposes it for protection with nearby Crooksling. " + src("wiki", "lca"),
    "The hummocks and low hills around Brittas are sands and gravels dropped at the edge of the ice. Under them, the hills here are old Ordovician and Silurian rocks; the flat land the Camac runs out onto lower down is limestone. " + src("lca"),
   ]),
  ]),
 dict(slug="saggart", name="Saggart and the Swift Brook mill", place="Saggart and Kingswood", lat=53.27851, lon=-6.45197,
  teaser="For two hundred years the Camac turned the wheels of the Swift Brook paper mill at Saggart, which made paper for banknotes and stamps.",
  brief="A paper mill that worked from the mid-1700s until 1971.",
  sections=[
   ("Swift Brook paper mill", [
    "The Swift Brook mill at Saggart was set up in the middle of the 18th century and worked for more than two hundred years. It made high-quality paper, including paper for banknotes and stamps. It is shown on John Taylor’s map of 1816. " + src("swift"),
    "The Brittas ponds upstream were built to keep the mill supplied. The Saggart mills ran from about 1760 until they closed in 1971. " + src("brittas"),
    "The Echo’s local history column says paper making began here around 1785, when John McDonnell bought an existing flour mill and turned it into a paper mill, and gives 1972 for the closing. The mill’s brands included Ancient Irish Vellum and Erin, and its paper went into stamps, envelopes, banknotes and government documents. " + src("echo_swift"),
    "Kit Brady, who started at the mill in 1947 and was a machine man there for eleven years, remembered its closing in 1971. " + src("swift"),
   ]),
   ("Down to Kingswood", [
    "From Saggart the river turns north-east, under the Naas Road (N7) near Kingswood, towards Kilmateed and Corkagh. The Camac flood scheme has looked at holding back flood water at the Saggart lakes. " + src("wiki", "inq_fas"),
   ]),
  ]),
 dict(slug="kilmateed", name="Kilmateed", place="Kilmateed, near the Naas Road", lat=53.30527, lon=-6.42275,
  teaser="Below the Naas Road the Camac fed a string of gunpowder mills and mill ponds, whose remains still survive at Kilmateed.",
  brief="Gunpowder country: four mill remains and two mill ponds.",
  sections=[
   ("The powder mills", [
    "Gunpowder was made along the Camac near Clondalkin from 1716 until the end of the Napoleonic Wars in 1815. The remains of four gunpowder mills and two mill ponds survive at Kilmateed, and there may have been about nine powder mills in the area in all. " + src("clonmills"),
    "Nicholas Grueber ran mills here from 1716 to 1733, when an explosion stopped production for a while. The Arabin family were making powder in the 1790s. " + src("clonmills"),
    "The local historian <a href=\"people.html#mcgill\">Monica McGill</a> writes that Clondalkin gunpowder was used by British forces in the American War of Independence (1775 to 1783). " + src("mcgill1"),
   ]),
  ]),
 dict(slug="corkagh", name="Corkagh Park", place="Clondalkin", lat=53.3115, lon=-6.41955,
  teaser="Corkagh Park was once an estate with gunpowder, oil and corn mills on the Camac. Its ponds are now part of the plan to hold back flood water.",
  brief="An old estate with mills, now a public park and a place to store flood water.",
  sections=[
   ("Mills on the estate", [
    "A small corn mill at Fairview, on the Corkagh estate, ground local grain. It was already recorded as ruinous in 1663. An oil mill making linseed oil is listed in Griffith’s Valuation in the 1850s, held by Peter McNally and Joseph Henry. By the Ordnance Survey plan of 1870 both are marked ‘Old’. " + src("clonmills"),
    "The oil mill building, known locally as the Oilmills, still stands near the Cherrywood entrance to the park. Besides linseed and rape oil it is said to have made bricks and linen. The Kavanagh family lived in the house from about 1954 until about 2004; it has stood empty since and is decaying. In the 1980s granite millstones were found on the site. A local group, the Friends of Clondalkin Oil Mills, wants it saved. " + src("echo_oil"),
    "The National Inventory of Architectural Heritage records the building as Fairview Oil Mills, a two-storey water mill of about 1875, built of coursed limestone with brick-dressed openings, with a ruined single-arch bridge to the south-west. Another account says it opened about 1850 under Joseph Henry and Peter McNally, made linseed oil with power from the Camac, and ran until 1890. " + src("niah_oil", "ruins_oil"),
    "Funding for further work at the site was to come from South Dublin County Council’s 2026 capital budget. " + src("echo_oilfund") + " In December 2026 the building stood behind a fence with scaffolding, protective sheeting and works under way (seen on a visit in December 2026).",
    "Another gunpowder mill and mill pond lie at the southern edge of the park, beside Kilmateed. " + src("corkagh"),
   ]),
   ("Ponds and floods", [
    "Man-made ponds in the park were built to hold flood water, but they are no longer thought big enough. " + src("mcgill2"),
    "Hurricane Charley in August 1986 damaged the old stone bridge by the Oilmills house; the council later built a narrower crossing further downstream. " + src("echo_oil"),
    "The first option in the Camac flood scheme adds three flood storage areas in Corkagh Park. " + src("inq_fas"),
   ]),
  ]),
 dict(slug="clondalkin", name="Clondalkin village", place="Clondalkin", lat=53.32343, lon=-6.39484,
  teaser="Clondalkin grew up beside the Camac around a monastery founded before 630. Later the river powered its paper mill until 1987.",
  brief="An early Christian monastery, nine mills, and a paper mill that coloured the river.",
  sections=[
   ("The monastery", [
    "St Crónán Mochua founded a monastery near the Camac at Clondalkin before he died in 630. Its round tower, built in the late 8th or early 9th century and 25.6 m tall, still stands in the village and is a national monument. " + src("tower") + " The local historian <a href=\"people.html#mcgill\">Monica McGill</a> writes that the river mattered to the place even before Christianity, for water, building stone and watering crops. " + src("mcgill1", "mcgill2"),
    "The name Camac is usually linked to the Irish word cam, meaning bent or crooked; McGill gives it as ‘wandering’. " + src("mcgill1"),
   ]),
   ("Vikings and Brian Boru", [
    "An information panel in the village says Clondalkin was plundered by Vikings around 833 and its monastery burned. The Vikings built a fort here, Dún Amlaíb, named after their king, which was burned around 865, and Brian Boru attacked Clondalkin on his way to the Battle of Clontarf in 1014. It gives the river’s name as from ‘Cam Uisce’, the crooked water, and dates the round tower to around 790, calling it the oldest surviving in Ireland. " + src("panel_clondalkin"),
   ]),
   ("Nine mills", [
    "From about the 1600s the Camac turned mill wheels at Clondalkin, and the village once had nine mills, making gunpowder, flour, oil and animal feed. Mill races, ponds and sluice gates served mills at the Old Nangor Road, Corkagh and Mill Lane. " + src("mcgill1", "mcgill2"),
    "William Caldbeck had a powder mill on the Camac near where the Mill Shopping Centre stands now. " + src("clonmills") + " Its foundation stone was laid in 1782 by the first Earl of Charlemont. In 1787 the mills blew up, killing two people, and by 1803 powder mills had been built near Clondalkin once more, when Colonel John Finlay asked the Government to protect them. " + src("ball"),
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
   ("Robinhood", [
    "Robinhood is an old townland in the civil parish of Drimnagh. The name is in the census of about 1659 and on Duncan’s map of County Dublin of 1821, long before the industrial estate that carries it now. " + src("logainm_robin"),
    "Two small streams join the Camac here from the south: the Robinhood Stream, also called the Coolfan River, and the Drimnagh Castle or Bluebell Stream. " + src("wiki"),
   ]),
   ("Industry", [
    "Factories here included Lambs, Roadstone, Nugget, McInerneys, Fiat and Volkswagen. " + src("bluebell"),
    "Further down from the paper mill, the Nugget shoe polish factory on the Long Mile Road also let its waste into the river. " + src("mcgill1", "mcgill2"),
   ]),
   ("Flood walls", [
    "The second option in the Camac flood scheme adds flood walls at Labre Park and Bluebell Avenue to the storage areas upstream. " + src("inq_fas"),
   ]),
  ]),
 dict(slug="drimnagh", name="Lansdowne Valley, Drimnagh", place="Drimnagh", lat=53.33147, lon=-6.32879,
  teaser="In Drimnagh the Camac runs through Lansdowne Valley Park, where the flood scheme would build two low dams.",
  brief="A river valley park, chosen to hold back flood water.",
  sections=[
   ("Lansdowne Valley Park", [
    "Lansdowne Valley Park is a linear park of about 7 hectares that follows the Camac through Drimnagh. It is part of the Green Loop trail and has a pitch and putt course. " + src("lansdowne"),
    "Before it was a park, residents remember the valley as derelict ground used for dumping, until the pitch and putt course was laid out. The southern half of the park, about 500 m long, was closed in 2019 and was still locked in 2024, waiting for a cycle track that had not been built. " + src("inq_lansdowne"),
    "Within living memory the Camac here was a fine trout river, and the woodland on its bank in the park has many native and rare plants. In 1215 the lands of Drimnagh were granted to a Norman knight. " + src("drimres") + " His family, the Barnewalls, built Drimnagh Castle nearby. It is said to be the only castle in Ireland still surrounded by a flooded moat, and the moat is fed by a tributary of the Camac. " + src("drimcastle"),
    "From here the river runs north-east into Inchicore. " + src("wiki_inch"),
    "Under the flood scheme’s first option, two dams about 30 m wide and 4 m high would be built in the park to hold back flood water. " + src("inq_fas"),
   ]),
  ]),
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
   ("A poet in Inchicore", [
    "The poet Michael Hartnett (1941 to 1999) stayed in Inchicore when he wrote ‘Inchicore Haiku’ (1984). A plaque marks the house. " + src("plaque_hartnett"),
   ]),
   ("Grattan Crescent Park", [
    "Grattan Crescent Park, a small council park on the Camac, was once a mill pond. An early 20th-century Ordnance Survey map shows a mill race carrying its water down to Kilmainham Mill. It is named after Henry Grattan (1746 to 1820), and since 2013 it has had allotments. " + src("grattan"),
   ]),
  ]),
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
   ("What the mill’s own plaques say", [
    "A plaque unveiled at the mill in 2015 says it was in continuous use as a mill from about 1184 to 1994, was driven by water until the late 1960s, and produced fine tweeds and silks; the costume designer Joan Bergin also worked from the premises. A window panel beside it says water-powered milling has gone on here since at least the 16th century. " + src("plaque_mill"),
   ]),
   ("Saving the mill", [
    "Plans to turn it into apartments in the 2000s were opposed and never started. After a long campaign by the Save Kilmainham Mill group, Dublin City Council bought the mill in 2018 to restore it for heritage use, and essential repairs were done by 2023. The mill race and surviving machinery are described as technically significant. " + src("wiki_mill", "niah_mill"),
   ]),
  ]),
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
   ("Guinness’s flour mills", [
    "In 1782 Arthur Guinness, the brewer, founded the Hibernian Mills beside the Camac at Kilmainham to grind flour for the growing city. His sons traded as brewers and flour millers, and in the slump after the Napoleonic Wars the flour mills kept the business going. The mills burned down in 1806 and were rebuilt, were let from 1828, and were sold in 1838. " + src("guinness2"),
    "By 1852 a ‘Hibernia Mills’ at Kilmainham, probably the same mills under a slightly different name, was making woollen cloth, with a water wheel, carding engines and looms, when the machinery was put up for sale. Local historian Francis Thackaberry counts four mills on this stretch of the Camac in the 18th and 19th centuries, including Guinness’s flour mills and one of Ireland’s largest woollen mills. " + src("hibernia", "thack"),
   ]),
   ("Kearn’s Bridge", [
    "Kearn’s Bridge was once called the Town Bridge. The first bridge here was built around the 13th century, the present one around 1950, and it was refurbished in 2023. " + src("plaque_kearns"),
   ]),
   ("Bow Bridge", [
    "Below the mill the river passes under Bow Bridge, where Bow Lane West crosses it on its way to Heuston. Much of it here is culverted. " + src("wiki", "wiki_inch"),
    "Bow Bridge once marked the western edge of the city of Dublin. Neither the bridge nor Bow Lane is on the earliest maps of the city, because they lay outside the city gates (though see the Down Survey below); the lane first appears on John Rocque’s map of 1756. The lane’s name may come from its crooked line. " + src("thack", "bowlane"),
   ]),
   ("Floods in 2011", [
    "In October 2011 the Camac burst its banks and flooded the streets between the river and Old Kilmainham, including Lady’s Lane, Kearn’s Place and Shannon Terrace. Some people nearly lost their lives. " + src("inq_fas"),
   ]),
  ]),
 dict(slug="heuston", name="Heuston and the Liffey", place="Heuston", lat=53.347, lon=-6.29261,
  teaser="The Camac’s last stretch runs in a culvert under Heuston Station into the Liffey.",
  brief="Under the station and into the Liffey.",
  sections=[
   ("Under the station", [
    "When the railway terminus at Kingsbridge, now Heuston, was built in 1846, the Camac was put in a culvert under it. It joins the Liffey just beside the station. " + src("wiki", "mcgill2"),
    "The river is about 55 km long if its tributaries are counted. Two thirds of it is in South Dublin and the rest in the city. " + src("inq_fas"),
   ]),
   ("Building the station", [
    "The Great Southern and Western Railway was set up by Act of Parliament in 1844, the year carved on the front of the station. The Act let the line begin in a field near King’s Bridge, between the Military Road and the Liffey, a site picked by the company’s engineer, Sir John MacNeill. The company bought the ground in October 1845, asked for tenders for the terminus that December, and ran its first trains from Kingsbridge to Carlow on 4 August 1846. " + src("jacob1944", "wiki_heuston"),
    "The London architect Sancton Wood designed the station building, and MacNeill designed the train shed behind it, an early use of cast iron. The line itself was built by the contractors McCormack and Dargan; the terminus, according to W. J. Jacob’s 1944 history, was built by two Dublin firms, Gilbert Cockburn and Arthur Williams and Sons. " + src("jacob1944", "dia_wood", "niah_heuston", "ballyknockan"),
    "The Royal Hospital did not welcome its new neighbour. In July 1846 the Irish Railway Gazette blamed the hospital’s ‘hostile spirit’ for holding up the last stretch of line into Kingsbridge, because the railway was taking some of its ground. The list of lands taken under the 1844 Act includes two entries described simply as a ‘stream’, one of them on Royal Hospital land; these are probably the Camac or its millrace, though the list does not name them. " + src("jacob1944"),
    "Jacob writes that the Camac flows immediately beneath the station and reaches the Liffey at the very spot where the terminus was built, and that by 1944 most of its course below Bow Bridge had been arched over. He describes the Riding of the Franchises of 1488, when the Lord Mayor’s party rode through an arch of Bow Bridge and along the water of the Camac, and then crossed it westward, because the Liffey had once come up that far. " + src("jacob1944"),
    "Before the railway the Camac ran in the open here. Rocque’s map of 1756 shows it coming down from Bow Bridge along the foot of the Royal Hospital’s gardens and past the west side of Steevens’ Hospital to the Liffey. At high tide, an archaeological report for the old Hickey’s factory across the river says, the meeting of the two rivers was a broad sheet of water, as seen in eighteenth-century views from the Phoenix Park. The station was built over the Camac’s channel, burying it in the culvert it still runs through. " + src("map_rocque1756", "courtney_parkgate"),
    "The company built on land that had belonged to the Royal Hospital, between the Master’s Garden and the Liffey. Within a month of the first trains the extra traffic was jamming the hospital’s gateway on Watling Street, so Francis Johnston’s Richmond Tower was taken down there and rebuilt at the end of the hospital’s west avenue, where it still stands. The hospital’s governors agreed in September 1846, the railway company accepted a tender of £540 for the work in January 1847, and the tower was going up at its new site that summer. " + src("sweeney", "jacob1944"),
    "The station changed the roads around it too. An Act of 1874 moved Long Lane, which had run north-west across the railway towards Island Bridge, onto a new line beside the railway; that new road is today’s St John’s Road, under which the Camac now runs. " + src("jacob1944"),
    "The river comes out under a round granite arch in the quay wall beside the station. The wall is not on the first Ordnance Survey map and was probably built with the station, around 1850; the National Inventory puts the culverting of the Camac at the same time. " + src("niah_quay"),
    "The culvert is still the main flood risk here. Flood studies for the DART+ South West rail project in 2023 modelled the Camac and the Liffey together at Heuston, and in their most extreme case, a 1-in-1,000-year flood with climate change, water from the Camac reached the station’s terminal building. " + src("dart_fra"),
   ]),
  ],
  ),
]
# ---- Additions from Clair L. Sweeney, The Rivers of Dublin (revised edition, 2017), chapters ‘The Camac River’
# (pp. 137 to 143) and ‘The Camac Millrace’ (pp. 57 to 59). Read 30 Dec 2026 from Mark's photos. Own wording.
SWEENEY_CAMAC = {
 "mount-seskin": [("Another account of the source", [
    "Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017) describes the head of the Camac differently. There it begins as a part-flow artificial diversion of the Lisheen river, a stream of the Liffey, at a weir by Ballinascorney (Gap) Bridge east of Brittas, which feeds the Brittas lakes; in this area, the book says, it was called the Slade river. The two accounts need not clash, since the ponds were made by mill owners sending extra water into the Camac, but they disagree on what to call the head of the river. " + src("sweeney"),
    "Sweeney also gives the river’s oldest recorded name, the Camoke, in 1488, from Cam-Uisce, ‘crooked water’, the same name the book gives the Poddle. " + src("sweeney")])],
 "bluebell": [("The culvert and the Gallblack stream", [
    "Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017) traces the river here in a culvert along the north side of the Naas Road from Fox and Geese to the Farming Centre, across Kylemore Road, then open at the northern end of the Bluebell Cottages gardens and round the curved north boundary of the graveyard into a culvert under the industrial estate. There the first of about five branch streams below Bluebell, the Gallblack stream, joins it. The book lists a mill at Bluebell Lane and one on the Nugget polish factory site among the Camac’s industries, but gives no dates. " + src("sweeney")])],
 "drimnagh": [("Mills and streams in the valley", [
    "Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017) places the Drimnagh Paper Mills, now an industrial estate, at the upper end of the valley, powered by a millrace that left the river near Bluebell. Two more streams join here: the Drimnagh Castle stream, from the Ballymount Road area past Walkinstown church and the school grounds to the castle moat, and the Walkinstown stream, from Greenhills past Walkinstown Road and the Halfway House and down the southern arm of Lansdowne Valley. Hollybrook Mills, now demolished, stood 150 metres below the paper mills, and a long millrace followed the Camac down the east side of the valley, under Davitt Road and the Grand Canal. " + src("sweeney"),
    "Sweeney says Crumlin takes its name from this valley: Cruimghlinn, the crooked glen. " + src("sweeney")])],
 "inchicore": [("Brassington’s and the Tyrconnell Road weir", [
    "Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017) follows the river and its millrace to Brassington’s Saw Mills, opposite the Oblate Fathers’ Church of Mary Immaculate and the Lourdes Grotto, where the race turned back into the river. The mill site is now an industrial estate and the river runs in a twin culvert, each side 10 feet by 11 feet. Below it a pipe from a branch of the Creosote stream comes in from the Tyrconnell Road side. " + src("sweeney"),
    "The river then passes under a bridge and buildings at Tyrconnell Street near Goldenbridge House to a weir upstream of the former cinema, at the south-west end of the bus coachworks. A millrace left this weir and ran beside the river, behind the houses on the east side of Tyrconnell Road, and both went under the Golden Bridge, past what was Black Lion Cottage in 1888 and is now the Black Lion pub. " + src("sweeney")])],
 "richmond-park": [("The mill pond and the sewer tunnel", [
    "Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017) gives the size of the mill pond at Grattan Crescent: 2.6 acres, with a return sluice on the curve of the crescent. From it the race ran east behind Silverdale Terrace on Inchicore Road, past Silverdale House, now housing, and into the Metropolitan Laundry opposite St Jude’s Church, now an industrial site. " + src("sweeney"),
    "The river itself curves round the north of Richmond Park through a short culvert to Turvey Avenue and over the siphon of the 1986 Blanchardstown sewer tunnel. Engineers once considered using part of that tunnel to carry Camac flood water to the Liffey at Islandbridge Weir. " + src("sweeney")])],
 "kilmainham-mill": [("In Sweeney’s account", [
    "Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017) has the river and the millrace passing the south side of Kilmainham Gaol to the South Circular Road, the river at Kilmainham Bridge and the race 65 metres further north, behind the courthouse. They met again at the short tailrace from the iron water wheel of Bates’s cloth mill, which fits C. H. Bates and Company’s ownership from 1903. Sweeney writes that the millraces and mill ponds are gone, though the National Inventory still records the head race at the mill itself. " + src("sweeney", "niah_mill")])],
 "kilmainham": [("Mount Brown and the Crumlin pipe", [
    "Below the mill, says Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017), the river passes Rowserstown and Kearns Place, where a small stream joins from Brookfield (Watery Lane), and then runs hemmed in by buildings between Old Kilmainham and Kilmainham Lane. A weir and sluice there fed the mill pond of Faulkners’ Mount Brown Paper Mill; race and pond are gone. " + src("sweeney"),
    "Just downstream a surface-water pipe 2 feet across once brought the whole of Crumlin’s upper Commons Water catchment into the Camac. Most of that water now goes instead into the drainage tunnel beside the Grand Canal at Herberton Bridge. The Commons Water is the Poddle’s one real tributary, so for a time part of the Poddle’s catchment drained to the Camac. " + src("sweeney"),
    "Sweeney calls Bow Bridge ‘many hundreds of years old’ and the upper tidal limit of the Camac. " + src("sweeney")])],
 "heuston": [("The Camac Millrace", [
    "A short way below Bow Bridge (Clair L. Sweeney’s book The Rivers of Dublin, first published in 1991, gives both 175 and 190 metres), the ancient millrace to Usher’s Mill at the bottom of Watling Street was taken off, more than four hundred years ago; it is on Bernard de Gomme’s map of 1673. It ran behind St Patrick’s (Swift’s) Hospital and Steevens’ Hospital, then in a culvert under St John’s Road and along the line of the brewery’s tramway, across Steevens’ Lane and through the distillery to Watling Street, entering the Liffey through Usher’s flour mill near Bloody Bridge, now Rory O’More Bridge. Sweeney gives its length as 590 metres. Some of the old culvert survives, filled in. " + src("sweeney"),
    "Beside the old millrace, in the grounds of Steevens’ Hospital, are two graves from April 1916: one of five British soldiers and one of two republicans. " + src("sweeney")]),
  ("The culvert and the mouth", [
    "The Camac goes into a tunnel 20 feet wide and 10 feet high, 85 metres upstream of St John’s Road, and runs under the road and the platforms of Heuston to meet the Liffey 95 metres upstream of Kingsbridge. A high spring tide together with a Liffey flood would cover the mouth. The ground here has been raised so much that in 1967 the Corporation’s Drainage Division found an old roadway 10 feet below St John’s Road. " + src("sweeney"),
    "Sweeney calls the Camac the fourth-largest river in Dublin, 17 miles (28 km) long with a catchment of 25.6 square miles (6,637 hectares), and about 6.4 miles of it and its millraces hidden in culverts. That is longer than the 23 km on these pages, which follow the OpenStreetMap line from Mount Seskin; Sweeney may be measuring from the Lisheen diversion. " + src("sweeney")])],
}
for _s in STOPS:
    _s["sections"] = list(_s["sections"]) + SWEENEY_CAMAC.get(_s["slug"], [])

# ---- More background from local history sources (1 Jan 2027, Mark asked): Weston St John Joyce's
# The Neighbourhood of Dublin and Ball's History of the County Dublin (both on chaptersofdublin.ie),
# the Brittas community history, the Corkagh Snapshots blog, the Old Dublin Society's Dublin Historical
# Record (read on JSTOR, notes in project files jstor-poddle/), NIAH, excavations.ie and The Irish Times.
# Paraphrased; where a source is local tradition or unsourced, the text says so.
LOCAL_HISTORY = {
 "mount-seskin": [("The name and the old coach road", [
    "The historian Weston St John Joyce, writing in The Neighbourhood of Dublin (1912), says Mount Seskin is properly Mone Seskin, the bog of the seskin or marsh, the form found on older maps. The house of that name, with a belfry, stood beside the old coach road to Blessington, which was the only way south until the new road through the Slade of Saggart was made, by his reckoning over a hundred years before. " + src("joyce20"),
    "The Brittas community’s own history adds that Charles Bianconi’s coaches ran to Blessington by Boherboy, the Slade and Brittas, until robberies by highwaymen drove them back for a time to the steep climb over Mount Seskin; Downshire Bridge over the Camac was built for the older road. The Dublin and Blessington Steam Tramway passed this way from 1888 until its last trains on 31 December 1932. " + src("brittas_hist"),
   ]),
  ("Brittas in local history", [
    "The same history gives the name Brittas as the Irish Briotás, borrowed from Old French: a timber palisade, the kind once built round a motte or castle. " + src("brittas_hist"),
    "It says John McDonnell bought 47 acres at Brittas from the Dowling family in 1847, during the Famine, lined the banks of his new ponds with granite from Ballyknockan and fitted sluice gates to send water to his mill. The old name of the ground was the Bog Larkin, and the small island in the pond is said, on the word of the archaeologist Geraldine Stout, to be the only crannog in County Dublin. " + src("brittas_hist"),
    "It also says the name Camac first turns up in the records in an 1836 lawsuit against a Mr Bennett of Aughfarrell, when the Slade Mór was dug, and tells a story that the diggers were paid in ‘Cammack halfpence’. Since Sweeney finds the Camoke as early as 1488, that can only be the first time the name appears in the local papers, not its first use. " + src("brittas_hist", "sweeney"),
    "The Brittas history places Brian Boru’s victory over the Norse of Dublin and the men of Leinster in 999, at Glen Mama, in the Slade of Saggart (where Glen Mama was fought is argued over by historians), and says Fiach Mac Hugh O’Byrne raided down the Slade in the 1590s, burning outposts at Saggart, Tallaght and Crumlin. " + src("brittas_hist"),
   ])],
 "saggart": [("Saint Moshacra’s house", [
    "The historian Weston St John Joyce, in The Neighbourhood of Dublin (1912), gives the story of the name. Saint Moshacra founded a monastery here about the end of the 7th century, called Teach Sacra, Moshacra’s house; over time that became Tassaggard and then Saggart. The Martyrology of Tallaght keeps his feast on 3 March. " + src("joyce22"),
    "Saggart was one of the four royal manors of County Dublin, and on the edge of the Pale. Joyce records raids by the O’Byrnes and O’Tooles in 1312, a reward of 100 shillings in 1359 to two men who recovered stolen goods from raiders, and a gold ring worth £40 dug up in 1387 between Saggart and Rathcoole. In his day a small ruined castle stood across the road from the paper mills, and people still spoke of going ‘to Saggart to pick blackberries’. " + src("joyce22"),
   ]),
  ("The mill wheel", [
    "According to the Brittas history, McDonnell built the Upper Mill on the site of the older Saggart mill. Its water wheel, made by J. and R. Mallet of Dublin, gave about 50 to 55 horsepower. The Drury family took the mill over in 1880, and the wheel was later replaced by electric power. " + src("brittas_hist"),
    "Joyce also mentions a fight in January 1642, in the war of the 1640s, where the Naas road crossed ‘the Slade river’ half a mile north-east of Rathcoole. He uses the name Slade river for the Camac, but that crossing lies west of where the Camac meets today’s Naas Road, so he may mean a different stream. " + src("joyce22", "joyce21"),
   ])],
 "kilmateed": [("Huguenots, charcoal and rent in gunpowder", [
    "A local blog on Corkagh tells how the powder mills began. Lewis Chaigneau, a merchant from a French Huguenot family, bought the land that became the Corkagh estate in 1703, and leased its south-western corner to the Gruebers, another Huguenot family who had powder mills in England. Building began in 1716. Part of the yearly rent, the blog says, was paid in gunpowder, and the hazel and alder on the wet ground gave the charcoal. The blog gives no sources for these details. " + src("corkagh_blog"),
    "After the mills stopped in 1815 the land went back to the Finlays of Corkagh, and the family turned one mill to threshing and cleaning corn; one account has its wheel still turning in the 1940s. When the Colleys sold Corkagh in 1959 they kept the Kilmateed lands. " + src("corkagh_blog") + " The threshing mill fits what Samuel Lewis saw in 1837, as set down in his Topographical Dictionary of Ireland. " + src("lewis_clon"),
    "When the historian Weston St John Joyce was writing The Neighbourhood of Dublin, in the 1910s, the ruins covered 15 to 20 acres, and some of the old mill buildings were in use as hay sheds and cattle shelters. He dates a set of nine mills to 1783, perhaps a rebuilding, since the other sources have powder made here from 1716. " + src("joyce21"),
   ])],
 "clondalkin": [("The explosion of 1787", [
    "The historian Weston St John Joyce, in The Neighbourhood of Dublin (1912), gives the fullest account of the explosion. In April 1787 at least 260 barrels of powder went up. The mill was torn from its foundations, blocks of masonry weighing tons were thrown five or six fields, one of them landing near the village, and the fish in the mill ponds were killed. " + src("joyce21"),
    "Exshaw’s Magazine reported on 25 April 1787 that two men were killed and many houses damaged, and that the shock brought down a stack of chimneys on Usher’s Quay in the city. It named the owner as Councillor Caldbeck. Joyce places the explosion at the Corkagh mills, while F. Elrington Ball, in his History of the County Dublin (1906), and South Dublin Libraries put Caldbeck’s mill near the village, where the Mill Shopping Centre is now. " + src("joyce21", "clonmills"),
    "An earlier explosion, in 1733, had hurt several people, and Joyce says a third set of mills was built around 1800. " + src("joyce21"),
    "Ripples on the Camac adds that Caldbeck made two ponds to feed his gunpowder mill, and that the 1787 blast was heard all over Dublin. It repeats a local story that a child who had never spoken or heard asked whether the bang was Napper Tandy. " + src("ripples_film"),
   ])],
 "drimnagh": [("The castle, its moat and its mills", [
    "F. Elrington Ball’s account of the parish in his History of the County Dublin (1906) says Drimnagh Castle’s moat was fed by a stream called the Bluebell. When Wolfran Barnewall put his lands in trust in 1435 they included three houses, two mills and a dovecot, and around 1482 Drimnagh was one of the principal castles of the county, with a mill and mill race counted among its important possessions. " + src("ball_drim"),
    "In 1727 the Drimnagh estate was sold to Henry, Earl of Shelburne. " + src("ball_drim") + " The Shelburne estates passed to the family who became Marquesses of Lansdowne, which would explain why Samuel Lewis, in his Topographical Dictionary of Ireland, found the castle belonging to the Marquess in 1837 and why the valley is called Lansdowne. " + src("lewis_drim"),
   ])],
 "kilmainham-mill": [("Kilmainham Bridge", [
    "Kilmainham Bridge, which carries the South Circular Road over the Camac beside the mill, is a single round arch of local limestone with granite coping, built about 1770. It is on Rocque’s map of 1773 and is named Kilmainham Bridge on the first Ordnance Survey map. " + src("niah_kilbr"),
   ])],
 "kilmainham": [("Under Kearn’s Bridge", [
    "A test dig at Kearn’s Place on the north bank in 2003 found about 1.4 m of river silt holding 18th- or early 19th-century pottery, a sign of how often the Camac spread over this ground. A bridge at Kearn’s Place is shown on maps of 1655 to 1656, though the bridge there now is modern. Nothing medieval has yet been found in the old village. " + src("exc_kearns"),
   ]),
  ("Bow Bridge on the Down Survey", [
    "A bridge labelled ‘Bowe bridge’ is on the Down Survey map of 1655 to 1656 and again on Taylor’s survey of Kilmainham of 1671, where the city boundary crossed the Camac, according to a site listing on IrishHistory.com; we have not yet checked this on the Down Survey map itself. The bridge there now is modern. " + src("ih_bow"),
   ]),
  ("St John’s Well and Bully’s Acre", [
    "On the ridge above the river, beside the Royal Hospital, lay Bully’s Acre, once Dublin’s main burial ground. It was closed after the cholera of 1832, when about 3,200 people were buried there in six months. " + src("joyce33"),
    "Nearby was St John’s Well, the goal of a midsummer pilgrimage on St John’s Day, 24 June. In 1538 Bishop Staples preached against the gatherings, and in 1710 the Irish House of Commons called them ‘dangerous, tumultuous and unlawful assemblies’. " + src("joyce33") + " A French traveller in the 1790s saw pilgrims going barefoot, touching the stones and pouring the water on their ailments. The pilgrimage ended after 1832, the railway into Kingsbridge was later cut through the ground, and the well’s stone surround now stands in the garden of St James’s Church near the brewery. " + src("mcnally_well"),
   ]),
  ("A western gateway", [
    "The local historian Francis Thackaberry describes Kilmainham and Inchicore as Dublin’s western gateway: the meeting of the Camac and the Liffey drew monks, Vikings and Norman knights, and later the roads, canal and railway to the west and south turned a semi-rural district into the city’s main industrial suburb. " + src("thack_talk") + " His walks count four mills on the Camac between Lansdowne Valley and Bow Bridge, one of them among the largest woollen mills in Ireland and another Arthur Guinness’s flour mill. " + src("ehd_thack"),
   ])],
 "heuston": [("An older channel to the city?", [
    "The Camac is one of the ‘little rivers’ crossed in the Riding of the Franchises of 1603, when the Lord Mayor rode the city’s bounds. " + src("obrennan1940"),
    "In the Old Dublin Society’s journal in 1950 the engineer Val. Jackson looked at Colman’s Brook, a culverted stream that ran about 600 feet parallel to Cook Street to the Liffey and is first mentioned in 1406. He argued that it was the end of a conduit older than the Normans, fed from the Camac by way of the ‘Crockers’ Stream’ near St James’s Gate, rather than from the Poddle. That is his reading of the evidence, not something the records state. " + src("jackson1950"),
   ])],
}
for _s in STOPS:
    _s["sections"] = list(_s["sections"]) + LOCAL_HISTORY.get(_s["slug"], [])

# Films, writing and an exhibition about the Camac (from four Instagram posts Mark sent, 1 Jan 2027; films found online).
ON_FILM = {
 "corkagh": [("On film", [
    "The artists Anne Cleary and Denis Connolly, who work as the School of Looking, followed the Camac through Corkagh Park for their 2026 Catchments project. They describe the river splitting into a maze of channels and ponds that once fed the gunpowder mills, in a landscape that still carries the marks of 18th-century industry, before it drops into Clondalkin over the weir known as Sandy Hole. " + src("sol_camac"),
   ])],
 "clondalkin": [("On film", [
    "Clondalkin Camera Club’s six-minute film The River Camac won best photography at the Irish Photographic Federation’s national audio-visual competition in 2025. It follows the river from near Mount Seskin to the Liffey at Heuston (24 km, by the film’s count), gives the monks of Clondalkin credit for first diverting it into ponds and mills, and remembers it as a famous trout stream that held salmon until recent times. It says the river is recovering after years of pollution and neglect, thanks to the Clondalkin Anglers’ Association, Friends of the Camac and local volunteers. " + src("ccc_film"),
    "Ripples on the Camac (2026), made by Cleary and Connolly with the fisheries scientist Ken Whelan and Friends of the Camac, looks at the river’s wildlife and heritage in Clondalkin Park, past the sediment ponds of the old paper mill, now so overgrown that it is hard to tell the engineering from nature. The makers note that older people in Clondalkin called the river ‘the Drinker’. The two films were shown together at Áras Chrónáin in November 2026, where Whelan spoke about the river’s importance for trout. " + src("ripples_film", "sol_camac", "ripples", "cleancoasts"),
    "An older film of the Clondalkin Anglers’ Association, shot by Joe O’Connor and Vincent Hart in the late 1950s and early 1960s, was shown by Friends of the Camac at Orchard Lodge in August 2026. " + src("anglers_event"),
    "One angler in Ripples on the Camac remembers the 1960s, when Tallaght new town was being built and its raw sewage went into the top of the Dodder. There were also plans to culvert parts of the Dodder, the Camac and the Tolka, turning them into drains. His angling club objected, and was once called an ‘extremist angling club’ for it. " + src("ripples_film"),
   ])],
 "saggart": [("A smaller river", [
    "An angler in Ripples on the Camac, who began fishing the river as a boy, remembers it as a bigger river with more water, when there was an active angling club. He says another river used to feed into the Camac, and that soon after the Saggart paper mills closed (in 1971) it was diverted back into the Liffey, leaving the Camac much smaller. The film adds that the river once drove mills but would hardly drive anything now. " + src("ripples_film", "brittas"),
    "This may be the extra water the mill owners brought in for the Brittas ponds. Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017) describes the head of the Camac as a partial diversion of the Lisheen, a Liffey stream, at a weir by Ballinascorney Gap Bridge, feeding the Brittas lakes. Wikipedia says the ponds were fed from the Camac itself. Neither source says when that feed was cut off. " + src("sweeney", "brittas"),
   ])],
 "inchicore": [("Students and the river", [
    "In March 2026 landscape architecture students from University College Dublin showed a month of work on the Camac at Small Changes on Emmet Road: plans, installations, films, music, photographs and paintings. They worked with Inchicore Environmental, a community group that works on the river at every scale, from picking up litter to helping to create Turvey Park by the river, and that wants the Camac’s city stretch to get much more attention. " + src("ucd_exhib"),
   ])],
 "richmond-park": [("Con Houlihan’s walk", [
    "The writer Con Houlihan (who died in 2012) wrote of his love for Inchicore and Kilmainham and his walks to and from Richmond Park. He found the Camac a remarkable river, running so wild and free that it was hard to believe people had partly shaped it. His favourite spot was the little lane behind Kilmainham Gaol, like a piece of the country in the city, with hedges, trees and birdsong, and the Old Royal Oak pub, which from outside looks like a private house. Donal Fallon quotes the piece in his book The Dublin Pub (2025); where and when Houlihan first published it is not yet known. Fallon’s Three Castles Burning podcast gave a whole episode to Houlihan’s Dublin in 2021, taking in the Evening Press, St Patrick’s Athletic and the Camac. " + src("houlihan", "fallon_pub", "tcb_con"),
    "At Richmond Park, which Houlihan once called the ‘Palace of Varieties’ of Emmet Road, people remember him standing a little apart from the crowd on the ground’s Camac Terrace, watching the supporters as much as the match. Fallon and the sportswriter Roy Curtis recalled this in a 2025 episode marking Houlihan’s centenary, along with his early piece on the young Paul McGrath at St Pat’s. " + src("tcb_colossus"),
   ])],
 "kilmainham-mill": [("On film", [
    "Dublin City Council Culture Company commissioned Arcade Film to make a documentary about the mill, Industry by the River: Kilmainham Mills Dublin. It runs about 25 minutes and is built around oral history interviews with people who worked in or were close to the mill, with archive material and footage from inside the building; the makers say family and community became its central thread. It was first shown inside the mill during the Dublin Festival of History on 2 October 2025, and the historian Donal Fallon, who worked on it, showed it at the Glen of Aherlow pub beside the Camac in September 2026. The full film is not online; a short trailer is on the makers’ page. " + src("arcade_mill", "dfh_mill", "tcb_mill"),
   ])],
}
for _s in STOPS:
    _s["sections"] = list(_s["sections"]) + ON_FILM.get(_s["slug"], [])

# ---- From the Old Dublin Society's journal, Dublin Historical Record (read on JSTOR 1 Jan 2027, Mark's account;
# notes in project files jstor-camac/). Paraphrased; where the scan was unclear, the text says so.
DHR_CAMAC = {
 "bluebell": [("When the river was poisoned", [
    "In 1964 the Old Dublin Society’s journal joined the anglers’ complaints about Dublin’s rivers. The ‘old Camac’, it said, had once been a good fishing river for many miles of its Dublin reaches, but chemical waste from factories had left much of it ‘pretty useless for fishing’. " + src("dhr1964"),
   ])],
 "inchicore": [("A bridge with the same name", [
    "Not every Camac in Dublin is the river. Camac Bridge, which carries the road to Crumlin over the Grand Canal at Dolphin’s Barn, was built in 1791 and named after Turner Camac, one of the canal company’s directors. Locals called it Dolphin’s Barn Bridge, a name that first belonged to the bridge over the Poddle at the foot of Cork Street. " + src("jacob1945"),
   ])],
 "kilmainham": [("The Knights between two rivers", [
    "Writing in the Old Dublin Society’s journal in 1985, Lennox Barrow points out that the Knights Hospitaller chose a strong place: the gravel ridge between the Camac and the Liffey, just west of the city. In 1360 Edward III said it was well placed for holding back the king’s Irish enemies. Strongbow’s grant, of about 1174, ran along the south bank of the Liffey from the mouth of the Camac west to Palmerstown. " + src("barrow1985"),
    "The Knights’ castle stood a little west of the Royal Hospital. A map of 1656 shows it already in ruins, with its main gate in the south wall, looking across the Camac to a cluster of houses marked as Kilmainham town, probably where Old Kilmainham is now. Barrow places St John’s Well in the north-west corner of Bully’s Acre, and, like Laurence O’Dea, writing in the same journal in 1965, says the name Bully’s Acre comes from the ‘Bayl-yard’, the acre in the charge of the Knights’ bailiff. " + src("barrow1985", "odea1965"),
    "Before the Reformation the Prior of Kilmainham had a mill of his own on the Camac. " + src("jacob1944"),
   ]),
  ("A king caught bathing", [
    "Laurence O’Dea’s paper on the hospitals of Kilmainham (1965) tells the story of 1171, when Ruaidrí Ua Conchobair, the last High King, camped at Kilmainham and blockaded Strongbow in Dublin. The Normans broke out and routed the camp, and the king got away with no clothes on, because he had been bathing in the Liffey or in the Camac. O’Dea adds that Kilmainham lies between two rivers, and that Nathaniel Burton, the Royal Hospital’s historian, gave the Camac an older name meaning ‘young crooked stream’. " + src("odea1965"),
    "O’Dea also says the Cross of Kilmainham, in Bully’s Acre, once marked the edge of the city’s liberties, and that when it was set up again about 1797 Viking coins and a sword were dug up beside it. " + src("odea1965"),
   ]),
  ("Bow Bridge and the Lord Mayor’s ride", [
    "Bow Bridge was already standing by 1488. In the Riding of the Franchises that year the Lord Mayor’s party rode down to it and through one of its arches, along the water of the Camac. " + src("jacob1944"),
    "In 1603, Lennox Barrow found, the riders came down Murdering Lane from Old Kilmainham to the Camac at Bow Bridge, then followed the east bank to the next ford and on to the great meadow of Christ Church, roughly where Heuston Station and part of the brewery are now. There they pitched tents and the mayor dined. The water where the Camac met the Liffey was then ‘quite extensive’, and they crossed the Camac by boat on their way to the old ford at Islandbridge. " + src("barrow1983"),
    "In 1692 the bridge saw a brawl. As the city swordbearer passed under its arch, a man called Isaac Davys stood on the far side swearing he would beat his brains out, and threw stones at him. Davys slipped away, then reappeared on the Royal Hospital wall with a large stone, backed by soldiers from the hospital with guns, swords and half-pikes. An alderman got round through a stile and pushed him off the wall, the Lord Mayor, Sir Michael Mitchell, leapt the wall sword in hand, and after an hour a troop of horse arrived and drove the crowd away. No one was hurt. The officer in charge, Captain Sankey, later told the city assembly that old servants of the hospital had told him the city sword must not pass through its grounds. " + src("barrow1983"),
   ])],
}
for _s in STOPS:
    _s["sections"] = list(_s["sections"]) + DHR_CAMAC.get(_s["slug"], [])

PHOTO_CREDIT = "Photo: Mark Finegan, December 2026."
PHOTOS = json.load(open(os.path.join(RIVER_DIR, "photos.json"), encoding="utf-8"))   # Mark's walk, 30 Dec 2026
for _i, _s in enumerate(STOPS):
    _s["n"] = _i + 1
    _ph = PHOTOS.get(_s["slug"], [])
    _s["images"] = [(f"camac/photos/{_ph[0][0]}", f"{_ph[0][1]}. {PHOTO_CREDIT}")] if _ph else []
    if len(_ph) > 1:
        _s["gallery"] = [(f"camac/photos/{f}", c + ".") for f, c in _ph[1:]]
        _s["gallery_credit"] = PHOTO_CREDIT

# Free-to-use pictures from Wikimedia Commons (30 Dec 2026): other people's, so shown in black and white,
# each with its own credit, source and licence. They lead a page only where Mark has no photo there.
FREE = json.load(open(os.path.join(RIVER_DIR, "free-photos.json"), encoding="utf-8"))
def _free_fig(p):
    credit = f'{p["credit"]}, ' if p["credit"] else ""
    links = [(f'{credit}Wikimedia Commons', p["source"]), (p["licence"], p["licence_url"])]
    return (f"camac/free/{p['file']}", p["caption"] + ".", links)
for _s in STOPS:
    _fp = [_free_fig(p) for p in FREE.get(_s["slug"], [])]
    if _s["images"]:
        _s["more"] = _fp
    else:
        _s["images"] = _fp


OUT_DIR = os.path.normpath(os.path.join(RIVER_DIR, "..", ".."))
# ---- On the old maps (31 Dec 2026): extracts cut from our own copies of the Dublin Historic Maps tiles by the
# script in project files camac/stop-maps.py (north up, as the maps were fitted, today's river line in light blue). Each extract opens full size.
# What a map shows is read from the map itself; where we read more into it than it says, the text says so.
_MAPCREDIT = {
 "1937": "Ordnance Survey six-inch map, 1937 edition. From Dublin Historic Maps, courtesy OpenStreetMap Ireland and Brian Hollinshead",
 "1912": "Ordnance Survey six-inch map of the city, 1912. From Dublin Historic Maps, courtesy Morrough Lacey",
 "1760": "John Rocque, An Actual Survey of the County of Dublin, 1760. From Dublin Historic Maps, courtesy Andrew Bonar-Law",
 "1816": "John Taylor, Map of the Environs of Dublin, 1816. From Dublin Historic Maps, courtesy Andrew Bonar-Law",
 "1756": "John Rocque, An Exact Survey of the City and Suburbs of Dublin, 1756. From Dublin Historic Maps, courtesy Andrew Bonar-Law",
}
def _jpeg_size(path):
    """Width and height of a JPEG, read from its header (the build runs before Pillow is installed)."""
    with open(path, "rb") as fh:
        data = fh.read()
    i = 2
    while i < len(data):
        marker, seg = data[i + 1], int.from_bytes(data[i + 2:i + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):
            return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
        i += 2 + seg
    raise ValueError(path)
def _mapfig(f, cap):
    year = f.rsplit("-", 1)[1]
    w, h = _jpeg_size(os.path.join(OUT_DIR, "img", "camac", "maps", f + ".jpg"))
    return (f'<figure class="fig diagram oldmap"><a href="img/camac/maps/{f}.jpg"><img src="img/camac/maps/{f}.jpg" alt="{esc(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{esc(cap)}. North is at the top. The river’s line today is drawn in light blue{", which can sit off the river on this older, less accurate map" if year in ("1756", "1760", "1816") else ""}. {esc(_MAPCREDIT[year])}.</figcaption></figure>')
_DCLA_CREDIT = "Ordnance Survey 1:1056 city sheet {sheet}, annotated by the Dublin Corporation Waterworks Department. WW/12/18. Courtesy of Dublin City Library &amp; Archive"
def _archfig(f, cap, sheet):
    w, h = _jpeg_size(os.path.join(OUT_DIR, "img", "camac", "maps", f + ".jpg"))
    return (f'<figure class="fig diagram oldmap"><a href="img/camac/maps/{f}.jpg"><img src="img/camac/maps/{f}.jpg" alt="{esc(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{esc(cap)}. North is at the top. Photographed at the archive, so the sheet is not stretched to today’s streets. {_DCLA_CREDIT.format(sheet=sheet)}.</figcaption></figure>')
def _photofig(f, cap):
    return (f'<figure class="fig diagram"><a href="img/camac/photos/{f}.jpg"><img src="img/camac/photos/{f}.jpg" alt="{esc(cap)}" width="1600" height="1200" loading="lazy" decoding="async"></a>'
            f'<figcaption>{esc(cap)}. {PHOTO_CREDIT}</figcaption></figure>')
OLD_MAPS = {
 "mount-seskin": [("On the old maps", [
    _mapfig("mount-seskin-1937", "Mount Seskin on the 1937 Ordnance Survey map, with the word ‘Rises’ where the stream begins, just right of centre"),
    "The 1937 Ordnance Survey map marks the start of the stream on the open slope of Mount Seskin with the word ‘Rises’, close to where the line on our map begins. From there a thin stream runs down the hill to the south-west, towards Brittas. " + src("map_os1937"),
   ])],
 "saggart": [("On the old maps", [
    _mapfig("saggart-1937", "Swiftbrook Mills at Saggart on the 1937 Ordnance Survey map, with its two mill ponds, weir and sluice"),
    "In 1937 the paper works still filled the valley below Saggart village. The map labels them ‘Swiftbrook Mills (Paper)’ and shows two mill ponds: one beside the river just upstream of the works, and a long one on the east side, by the Mill House, with a sluice. A weir on the river fed them. " + src("map_os1937"),
    "A hundred years earlier Samuel Lewis’s Topographical Dictionary (1837) already named the paper mills of ‘Mr. McDonnell’ at Swift’s Brook as Saggart’s industry. " + src("lewis_sag"),
    "Some of the mill ponds and races taken off the Camac here still hold water. Some of the mill buildings survive, others are gone, and the chimney has been restored. " + src("echo_heritage"),
   ])],
 "kilmateed": [("On the old maps", [
    "John Rocque’s survey of County Dublin, made in 1760 while the gunpowder trade was at its height, writes ‘Powder Mills’ along the river just below the walled gardens of Corkagh. " + src("map_rocque"),
    "Samuel Lewis wrote in 1837 that the gunpowder mills in the demesne of Little Corkagh, set up about a century before, had stood idle since 1815, and that one of them had been turned into a mill for threshing and cleaning corn, able to handle 100 barrels a day. " + src("lewis_clon"),
   ])],
 "corkagh": [("On the old maps", [
    _mapfig("corkagh-1937", "Corkagh and Fairview on the 1937 Ordnance Survey map. The red ring marks where the Oilmills building stands today"),
    "On the 1937 map the Oilmills site, marked here with a red ring, sits on a narrow channel north of the main river, which the map names the ‘Cammock River’. Reading the map, that channel looks like a mill race taken off the river to drive the mill, but no written source found so far says so. " + src("map_os1937"),
    "Samuel Lewis’s Topographical Dictionary of Ireland (1837) mentions an oil mill in Clondalkin parish, and calls the river the ‘Camma’. " + src("lewis_clon"),
   ])],
 "clondalkin": [("On the old maps", [
    _mapfig("clondalkin-1937", "Clondalkin on the 1937 Ordnance Survey map, with two paper mills, a pond and weir by the village, and mill ponds to the south"),
    "The 1937 map marks two paper mills at Clondalkin. The big one, its buildings shaded, stands by the Ninth Lock Road where the Mill Shopping Centre is now, with a pond and a weir on the river beside it. A second ‘Paper Mill’ stands a short way south-west, below Sallypark House, with a string of mill ponds beside it. " + src("map_os1937"),
   ])],
 "bluebell": [("On the old maps", [
    _mapfig("bluebell-1937", "Bluebell on the 1937 Ordnance Survey map: mill ponds, the polish factory, weirs, and the old church and graveyard"),
    "In 1937 Bluebell was still mostly fields. The map shows the ‘Cammock River’ winding past ‘Mill Ponds’ beside the polish factory, weirs above and below, and the old church, in ruins, inside its graveyard on a bend of the river. " + src("map_os1937"),
    "In 1837 Samuel Lewis, in his Topographical Dictionary of Ireland, noted a woollen factory near the Blue Bell, making coarse cloths. It may have stood on the same water, but that is a guess. " + src("lewis_drim"),
   ])],
 "drimnagh": [("Mills in the valley", [
    "There has been a mill in this valley for at least 370 years. The Civil Survey of 1654 records a mill at Drimnagh, and one is drawn on the Down Survey map of 1655. The paper mill on later Ordnance Survey maps, just north of Drimnagh Castle, probably stands on the same site. When the old industrial estate there was rebuilt, test trenches found only modern ground. " + src("exc_drim"),
    "Samuel Lewis in 1837 lists ‘a paper-mill at Lansdowne Valley’, and says Drimnagh Castle then belonged to the Marquess of Lansdowne. The valley’s name very likely comes from him, though no source found so far says so outright. " + src("lewis_drim"),
    "Further down, a house called Hollybrook is on the first Ordnance Survey map of 1844, and Griffith’s Valuation of about 1850 records a house, offices, mill and land there, leased to George Pim. The house on the Naas Road now called Hollybrook is later, about 1900. " + src("niah_holly"),
    _mapfig("drimnagh-1816", "Lansdowne Valley on John Taylor’s map of 1816: ‘Mills’, a pond and ‘Lansdown Valley’ by the Camac, with Drimnagh Castle and its mill below"),
    "John Taylor’s map of 1816 already shows the pattern: ‘Lansdown Valley’ written across the river, ponds, ‘Mills’ on both banks, and another mill just above Drimnagh Castle. " + src("map_taylor"),
   ]),
  ("The weir in the park", [
    _mapfig("drimnagh-1937", "The Camac through Drimnagh on the 1937 Ordnance Survey map, from Drimnagh Castle and the paper mill (bottom) to the weir by the Naas Road (top)"),
    "By 1937 the map shows the whole system: the Drimnagh Paper Mill beside the castle, a mill pond, a mill race, and weirs along the river. Just north of the Naas Road a weir is marked on the river, and from there a dotted line runs north along the east bank. " + src("map_os1937"),
    _mapfig("drimnagh-weir-1937", "Close-up of the 1937 Ordnance Survey map: the weir on the Camac just north of the Naas Road. The red ring marks where the photographs below were taken in December 2026"),
    _photofig("lansdowne-weir-stones", "Dressed stone blocks at the weir in Lansdowne Valley Park, where the river drops over the old weir"),
    "Photographs of the weir and the cut stone blocks beside it, taken on a visit in December 2026, were taken at almost exactly the spot where the 1937 map marks this weir. " + src("map_os1937") + " Sweeney describes a long mill race that followed the Camac down the east side of the valley, under Davitt Road and the Grand Canal. " + src("sweeney") + " So the stones are very probably what is left of the weir and sluice that turned water into that race. That is our reading of the map and the photographs, not something a source states.",
   ]),
  ("The jam factory", [
    _mapfig("drimnagh-jam-1937", "The ‘Jam Factory’ on the 1937 Ordnance Survey map, in the bend of the Camac just south of the Naas Road. The red ring marks the main building"),
    "The 1937 Ordnance Survey map marks a ‘Jam Factory’ on the west bank of the Camac, in the bend of the river just south of the Naas Road, at the head of Lansdowne Valley. " + src("map_os1937"),
    _mapfig("drimnagh-jam-1912", "The same spot on the 1912 Ordnance Survey map: an open field between the Naas Road and the river. The red ring is at the same point as on the 1937 map"),
    "On the 1912 map the same ground is an open field, so the factory was built some time between the two surveys. " + src("map_os1912"),
    "The map does not name the firm. The best match found so far is Lamb Brothers, the jam makers of Fruitfield in Richhill, County Armagh. In 1917 Wilfred Lamb was sent to Dublin to set up a branch of the family business, and the firm went on to make a large range of jams and preserves ‘from a 12-acre site at Inchicore’. It stayed independent until Nestlé bought it in 1980. " + src("day_fruitfield") + " People who worked there remember it as Lamb’s jam factory ‘at Bluebell/Inchicore’, open until about 1980. " + src("boards_lambs"),
    "That the ‘Jam Factory’ on the map is Lamb’s is our reading, not something a source states: it stands on the Naas Road between Inchicore and Bluebell, and the dates fit. A trade directory of the 1920s or 1930s, such as Thom’s, would settle it.",
   ])],
 "inchicore": [("On the old maps", [
    _mapfig("inchicore-1937", "Inchicore and Goldenbridge on the 1937 Ordnance Survey map, with the saw mills, the Golden Bridge, and the aqueducts under the Grand Canal at Blackhorse Bridge"),
    "The 1937 map marks ‘Aqueducts’, in the plural, where the Camac goes under the Grand Canal by Blackhorse Bridge: one for the river and, it seems, one for its mill race. Further down it marks ‘Saw Mills’ by Goldenbridge House, probably the Brassington’s Saw Mills that Sweeney places opposite the Oblate church. " + src("map_os1937", "sweeney"),
   ]),
  ("The Cammoch Aqueduct", [
    "The passage that carries the Camac under the Grand Canal had a name of its own. In February 1939 the Grand Canal Company gave the ESB a licence to lay electric cables ‘through the culvert or aqueduct known as Cammoch Aqueduct under the Grand Canal’, beside Blackhorse Bridge. Waterways Ireland, which now owns the canal, listed the licence in a 2025 letter on a planning application for the land next to it, and sent with it a hand-coloured plan drawn for the cables. The plan marks the ‘Cammock River’ and the ‘Aqueduct’, with two 40 kV cables, a 10 kV cable, a pilot cable and a telephone line running through it. " + src("plan_4392"),
    "On the north side of the canal the river comes out into the open for a short stretch, along the west and north sides of the overgrown plot behind the Blackhorse Inn, and then goes back underground beneath Goldenbridge Industrial Estate. A survey of the plot made in 2024 puts the river bed at about 21 metres above sea level and the canal towpath at about 29 metres, so here the Camac runs in a cutting 7 to 8 metres below the canal. A retaining wall holds up its west bank. " + src("plan_4392"),
    "The same application’s ecology report found fool’s watercress in the channel, with water figwort, marsh ragwort, sycamore and willow on the banks. It found no sign of otters on the plot, though they use the canal, and notes that pipistrelle bats have been recorded here. It also says, quoting an earlier council drainage report, that salmon and trout occur in the Camac. " + src("plan_4392"),
    "In December 2026 An Coimisiún Pleanála granted permission for two open-air padel courts and a small café on the plot, keeping a 10-metre strip of trees and wild planting along the river. " + src("plan_4392"),
   ])],
 "richmond-park": [("On the old maps", [
    _mapfig("richmond-park-1912", "Grattan Crescent and Kilmainham on the 1912 Ordnance Survey map: the ‘Mill Pond’ on the left, with the ‘Mill Race’ running east above the ‘Cammock River’"),
    "The 1912 map shows the mill pond at what is now Grattan Crescent Park, and the mill race leaving it and running east, north of the river, towards Kilmainham. A weir is marked on the river just upstream. " + src("map_os1912"),
   ])],
 "kilmainham-mill": [("On the old maps", [
    _mapfig("kilmainham-mill-1912", "Kilmainham on the 1912 Ordnance Survey map: the mill race on the left, Kilmainham Gaol and the court house, Kilmainham Bridge, and a weir below it"),
    "On the 1912 map the mill race runs along the north side of the valley past the gaol, while the river passes under Kilmainham Bridge. A weir is marked a short way downstream, near the Royal Hospital’s burial grounds. " + src("map_os1912"),
   ])],
 "kilmainham": [("On the old maps", [
    _archfig("kilmainham-1908", "Mount Brown and Bow Bridge on the 1908 Ordnance Survey city sheet: the ‘Mountbrown Paper Mills’ with their ‘Mill Pond’, ‘Sluice’ and ‘Mill Race’ on the left, and the river running east to Bow Bridge", "XVIII.65, 1908 edition"),
    "The Dublin Corporation’s own copy of the 1908 city sheet shows the river open all the way from Old Kilmainham to Bow Bridge, between the backs of the houses on Mount Brown and Bow Bridge street. At the west edge it marks ‘Mountbrown Paper Mills’, with a ‘Mill Pond’, a ‘Sluice’ and a ‘Mill Race’, and a foot stick (a plank footbridge) over the river. This is the Mount Brown paper mill whose pond and race, Sweeney says, are now gone. An arrow on the water shows the flow to the east, and above Bow Bridge the map names the ‘Cammock River’. " + src("map_dcla1908", "sweeney"),
   ]),
  ("Another account of the Hibernian Mills", [
    "Samuel Lewis, writing in his Topographical Dictionary of Ireland (1837), gives a different story. He says the Hibernian mills were set up in 1812 by Messrs. Willans to make the finest woollen cloth, gave work to nearly 500 people, and that the owners built houses for their workers and a chapel for the Independent church. That fits the woollen ‘Hibernia Mills’ sold in 1852, but not the 1782 flour mills of Arthur Guinness. " + src("lewis_kil", "hibernia", "guinness2"),
   ])],
 "heuston": [("On the old maps", [
    _mapfig("heuston-1756", "The Camac in the open before the railway, on John Rocque’s map of the city, 1756: it runs from Bow Bridge (bottom left) along the foot of the Royal Hospital’s gardens and past Steevens’ Hospital (top centre) towards the Liffey, beyond the top edge of the sheet"),
    "Rocque’s map of 1756 shows the ground before the station: the river open in a small valley between the Royal Hospital’s sloping gardens and Steevens’ Hospital, close to the line it follows in its culvert today. " + src("map_rocque1756"),
    _mapfig("heuston-1912", "Kingsbridge (now Heuston) Station on the 1912 Ordnance Survey map, with Steevens’ Hospital and the Royal Hospital"),
    "By 1912 this was all railway and hospital ground: the map shows the station, its goods sheds and Steevens’ Hospital, with the river already hidden in its culvert beneath. " + src("map_os1912"),
    _archfig("heuston-1909", "The 1909 Ordnance Survey city sheet from Bow Lane (bottom) up to Military Road and St John’s Road: Kennedy’s Villas, St Patrick’s and Steevens’ Hospitals, and the steep-sided valley of the Camac running north beside the book’s spine", "XVIII.55, 1909 edition"),
    "The larger city sheet of 1909 shows the same ground in more detail. ‘Cammock River’ is written at the bottom edge, by Irwin Street and Bow Lane, and from there a steep-sided valley, drawn with hatching, runs north past Kennedy’s Villas towards St John’s Road. No open water is drawn in it, which fits the river already running in a culvert here; that is our reading of the map. " + src("map_dcla1908"),
   ])],
}
for _s in STOPS:
    _s["sections"] = list(_s["sections"]) + OLD_MAPS.get(_s["slug"], [])

# Mills, a bridge and a big house (Mark, 1 Jan 2027: history and context for the places shown in the
# camera club's film; pictures only where free to use, others linked).
MORE_HISTORY = {
 "mount-seskin": [("Downshire Bridge", [
    "In the Slade of Saggart an old stone bridge carries the old road over the river. Downshire Bridge, also called the Crooked Bridge, was built about 1760 and has four stone arches; it is about 100 feet long and just over 24 feet wide. It is a protected structure and a recorded monument, and local people say it needs care. " + src("newsgroup_downshire"),
    "It was built for the old coach road to Blessington, before the new road through the Slade was made. " + src("brittas_hist") + " A photograph of a group waving from a mossy four-arched bridge over the stream in the Slade, in Clondalkin Camera Club’s film, appears to show it. " + src("ccc_film"),
   ])],
 "saggart": [("The great water wheel", [
    "Swift Brook’s great water wheel was said to be the largest mill wheel in Europe in its day. It stood 53 feet high and was taken down in 1934, when mains electricity came to the mill. South Dublin Libraries hold a photograph of it from 1896. " + src("sdl_wheel"),
    "The photographer Thomas Holmes Mason recorded the mill in about 1890 to 1910: the wheel, the machine house, the power house and the cutting department, with the men at work. The National Library holds his photographs. One of them, of the upper mill and its chimney, is free to use and is shown with Kit Brady on the Camac People page. " + src("nli_mason_wheel", "nli_mason_saggart"),
    "The works were still there in 1937, when the Ordnance Survey marked them as ‘Swiftbrook Mills (Paper)’ with two mill ponds. They closed in 1971. " + src("map_os1937", "brittas"),
   ])],
 "corkagh": [("Corkagh House", [
    _mapfig("clondalkin-corkagh-1816", "Corkagh, Clondalkin and the Powder Mills on John Taylor’s map of 1816. The walled demesne of Corkagh is in the middle, the Powder Mills at bottom left, and Clondalkin village with its round tower top right"),
    "Corkagh House began as a small farmhouse of about 1650. Between 1702 and 1714 a large wing of eight bays with a parapet along the roof was added, and that became the main house; a porch was added to its front door later. " + src("aai_corkagh_house", "archiseek_corkagh"),
    "The house was built into the river’s water. Channels taken off the Camac run round the back and the front of the farm buildings, the site of the house and the lawn, almost like a moat, with several stone bridges over the rear channel. " + src("aai_corkagh_house") + " Clondalkin Camera Club’s film says simply that Corkagh House was built on the Camac, and that its trees, lakes and ponds are its legacy to the park. " + src("ccc_film"),
    "William Trundell lived at Corkagh after 1660. In 1703 Lewis Chaigneau, a Huguenot merchant in Dublin, acquired forfeited land here. Thomas Finlay rented the house in 1716 and bought it at auction in Dick’s Coffee House in Skinner’s Row in 1750, and his descendants were linked to it for over two hundred years. " + src("ball", "aai_corkagh_people", "echo_corkagh"),
    "His son, Colonel John Finlay, was MP for the county from 1776 to 1797 and commanded local militia. In 1803, during Emmet’s rising, he asked the Government to protect the powder mills near Clondalkin. " + src("ball", "echo_corkagh"),
    "One of the gunpowder makers, Arabin, lived in Corkagh House, and the historian Weston St John Joyce, in The Neighbourhood of Dublin (1912), says that for some years it was the scene of a lot of gaiety. " + src("joyce21") + " South Dublin Libraries’ history of the owners records a sale by John Ladaveze Arabin to Philip Grierson in 1853, through the Incumbered Estates Court, which sits awkwardly with the family story that the house was never sold between 1750 and 1959. " + src("aai_corkagh_people"),
    "In the 20th century the house passed through the Finlays to the Colleys: Edith Colley had it from 1936 or 1939, and Dudley Colley lived there in the 1950s. It was sold in 1959 or 1960, passed to Captain Cyril Harty and then in 1961 to a stud company, and was pulled down in the 1960s. " + src("aai_corkagh_people", "echo_corkagh", "archiseek_corkagh"),
    "Dublin County Council bought the demesne in the 1980s (1983, by one account) and opened Corkagh Park in 1986; South Dublin County Council has run it since 1994. " + src("wiki_corkagh", "echo_corkagh"),
    "Photographs of the house are held by South Dublin Libraries; they are not free to reuse, so none is shown here. " + src("echo_corkagh"),
   ])],
 "clondalkin": [("The paper mill in pictures", [
    "In 1912 the paper mills in Clondalkin belonged to the Birmingham firm Kynoch, which also made ammunition. They were the village’s main industry, with neat cottages built for the workers, and N. C. Simpson was the manager. " + src("porter1912", "joyce21"),
    "The mills were photographed from the air twice. Aerofilms flew over them in 1933, when the works had two chimneys, and Alexander Campbell Morgan in April and June 1956, by which time there was one chimney, a mill pond by the road and stacks of pulp and timber in the yard. A view very like Morgan’s appears in Clondalkin Camera Club’s film. Both sets are still in copyright, so they are linked here rather than shown. " + src("bfa_clond", "nli_morgan_clond", "ccc_film"),
   ]),
  ("Sally Park mill", [
    "The 1937 map shows a second paper mill a short way south-west of the big one, below Sallypark House, with a string of mill ponds beside it. " + src("map_os1937") + " Porter’s directory of 1912 lists people living at Sallypark. " + src("porter1912"),
    "Clondalkin Camera Club’s film includes a photograph captioned ‘Sally Park Mill, Clondalkin’: a tall stone building covered in ivy, with stepped stone walls of a mill race running past it. " + src("ccc_film") + " We have not yet found a written history of this mill, or when it stopped.",
   ])],
}
for _s in STOPS:
    _s["sections"] = list(_s["sections"]) + MORE_HISTORY.get(_s["slug"], [])
# Kilmateed has no photograph yet, so its Rocque extract goes in the picture column beside the text (Jan 2027)
for _s in STOPS:
    if _s["slug"] == "kilmateed" and not _s["images"]:
        _s["images"] = [("camac/maps/kilmateed-1760", "‘Powder Mills’ beside the Camac at Corkagh and Kilmateed on John Rocque’s map of County Dublin, 1760. "
                         "North is at the top; the river’s line today is drawn in light blue, which can sit off the river on this older, less accurate map. " + _MAPCREDIT["1760"])]

UNDER = {"heuston"}   # stops where the river runs underground (dotted line on the walk)

# ---- the river walk, in the same form as the Poddle's walk page
def _stop_li(s):
    under = ' class="under"' if s["slug"] in UNDER else ""
    return (f'<li{under}><a href="{s["slug"]}.html"><span class="n">{s["n"]:02d}</span>'
            f'<span class="t"><strong>{esc(s["name"])}</strong><em>{esc(s["place"])}</em>'
            f'<span class="d">{esc(s["teaser"])}</span></span></a></li>')
# A picture for each stop down the side of the walk (Mark, 1 Jan 2027, as on the Poddle's walk page):
# the stop's lead picture, linked to its page, with a short credit. Other people's pictures are the
# black-and-white Commons copies and old-map extracts already used on the stop pages.
def _pic_credit(img):
    f = img[0]
    if f.startswith("camac/photos/"):
        return "Photo: Mark Finegan"
    if f.startswith("camac/maps/"):
        return "Map: " + {"1760": "John Rocque, 1760", "1816": "John Taylor, 1816", "1912": "Ordnance Survey, 1912",
                          "1937": "Ordnance Survey, 1937"}[f.rsplit("-", 1)[1]] + ", Dublin Historic Maps"
    links = img[2] if len(img) > 2 else []
    return ", ".join(t for t, u in links)
def _stop_pic(s):
    if not s["images"]:
        return ""
    img = s["images"][0]
    alt = img[1].split(". ")[0]
    return (f'<li><a href="{s["slug"]}.html"><figure class="fig"><img class="th" src="img/{img[0]}.jpg" alt="{esc(alt)}" loading="lazy">'
            f'<figcaption><strong>{s["n"]:02d} {esc(s["name"])}</strong><span>{esc(_pic_credit(img))}</span></figcaption></figure></a></li>')
WALK = f'''<div class="wrap page"><header class="page-head"><p class="kicker">The river walk · Draft</p><h1>Mount Seskin to the Liffey, stop by stop</h1>
<p class="dek">The Camac rises on Mount Seskin in the Dublin Mountains and runs about 23 km to the Liffey at Heuston. Here it is as a single line, from the hills through Saggart and Clondalkin to the city, in twelve stops. The <a href="map.html">map</a> shows the same stops on today’s streets, with old maps underneath, and <a href="planning.html">the planning files</a> add facts about the river today.</p></header>
<div class="walk-grid"><ol class="line">{"".join(_stop_li(s) for s in STOPS)}</ol>
<div class="walk-maps walk-pics"><p class="note">Solid line: the river in the open. Dotted: underground. <a href="map.html">Open the map →</a></p>
<ul class="pic-grid">{"".join(_stop_pic(s) for s in STOPS)}</ul></div></div></div>'''

# ---- home
HOME = f'''<section class="hero water"><div class="wrap hero-in"><div class="hero-text">
<p class="kicker">Draft · not public yet · Mount Seskin to Heuston</p>
<h1>A river that drove Dublin’s industrial past</h1>
<p class="lede">For three hundred years the Camac was one of Dublin’s hardest-working rivers. It turned the wheels of paper mills, gunpowder mills, flour mills and woollen mills from Saggart to Kilmainham.</p>
<p class="lede">It rises on Mount Seskin above Brittas and runs through Saggart, Clondalkin, Bluebell, Drimnagh, Inchicore and Kilmainham to the Liffey beside Heuston Station. Today much of it runs through parks, and parts of it run underground.</p>
<p class="cta home-cta"><a class="btn" href="walk.html">Walk the river</a><a class="btn" href="history.html">Read the history</a><a class="btn" href="map.html">Open the map</a></p>
</div></div></section>
<div class="wrap page narrow"><p class="note">This section is a draft. It is hidden from search engines and not linked from the rest of the site. Every fact is from a published source, listed on the <a href="sources.html">sources page</a>. <a href="../index.html">Back to the River Poddle</a>.</p></div>'''

# ---- history: chapters, each its own page, as on the Poddle
def _h(slug, name, when, teaser, sections, flag=None):
    return dict(slug=slug, name=name, when=when, teaser=teaser, sections=sections, images=[], flag=flag)
HISTORY = [
 _h("h-saints-and-vikings", "Saints and Vikings", "c. 600 to 900",
   "Two early monasteries grew up beside the Camac, at Kilmainham and Clondalkin, and the Vikings buried their dead nearby.",
   [("Two monasteries", [
     "Kilmainham, Cill Mhaighneann, is named for the church of St Maighneann, founded by 606 on the ridge where the Camac meets the Liffey. " + src("wiki_kil"),
     "Upstream, St Crónán Mochua founded a monastery beside the Camac at Clondalkin before he died in 630. Its round tower, built in the late 8th or early 9th century, still stands. " + src("mcgill1", "tower"),
    ]),
    ("Viking graves", [
     "Dozens of 9th-century Viking burials with grave goods have been found at Kilmainham and Islandbridge, close to where the Camac joins the Liffey. " + src("wiki_kil"),
    ])]),
 _h("h-knights-and-corn", "Knights, churches and corn mills", "1100s to 1600s",
   "The Knights Hospitaller at Kilmainham, a church at Bluebell, and the first mills on the river.",
   [("The Knights Hospitaller", [
     "In the 12th century the lands along the Liffey at Kilmainham were granted to the Knights Hospitaller. Their priory stood where the Royal Hospital, now the Irish Museum of Modern Art, was later built. " + src("wiki_kil"),
    ]),
    ("Bluebell", [
     "Bluebell’s church and graveyard are mentioned as early as 1254, when the area was probably part of the Barnewalls’ Drimnagh Castle estate. " + src("bluebell"),
    ]),
    ("The first mills", [
     "From about the 1600s the river turned mill wheels at Clondalkin. A small corn mill at Fairview, on the Corkagh estate, was already in ruins in 1663. " + src("mcgill1", "clonmills"),
    ])]),
 _h("h-gunpowder", "Gunpowder", "1716 to 1815",
   "For a hundred years the Camac powered gunpowder mills around Clondalkin.",
   [("Powder mills", [
     "Gunpowder was made along the Camac near Clondalkin from 1716 until the end of the Napoleonic Wars in 1815, in perhaps nine mills. Nicholas Grueber ran mills from 1716 until an explosion in 1733 stopped work for a while; the Arabin family were making powder in the 1790s, and William Caldbeck had a powder mill near today’s Mill Shopping Centre. " + src("clonmills"),
     "Caldbeck’s mills were begun in 1782, when the Earl of Charlemont laid the foundation stone, and blew up in 1787, killing two people. By 1803 new powder mills had gone up near Clondalkin. " + src("ball"),
     "Remains of four powder mills and two mill ponds survive at Kilmateed. The local historian <a href=\"people.html#mcgill\">Monica McGill</a> writes that Clondalkin powder was used by British forces in the American War of Independence. " + src("clonmills", "mcgill1"),
    ])]),
 _h("h-paper-and-flour", "Paper, flour and cloth", "1750s to 2000",
   "Paper mills at Saggart and Clondalkin, a flour mill at Kilmainham, and the ponds that kept them running.",
   [("Paper", [
     "The Swift Brook mill at Saggart was set up in the mid-1700s and made paper for banknotes and stamps until 1971. In the early 1800s Thomas Seery and Son set up the Clondalkin paper mill, which lasted, with breaks, until 1987. " + src("swift", "brittas", "clonmills"),
    ]),
    ("Water on demand", [
     "To keep the mills turning in dry summers, the mill owners dammed the river at Aughfarrell in 1836, and in 1847 John McDonnell flooded the land at Brittas to make the Brittas ponds. " + src("brittas"),
    ]),
    ("Flour and cloth", [
     "In 1782 Arthur Guinness founded the Hibernian Mills at Kilmainham to grind flour for the city; they burned in 1806, were rebuilt, and were sold in 1838. By 1852 a Hibernia Mills at Kilmainham, probably the same, was making woollen cloth. " + src("guinness2", "hibernia"),
     "Kilmainham Mill was built around 1800 to 1820 as a flour mill, later made cloth, and stopped in 2000, the last working mill on the river. " + src("niah_mill", "wiki_mill"),
     "The list of the river’s industries in Clair L. Sweeney’s book The Rivers of Dublin (1991, revised 2017) runs from source to mouth: paper mills at Saggart, Clondalkin and Killeen; mills on the Nugget polish factory site and at Bluebell Lane; Drimnagh Paper Mills; Hollybrook Mill in Lansdowne Valley; Brassington’s Mills; the Metropolitan Laundry; Bates’s mill at Kearns Place; a mill at Faulkners’ in Mount Brown; Guinness, who used the water at one time; and the flour mills on Usher’s Island at the foot of Watling Street. " + src("sweeney"),
    ])]),
 _h("h-railway-and-culverts", "Barracks, railway and culverts", "1760 to 1900",
   "The city reaches the river: the Golden Bridge, Richmond Barracks, the railway, and the culvert under Heuston.",
   [("Bridges and barracks", [
     "The Golden Bridge on Emmet Road was built about 1760, and Richmond Barracks in 1810. " + src("niah_gold", "wiki_inch"),
    ]),
    ("The railway", [
     "The Great Southern and Western Railway built its works at Inchicore in 1846, and its terminus at Kingsbridge, now Heuston, the same year, putting the last stretch of the Camac into a culvert. " + src("wiki_inch", "wiki"),
     "New Kilmainham was a township of its own from 1867 until it was joined to the city in 1900. " + src("wiki_kil"),
    ])]),
 _h("h-floods-and-today", "Floods and the river today", "1932 to today",
   "Floods in 1932, 1982 and 2011, a flood scheme in the making, and a river that still holds trout.",
   [("Floods", [
     "Houses flooded in Clondalkin in 1932 and again in 1982, and in October 2011 the river burst its banks in Kilmainham. A flood scheme for the whole river is being designed. " + src("mcgill2", "inq_fas"),
     '<p class="xlink"><a href="floods.html">More on the floods page →</a></p>',
    ]),
    ("A living river", [
     "Brown trout live along the whole river, and the councils aim to bring it to good ecological status. " + src("ifi2017", "inq_stories"),
     '<p class="xlink"><a href="wildlife.html">More on the wildlife page →</a></p>',
    ])]),
]
# The slideshow: one stretch of the river (Inchicore and Kilmainham) on old maps, the Camac picked out in light blue.
# Images made from the Dublin Historic Maps copies by the script in project files camac/history-maps.py.
HIST_MAPS = [(f, lab, cap) for f, lab, cap in [
 ("camac-1760-rocque", "1760", "Inchicore and Kilmainham on John Rocque’s map of County Dublin, 1760"),
 ("camac-1816-taylor", "1816", "John Taylor’s map of the environs of Dublin, 1816"),
 ("camac-1831-plan", "1831", "Plan of the city of Dublin, 1831"),
 ("camac-1912-os", "1912", "Ordnance Survey six-inch map, 1912"),
 ("camac-1937-os", "1937", "Ordnance Survey six-inch map, 1937"),
 ("camac-1948-os", "1948", "Ordnance Survey 1:25,000 map, 1948"),
] if os.path.exists(os.path.join(OUT_DIR, "img", "camac", f + ".jpg"))]
def _map_show(maps):
    if not maps:
        return ""
    slides = "".join(f'<figure class="ms-slide{" on" if i == 0 else ""}" id="ms-{i}" data-cap="{esc(cap)}"{"" if i == 0 else " aria-hidden=\"true\""}>'
                     f'<img src="img/camac/{f}.jpg" alt="{esc(cap)}, with the River Camac picked out in light blue" width="1600" height="1145" loading="{"eager" if i == 0 else "lazy"}"></figure>'
                     for i, (f, lab, cap) in enumerate(maps))
    thumbs = "".join(f'<li><a class="ms-thumb" href="img/camac/{f}.jpg" data-i="{i}"{" aria-current=\"true\"" if i == 0 else ""}>'
                     f'<img src="img/camac/{f}-thumb.jpg" alt="" width="320" height="229" loading="lazy"><span>{esc(lab)}</span></a></li>'
                     for i, (f, lab, cap) in enumerate(maps))
    return (f'<section class="map-show" aria-label="Old maps of Inchicore and Kilmainham, 1816 to 1948"><div class="ms-stage">{slides}</div>'
            f'<div class="ms-bar"><p class="ms-cap" aria-live="polite">{esc(maps[0][2])}</p><button class="ms-play" type="button" hidden aria-pressed="false">Pause</button></div>'
            f'<ol class="ms-thumbs">{thumbs}</ol>'
            f'<p class="ms-note">The Camac from Inchicore (left) to Kilmainham and Heuston (right), with the river’s line today picked out in light blue. Maps from <a href="https://www.dublinhistoricmaps.ie/">Dublin Historic Maps</a>, compiled by Brian Hollinshead: Taylor 1816 courtesy of Andrew Bonar-Law; 1831 plan courtesy of Dublin City Library and Archive; 1912 courtesy of Morrough Lacey; 1937 courtesy of OpenStreetMap Ireland and Brian Hollinshead; 1948 courtesy of Morrough Lacey. The older maps are less accurate, so the blue line can sit off the river they show.</p></section>'
            f'<script src="maps.js?v={ASSET_V}" defer></script>')
HISTORY_INDEX = f'''<div class="wrap page"><header class="page-head"><p class="kicker">History · Draft</p><h1>How the Camac worked for Dublin</h1>
<p class="dek">From two early monasteries to the mills, the railway and the flood scheme being designed today. Drawn from the sources on the <a href="sources.html">sources page</a>; where the record is thin we say so, and corrections are always welcome.</p></header>
{_map_show(HIST_MAPS)}
<ol class="tl big">{"".join(f'<li><a href="{h["slug"]}.html"><span class="when">{esc(h["when"])}</span><strong>{esc(h["name"])}</strong><span>{esc(h["teaser"])}</span></a></li>' for h in HISTORY)}</ol></div>'''

# ---- people
def _p(pid, name, dates, tag, paras, links):
    return dict(id=pid, name=name, dates=dates, tag=tag, paras=paras, links=links)
PEOPLE = [
 _p("cronan", "St Crónán Mochua", "died 630", "Founder of Clondalkin",
    ["Crónán Mochua founded the monastery beside the Camac at Clondalkin before his death in 630. Its round tower is the oldest building still standing on the river. " + src("mcgill1", "tower")],
    [("clondalkin.html", "Clondalkin village"), ("h-saints-and-vikings.html", "Saints and Vikings")]),
 _p("maighneann", "St Maighneann", "about 600", "Founder of Kilmainham",
    ["Kilmainham takes its name from St Maighneann’s church, founded by 606 where the Camac meets the Liffey. " + src("wiki_kil")],
    [("kilmainham.html", "Kilmainham"), ("h-saints-and-vikings.html", "Saints and Vikings")]),
 _p("grueber", "Nicholas Grueber", "worked 1716 to 1733", "Gunpowder maker",
    ["Grueber ran gunpowder mills on the Camac near Clondalkin from 1716 until 1733, when an explosion stopped production for a time. " + src("clonmills")],
    [("kilmateed.html", "Kilmateed"), ("h-gunpowder.html", "Gunpowder")]),
 _p("caldbeck", "William Caldbeck", "1700s", "Powder miller and landlord",
    ["Caldbeck had a gunpowder mill on the Camac near where the Mill Shopping Centre now stands, begun in 1782 and wrecked by an explosion in 1787. He also leased the site on which Thomas Seery built the Clondalkin paper mill. " + src("clonmills", "ball")],
    [("clondalkin.html", "Clondalkin village"), ("h-gunpowder.html", "Gunpowder")]),
 _p("seery", "Thomas Seery", "early 1800s", "Paper maker",
    ["Thomas Seery and Son set up the Clondalkin paper mill in the early 19th century. Under later owners it worked, on and off, until 1987. " + src("clonmills")],
    [("clondalkin.html", "Clondalkin village"), ("h-paper-and-flour.html", "Paper, flour and cloth")]),
 _p("mcdonnell", "John McDonnell", "1830s and 1840s", "Paper maker at Saggart",
    ["The Echo says a John McDonnell turned a flour mill at Saggart into a paper mill around 1785. A John McDonnell, of the Saggart paper mills, led the mill owners who dammed the Camac at Aughfarrell in 1836. In 1847 he bought land at Brittas and flooded it to make the Brittas ponds, a store of water for the mills in summer. " + src("echo_swift", "brittas")],
    [("mount-seskin.html", "Mount Seskin and the Slade"), ("saggart.html", "Saggart")]),
 _p("guinness", "Arthur Guinness", "1725 to 1803", "Brewer and flour miller",
    ["The brewer founded the Hibernian Mills beside the Camac at Kilmainham in 1782 to grind flour for the city. His sons ran them as flour millers until they were sold in 1838. " + src("guinness2")],
    [("kilmainham.html", "Kilmainham"), ("h-paper-and-flour.html", "Paper, flour and cloth")]),
 _p("dowling", "Patrick Dowling", "1820s and 1830s", "Chandler and flour merchant",
    ["Dowling took over Kilmainham Mill in 1822 and is listed as a flour merchant in 1836. " + src("niah_mill")],
    [("kilmainham-mill.html", "Kilmainham Mill")]),
 _p("brophy", "William Brophy", "owner from 1867", "Miller at Kilmainham",
    ["Brophy bought Kilmainham Mill in 1867, put in a steam engine in 1868, and in the late 1880s rebuilt the head race and water wheel with iron work by M. Byrne of Dublin. " + src("niah_mill")],
    [("kilmainham-mill.html", "Kilmainham Mill")]),
 _p("kennedys", "Norrin Kennedy and John O’Loughlin Kennedy", "from 1973", "The Weavers Shed",
    ["The Kennedys bought Kilmainham Mill in 1973 and ran it as The Weavers Shed, a woollen mill that did every stage of making cloth, until production stopped in 2000. " + src("wiki_mill")],
    [("kilmainham-mill.html", "Kilmainham Mill")]),
 _p("brady", "Kit Brady", "from 1947", "Machine man at Swift Brook",
    ["Brady started at the Swift Brook paper mill in Saggart in 1947 and was a machine man there for eleven years. His memories of the mill are in South Dublin Libraries’ collection. " + src("swift")],
    [("saggart.html", "Saggart")]),
 _p("keogh", "Tommy Keogh", "1900s", "Paper mill worker",
    ["Keogh worked at the Clondalkin paper mill for over 25 years and remembered that the river ran the colour of whatever paper was being made that week. " + src("inq_stories")],
    [("clondalkin.html", "Clondalkin village")]),
 _p("grattan", "Henry Grattan", "1746 to 1820", "Politician",
    ["The park at Grattan Crescent, once the mill pond for Kilmainham Mill, is named after Grattan, who campaigned for the independence of the Irish parliament. " + src("grattan")],
    [("richmond-park.html", "Richmond Park and Grattan Crescent")]),
 _p("hartnett", "Michael Hartnett", "1941 to 1999", "Poet",
    ["Hartnett stayed in Inchicore when he wrote ‘Inchicore Haiku’ (1984). " + src("plaque_hartnett")],
    [("richmond-park.html", "Richmond Park and Grattan Crescent")]),
 _p("mcgill", "Monica McGill", "today", "Local historian",
    ["McGill’s local history columns in The Echo tell the story of the Camac in Clondalkin, from the monastery to the mills and floods, and are among the main sources for these pages. " + src("mcgill1", "mcgill2")],
    [("clondalkin.html", "Clondalkin village"), ("floods.html", "Floods")]),
]
# Portraits: public domain, shown in black and white. Where no portrait of the person exists,
# a period picture of their place stands in, and the caption says so.
PORTRAITS = {
 "grattan": dict(src="img/camac/people/grattan.jpg", w=360, h=334,
    alt="Portrait of Henry Grattan in a dark coat and white cravat",
    caption="Henry Grattan, painted by Martin Archer Shee. National Gallery of Ireland",
    credit="Wikimedia Commons", source_url="https://commons.wikimedia.org/wiki/File:Portrait_of_Henry_Grattan.jpg", licence="public domain"),
 "cronan": dict(src="img/camac/people/clondalkin-round-tower-1844.jpg", w=240, h=413,
    alt="Engraving of the round tower at Clondalkin above the village street",
    caption="No picture of Crónán survives. This is the round tower of his monastery, drawn by George Petrie, 1844",
    credit="Wikimedia Commons", source_url="https://commons.wikimedia.org/wiki/File:Clondalkin_round_tower_by_Petrie_in_1844.jpg", licence="public domain"),
 "brady": dict(src="img/camac/people/swiftbrook-upper-mill.jpg", w=320, h=243,
    alt="Old photograph of Swiftbrook Upper Mill at Saggart with its chimney shaft",
    caption="No photograph of Kit Brady has been found. This is Swiftbrook Upper Mill, Saggart, where he worked, in an undated photograph from the Mason collection, National Library of Ireland",
    credit="Wikimedia Commons", source_url="https://commons.wikimedia.org/wiki/File:No_41-_Swiftbrook_Upper_Mill,_with_shaft_(33759071911).jpg", licence="no known copyright restrictions"),
}
PORTRAITS["hartnett"] = dict(src="img/camac/photos/hartnett-plaque.jpg", w=240, h=320, alt="Round plaque to the poet Michael Hartnett on a red brick house",
    caption="No photograph of Hartnett is used here. This is the plaque on the house in Inchicore where he stayed", credit="Photo: Mark Finegan", source_url="", licence="December 2026")
def _portrait(pp):
    f = PORTRAITS.get(pp["id"])
    if not f:
        return ""
    return (f'<figure class="portrait"><img src="{f["src"]}" alt="{esc(f["alt"])}" width="{f["w"]}" height="{f["h"]}" loading="lazy" decoding="async">'
            f'<figcaption>{esc(f["caption"])}. {f'<a href="{esc(f["source_url"])}">{esc(f["credit"])}</a>' if f["source_url"] else esc(f["credit"])}, {esc(f["licence"])}.</figcaption></figure>')
PEOPLE = [pp for pp in PEOPLE if pp["id"] in PORTRAITS] + [pp for pp in PEOPLE if pp["id"] not in PORTRAITS]
PEOPLE_PAGE = ('<div class="wrap page"><header class="page-head"><p class="kicker">People · Draft</p><h1>Camac People</h1>'
  '<p class="dek">Saints and powder makers, paper makers and millers, and the people who remember the river: lives that ran alongside the Camac. Each links to the places where their story is told.</p></header>'
  '<nav class="arch-toc" aria-label="People on this page"><ul>' + "".join(f'<li><a href="#{pp["id"]}">{esc(pp["name"])}</a></li>' for pp in PEOPLE) + '</ul></nav>'
  '<div class="page-grid solo"><div class="text">'
  + "".join(f'<section id="{pp["id"]}" class="person"><h2>{esc(pp["name"])}</h2><p class="when">{esc(pp["dates"])} <span>·</span> {esc(pp["tag"])}</p>' + _portrait(pp)
            + "".join(f"<p>{esc(x)}</p>" for x in pp["paras"])
            + '<p class="on-site">On this site: ' + " · ".join(f'<a href="{u}">{esc(t)}</a>' for u, t in pp["links"]) + '</p></section>' for pp in PEOPLE)
  + '</div></div></div>')

# ---- wildlife
WILDLIFE = [
 ("Fish", [
   "Inland Fisheries Ireland surveyed five places on the Camac in September 2017, from Moneenalion Commons near Baldonnel down to Lansdowne Valley. Brown trout were found at every site and were the commonest fish, with young of the year and fish up to three years old. The biggest, 27.2 cm long, was caught in Corkagh Park. " + src("ifi2017"),
   "Minnows, three-spined sticklebacks and lampreys were found too; the lampreys only in Corkagh Park, which had the most fish of all. " + src("ifi2017"),
   "Fish can still live in the river even through the city, which surprised the council’s drainage engineers. " + src("inq_stories"),
   "In the film Ripples on the Camac (2026), the fisheries scientist Ken Whelan and local anglers watch wild brown trout rising on a summer evening in Clondalkin Park. They read the size of each fish from the ring it makes on the water. Most are two-year-olds of about 15 to 16 cm. The next age group is 20 to 22 cm, fish of 30 to 35 cm are about four years old, and a few really big ones are five or six. Each big fish keeps its own favourite spot, its lie, and chases smaller trout away from it. The film makes the point that people elsewhere in Europe pay a lot to fish for wild trout like these. " + src("ripples_film"),
   "The film calls the Camac a limestone brook, like the Rye Water that joins the Liffey at Leixlip: narrow, deeper than it looks and very productive, with enough cover and food for big trout. Trout of six to eight pounds are said to have been taken from it in the past. Much of the Camac is fed by springs, which keep the water cool, so it should cope better with hotter summers than rivers drained for farming. " + src("ripples_film"),
   "Besides trout, the film names eels, three-spined sticklebacks and minnows (the pinkeens children catch). Minnows are not native: they were brought into Ireland in the 1800s and are now a food for the trout. At dusk the trout feed hard on caddisflies coming back to the water to lay their eggs. There are plenty of young fish, a sign that the trout are breeding, even though the riverbed is short of gravel. " + src("ripples_film"),
 ]),
 ("Weirs and fish passage", [
   "The sluices, weirs and weir boards left over from the mills are still in the river, and the film says they now stop fish moving up and down it. Local anglers once put planks across one channel to raise the water, which had dropped to a trickle. The planks help, but fish can’t get past them, and the flow below them is probably too strong for fish in autumn. Whelan suggests new designs that let fish through, and rebuilding the bed as a series of riffles, glides and pools, so that the whole river can breed fish. " + src("ripples_film"),
 ]),
 ("Water quality", [
   "In 2017 the fisheries scientists rated the four sites from Baldonnel to Yellow Meadows as moderate and Lansdowne Valley as poor. Under the EU Water Framework Directive the river is meant to reach good ecological status by 2027. " + src("ifi2017", "inq_stories"),
   "The river carried the waste of the paper mills and of a shoe polish factory on the Long Mile Road for many years. " + src("mcgill1"),
 ]),
 ("White-clawed crayfish", [
   "The native white-clawed crayfish, a protected and globally threatened species, lived in the Camac. In June 2026 crayfish plague, a disease caused by a water mould, was confirmed in the river at Corkagh Park. Earlier outbreaks in Ireland since 2015 have wiped out the crayfish where they struck. " + src("crayfish"),
   "In Ripples on the Camac, Ken Whelan says the Camac had a thriving population of native crayfish, with lots of young. That was remarkable given the river’s history of pollution. He says the plague is almost always fatal, but that populations can recover over time, perhaps over decades. " + src("ripples_film"),
   "Anyone who uses the river is asked to clean, check and dry their boots and gear, and to report dead crayfish to the National Parks and Wildlife Service. " + src("crayfish"),
 ]),
 ("Otters", [
   "A study of Dublin’s rivers for Dublin City Council found many signs of otters on the Dodder and the Tolka, but said the Poddle and the Camac appeared to support far fewer. " + src("otters"),
 ]),
 ("Friends of the Camac", [
   "Friends of the Camac, a local group, worked with the artists Anne Cleary and Denis Connolly and the fisheries scientist Ken Whelan on a short film about the river’s wildlife and heritage west of Clondalkin, ‘Ripples on the Camac’, first shown in Clondalkin in November 2026. " + src("ripples"),
 ]),
]
_WILD_FIG = {"Fish": "richmond-heron", "White-clawed crayfish": "crayfish-plague-sign"}
def _wild_fig(h):
    for f, c in PHOTOS["wildlife"]:
        if _WILD_FIG.get(h) == f:
            return (f'<figure class="fig"><img src="img/camac/photos/{f}.jpg" alt="{esc(c)}" loading="lazy">'
                    f'<figcaption>{esc(c)}. {PHOTO_CREDIT}</figcaption></figure>')
    return ""
WILDLIFE_PAGE = (f'<article class="wrap page"><header class="page-head"><p class="kicker">Nature · Draft</p><h1>Wildlife of the Camac</h1>'
  f'<p class="dek">Brown trout from Baldonnel to Drimnagh, lampreys in Corkagh Park, and a crayfish under threat.</p></header>'
  f'<aside class="brief"><strong>In brief</strong><p>For a river that worked so hard, the Camac is still full of life. Brown trout live along it, the councils are working to improve its water, and local people have formed a group to look after it.</p></aside>'
  f'<div class="page-grid solo"><div class="text">'
  + "".join(f'<section id="w-{i}"><h2>{esc(h)}</h2>' + "".join(f"<p>{esc(p)}</p>" for p in ps) + _wild_fig(h) + '</section>' for i, (h, ps) in enumerate(WILDLIFE))
  + '</div></div></article>')

# ---- media
MEDIA = [
 ("Films and radio", [
  ("Ripples on the Camac (2026), watch on Vimeo", "https://vimeo.com/1229483549", "A 15-minute film about the river’s wildlife and heritage in Clondalkin, by Anne Cleary and Denis Connolly (School of Looking) with the fisheries scientist Ken Whelan and Friends of the Camac."),
  ("The River Camac (2025), watch on YouTube", "https://www.youtube.com/watch?v=6tGN8wOPD8c", "Clondalkin Camera Club’s 6-minute film on the river’s history and its place in Clondalkin; best photography, Irish Photographic Federation national audio-visual competition 2025."),
  ("Industry by the River: Kilmainham Mills Dublin", "https://arcadefilm.com/work/documentary/kilmainham", "A 25-minute documentary by Arcade Film for Dublin City Council Culture Company, built on oral histories of the mill. Shown at screenings only; the makers’ page has a short trailer."),
  ("The Press, The Pubs, The Camac: The Dublin of Con Houlihan (Three Castles Burning podcast, 2021)", "https://threecastlesburning.libsyn.com/the-press-the-pubs-the-camac-the-dublin-of-con-houlihan", "Donal Fallon on Houlihan’s Dublin: the Evening Press, St Patrick’s Athletic, his pubs and the Camac."),
  ("Castle Island Colossus: Remembering Con (Three Castles Burning, 2025), watch on YouTube", "https://www.youtube.com/watch?v=EEM7QIxviS0", "Recorded at the Mansion House. Includes Houlihan’s walk down Kilmainham Lane and his spot on the Camac Terrace at Richmond Park."),
  ("Clondalkin Anglers Association film (late 1950s to early 1960s)", "https://www.sdcc.ie/en/events/popular-events/remembering-the-clondalkin-anglers-association.html", "Heritage film by Joe O’Connor and Vincent Hart, shown by Friends of the Camac in August 2026. Not online."),
  ("Is there any future for Clondalkin Paper Mills? (RTÉ Archives)", "https://www.rte.ie/archives/2016/1222/840693-clondalkin-paper-mills-under-threat", "Television report on the threatened paper mill."),
  ("Clondalkin mill sit-in (RTÉ Archives)", "https://www.rte.ie/archives/2017/0124/847281-clondalkin-mill-sit-in", "News report on the workers’ occupation of the paper mill in 1982."),
 ]),
 ("Articles", [
  ("In Inchicore, sharing stories of the Camac river (Dublin Inquirer)", "https://www.dublininquirer.com/in-inchicore-sharing-stories-of-the-camac-river/", "Local memories of the river: the paper mill, the culverts and the Golden Bridge."),
  ("Planned flood defences along the Camac (Dublin Inquirer, April 2024)", "https://www.dublininquirer.com/planned-flood-defences-would-protect-homes-and-businesses-along-the-camac-in-bluebell-inchicore-and-kilmainham/", "The flood scheme’s options."),
  ("With no plan for Kilmainham Mill, council’s restoration of it is “in abeyance” (Dublin Inquirer)", "https://www.dublininquirer.com/with-no-plan-for-kilmainham-mill-councils-restoration-of-it-is-in-abeyance/", ""),
  ("Restoration works on Kilmainham Mill begin (Dublin People)", "https://dublinpeople.com/?p=41778", ""),
  ("Kilmainham Mills decision to be appealed (The Irish Times)", "https://www.irishtimes.com/news/kilmainham-mills-decision-to-be-appealed-1.1147694", ""),
  ("Monica McGill: The Camac played a central part from early Celtic Christian times (The Echo)", "https://www.echo.ie/?p=153048", ""),
  ("Monica McGill on the Camac and its floods (The Echo)", "https://www.echo.ie/?p=174188", ""),
  ("Point in Time: The fight to save the Mill (The Echo)", "https://www.echo.ie/?p=131764", "The Clondalkin paper mill campaign."),
  ("This week in 1982: Clondalkin Paper Mill occupation (The Echo)", "https://www.echo.ie/?p=96071", ""),
  ("Rewind: Swiftbrook Paper Mills (The Echo)", "https://www.echo.ie/?p=119532", ""),
  ("Ardagh calls on government to speed up Camac flood alleviation scheme (Dublin People, December 2025)", "https://dublinpeople.com/news/southside/articles/2025/12/10/aradagh-flood-scheme", ""),
 ]),
 ("Writing and exhibitions", [
  ("Con Houlihan on the Camac and Kilmainham Lane (Three Castles Burning, Instagram)", "https://www.instagram.com/p/DP9ljedDOB9/", "Donal Fallon quotes Houlihan on his walks to Richmond Park, the Camac and the Old Royal Oak."),
  ("The Dublin Pub by Donal Fallon (The Irish Times extract, October 2025)", "https://www.irishtimes.com/food/drink/2025/10/19/dublin-pubs-book-donal-fallon-con-houlihan-john-b-keane-palace-bar-grogans-flowing-tide/", ""),
  ("River Camac exhibition, Small Changes, Inchicore (March 2026)", "https://www.instagram.com/p/DVPGhh4DN-e/", "Work by UCD landscape architecture students with Inchicore Environmental."),
  ("School of Looking: Catchments, the River Camac", "https://www.schooloflooking.org/CATCHMENTS/Camac.html", "The artists’ project page: film, field trips with Clonburris NS and a writing walk with the poet Colm Keegan."),
 ]),
 ("Libraries and archives", [
  ("South Dublin Libraries local studies (Source)", "https://source.southdublinlibraries.ie/", "Photographs and documents on the Clondalkin and Saggart mills."),
  ("The Mills of South Dublin County (Ask About Ireland)", "https://askaboutireland.ie/reading-room/history-heritage/built-heritage-1700-today/the-mills-of-south-dublin", ""),
 ]),
]
MEDIA_PAGE = ('<div class="wrap page narrow"><header class="page-head"><p class="kicker">Media · Draft</p><h1>The Camac in film, radio and print</h1>'
  '<p class="dek">Films, archive reports and articles about the River Camac.</p></header>'
  + "".join(f'<section><h2>{esc(h)}</h2><ul class="links">' + "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a>' + (f': {esc(d)}' if d else "") + '</li>' for t, u, d in items) + '</ul></section>' for h, items in MEDIA)
  + '<p class="note">Know of a film, programme or article about the Camac? Email <a href="mailto:hello@poddle.ie">hello@poddle.ie</a>.</p></div>')

# ---- planning files along the river (national planning applications map, read 28 Dec 2026; appeal files from An Coimisiún Pleanála)
PLANNING = json.load(open(os.path.join(RIVER_DIR, "planning.json"), encoding="utf-8"))
_STOP_NAME = {s["slug"]: s["name"] for s in STOPS}
_plan_rows = ""
for _slug in [s["slug"] for s in STOPS]:
    fs = [f for f in PLANNING if f["stop"] == _slug]
    if not fs:
        continue
    _plan_rows += f'<h2 id="p-{_slug}"><a href="{_slug}.html">{esc(_STOP_NAME[_slug])}</a></h2>'
    for f in fs:
        links = []
        if f["acp"]:
            links.append(f'<a href="https://www.pleanala.ie/en-ie/case/{f["acp"]}" rel="noopener">Appeal file, An Coimisiún Pleanála →</a>')
        links.append(f'<a href="map.html?mill={f["id"]}">Show on the map →</a>')
        _plan_rows += (f'<section class="plan-item" id="{f["id"]}"><h3>{esc(f["name"])}</h3><p class="when">{esc(f["ref"])} <span>·</span> {esc(f["date"])}</p>'
                       f'<p>{esc(f["what"])}</p><p>{esc(f["why"])}</p><p class="xlink">{" ".join(links)}</p></section>')
PLANNING_PAGE = (f'<div class="wrap page narrow"><header class="page-head"><p class="kicker">Planning files · Draft</p><h1>What the planning files say about the Camac</h1>'
  f'<p class="dek">Planning applications on the river’s banks, from Mount Seskin to Kilmainham: what was proposed, what was decided, and what the files tell us about the river.</p></header>'
  f'<p>These are {len(PLANNING)} of the applications whose sites touch the river, chosen for what they say about it. Most come from the national planning applications map; where a case went to appeal, the inspector’s report was read for facts about the river. Their outlines are on the <a href="map.html">map</a> (switch on “Planning files”).</p>'
  + _plan_rows +
  '<p class="note">Site outlines and details: national planning applications map (Department of Housing, Local Government and Heritage), Dublin City Council records from 2019 and South Dublin County Council records. Appeal decisions: An Coimisiún Pleanála (formerly An Bord Pleanála).</p></div>')

# ---- floods
FLOODS_LIST = [
 ("1932", "Some houses in Clondalkin flooded.", "mcgill2"),
 ("1982", "Severe flooding across Dublin after hours of heavy rain, Clondalkin included.", "mcgill2"),
 ("August 1986", "Hurricane Charley damaged the old stone bridge by the Oilmills in Corkagh Park.", "echo_oil"),
 ("October 2011", "The Camac burst its banks in Kilmainham, flooding Lady’s Lane, Kearn’s Place and Shannon Terrace.", "inq_fas"),
 ("2021", "Flooding in the Clondalkin area.", "mcgill1"),
 ("Recurring", "The Office of Public Works’ flood records list recurring flooding from the Camac at Goldenbridge, in Inchicore (record 668, no date given).", "plan_4392"),
]
# Killeen Road daily means, 1996 to 2026, saved by hand from EPA HydroNet (see scripts/camac_daymean.py).
# Drawn here as a static SVG: the highest daily mean in each week, with a break wherever days are missing.
KILLEEN = json.load(open(os.path.join(RIVER_DIR, "killeen-daymean.json"), encoding="utf-8"))

def _killeen_svg():
    from datetime import date
    days = [(date.fromisoformat(d), v, q) for d, v, q in KILLEEN["days"]]
    d0, d1 = days[0][0], days[-1][0]
    W, H, L, R, T, B = 760, 300, 44, 12, 14, 26
    lo, hi = 0.5, 1.4
    span = (d1 - d0).days
    x = lambda d: L + (W - L - R) * (d - d0).days / span
    y = lambda v: T + (H - T - B) * (hi - v) / (hi - lo)
    weeks = {}
    for d, v, q in days:
        k = (d - d0).days // 7
        if k not in weeks or v > weeks[k][1]:
            weeks[k] = (d, v)
    segs, cur, prev = [], [], None
    for k in sorted(weeks):
        if prev is not None and k - prev > 1:
            segs.append(cur); cur = []
        cur.append(weeks[k]); prev = k
    segs.append(cur)
    line = " ".join("M" + " L".join(f"{x(d):.1f} {y(v):.1f}" for d, v in s) for s in segs if s)
    grid = "".join(f'<line class="g" x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}"/>'
                   f'<text class="yl" x="{L - 6}" y="{y(v) + 4:.1f}">{v:.1f}</text>' for v in (0.6, 0.8, 1.0, 1.2, 1.4))
    yrs = "".join(f'<line class="t" x1="{x(date(yr, 1, 1)):.1f}" x2="{x(date(yr, 1, 1)):.1f}" y1="{H - B}" y2="{H - B + 4}"/>'
                  f'<text class="xl" x="{x(date(yr, 1, 1)):.1f}" y="{H - 6}">{yr}</text>' for yr in range(2000, d1.year + 1, 5))
    peaks = [("2015-12-26", "26 Dec 2015", -6, "end"), ("2020-02-09", "9 Feb 2020", 6, "start")]
    byd = {d.isoformat(): v for d, v, q in days}
    marks = "".join(f'<circle class="pk" cx="{x(date.fromisoformat(d)):.1f}" cy="{y(byd[d]):.1f}" r="3.5"/>'
                    f'<text class="pl" text-anchor="{a}" x="{x(date.fromisoformat(d)) + dx:.1f}" y="{y(byd[d]) + 4:.1f}">{lab}: {byd[d]:.2f} m</text>'
                    for d, lab, dx, a in peaks)
    return (f'<svg viewBox="0 0 {W} {H}" class="history-chart" role="img" aria-label="Daily mean water level at Killeen Road '
            f'from {d0.year} to {d1.year}, mostly between 0.6 and 0.8 metres, with the highest day, 1.33 metres, on 26 December 2015">'
            f'{grid}{yrs}<path class="l" d="{line}"/>{marks}</svg>')

def _fmt(d):
    from datetime import date
    d = date.fromisoformat(d)
    return f"{d.day} {d.strftime('%B')} {d.year}"

KILLEEN_FIG = (f'<figure class="history">{_killeen_svg()}<figcaption>Daily mean water level at Killeen Road, '
               f'{_fmt(KILLEEN["first"])} to {_fmt(KILLEEN["last"])}, in metres above the gauge’s staff zero '
               f'(44.169 m above sea level, Malin datum); each point is the highest daily mean in that week, and gaps are days with no reading. '
               f'Data: South Dublin County Council via <a href="https://epawebapp.epa.ie/Hydronet/#09035" target="_blank" rel="noopener noreferrer">EPA HydroNet</a>, '
               f'<a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener noreferrer">CC BY 4.0</a>; '
               f'downloaded 1 January 2027. Recent readings are provisional.</figcaption></figure>')

_fl = "".join(f'<li><strong>{esc(d)}</strong> {esc(t)} {src(k)}</li>' for d, t, k in FLOODS_LIST)
FLOODS = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Draft · not public yet</p><h1>Floods on the Camac</h1>
<p class="dek">A fast river squeezed into pipes and culverts, and the scheme to protect nearly a thousand homes.</p></header>
<h2>Why it floods</h2>
<p>The Camac falls quickly from the hills, and in many places it has been forced into pipes and culverts that are too small, and under bridges whose headroom was lowered. In heavy rain debris catches in these narrow openings and the water backs up. {src("mcgill2")}</p>
<h2>Known floods</h2>
<ul>{_fl}</ul>
<h2>Thirty years of river levels</h2>
<p>There is one gauge on the Camac: the Killeen Road station (number 09035), by the Toyota Ireland premises between Clondalkin and Bluebell. South Dublin County Council runs it and the EPA publishes its readings on HydroNet. The Office of Public Works’ waterlevel.ie has no Camac station, and an older gauge at Clondalkin stopped recording in 1984.</p>
<p>Most of the time the river sits between about 0.6 and 0.8 metres on the gauge. The spikes are the floods: the highest day in the record is 26 December 2015, when the daily mean reached 1.33 metres. A daily mean smooths out the peak of a flood, which can last only a few hours, so the water went higher than the chart shows. Some of the gaps are floods too: in November 2000 the river rose over the recorder itself. <a href="https://epawebapp.epa.ie/Hydronet/#09035" target="_blank" rel="noopener noreferrer">EPA HydroNet, station 09035</a></p>
{KILLEEN_FIG}
<p class="note">For today’s level, see <a href="https://epawebapp.epa.ie/Hydronet/#09035" target="_blank" rel="noopener noreferrer">the gauge on EPA HydroNet</a>. Not a flood warning: for warnings, check <a href="https://www.met.ie/warnings" target="_blank" rel="noopener noreferrer">Met Éireann</a>.</p>
<h3>The gauge at Killeen Road</h3>
<p>The gauge was built in January 1996 and has recorded the river since 27 March 1996. A concrete weir, 7.1 metres wide, holds the water at a steady level so that the height over its crest gives the flow, and a recorder in the small tower on the bank logs the level. A staff gauge, a painted scale in the water, lets the readings be checked by eye. <a href="https://epawebapp.epa.ie/Hydronet/#09035" target="_blank" rel="noopener noreferrer">EPA HydroNet, station 09035</a></p>
<p>The station’s notes record three big floods. In Hurricane Charley, in August 1986, before the gauge was built, debris marks showed the river about 1.5 metres up a temporary staff gauge by the Toyota security hut. In the floods of 9 April 1998 and 5 to 6 November 2000, debris caught on a trash screen just downstream and backed the water up; in November 2000 the river rose over the top of the recorder station. <a href="https://epawebapp.epa.ie/Hydronet/#09035" target="_blank" rel="noopener noreferrer">EPA HydroNet, station 09035</a></p>
<div class="fig-grid thumbs"><figure class="fig"><a class="zoom" href="img/camac/gauge/killeen-weir.jpg"><img class="th" src="img/camac/gauge/killeen-weir.jpg" alt="The gauging weir at Killeen Road, with the recorder tower on the bank" width="352" height="264" loading="lazy"></a><figcaption>The gauging weir at Killeen Road, with the recorder tower on the bank. Photo: EPA HydroNet, station 09035.</figcaption></figure><figure class="fig"><a class="zoom" href="img/camac/gauge/killeen-weir-flow.jpg"><img class="th" src="img/camac/gauge/killeen-weir-flow.jpg" alt="Water running over the weir crest" width="352" height="264" loading="lazy"></a><figcaption>Water running over the weir crest. Photo: EPA HydroNet, station 09035.</figcaption></figure><figure class="fig"><a class="zoom" href="img/camac/gauge/killeen-staff-gauge.jpg"><img class="th" src="img/camac/gauge/killeen-staff-gauge.jpg" alt="The recorder tower and the staff gauge, the painted scale used to check the readings" width="352" height="264" loading="lazy"></a><figcaption>The recorder tower and the staff gauge, the painted scale used to check the readings. Photo: EPA HydroNet, station 09035.</figcaption></figure><figure class="fig"><a class="zoom" href="img/camac/gauge/killeen-gauge-hut.jpg"><img class="th" src="img/camac/gauge/killeen-gauge-hut.jpg" alt="The recorder tower, with the business park behind" width="352" height="264" loading="lazy"></a><figcaption>The recorder tower, with the business park behind. Photo: EPA HydroNet, station 09035.</figcaption></figure><figure class="fig"><a class="zoom" href="img/camac/gauge/killeen-gauge-river.jpg"><img class="th" src="img/camac/gauge/killeen-gauge-river.jpg" alt="The Camac at the gauge" width="352" height="264" loading="lazy"></a><figcaption>The Camac at the gauge. Photo: EPA HydroNet, station 09035.</figcaption></figure></div>
<h2>The flood scheme</h2>
<p>South Dublin County Council and Dublin City Council are working on a flood scheme for the whole river, from Mount Seskin to the Liffey. In April 2024 the council’s engineers said a 1 in 100 year flood would put 841 homes and 141 other buildings at risk today, and 1,352 homes and 200 other buildings if rainfall rises by a fifth by 2100. {src("inq_fas")}</p>
<p>The options shown then were: flood storage in Corkagh Park and Yellow Meadows and two dams in Lansdowne Valley Park; the same with flood walls at Labre Park, Bluebell Avenue, Turvey Park and Old Kilmainham; or storage at the Saggart lakes with walls at Ballymount, Gallanstown and Goldenbridge. The councils hoped to apply for planning in 2025. {src("inq_fas")}</p>
<p>By December 2025 the scheme was delayed by problems with the hydraulic model and was still being designed, with no start date. It was then costed at €50 million, to protect about 413 properties. {src("ardagh")}</p>
<p><a href="https://camacfas.ie/">The scheme’s own website</a> has the latest news. Several planning applications by the river have been refused until the scheme is built: see <a href="planning.html">what the planning files say</a>.</p>
</div>'''

# ---- sources

# ---- sources, laid out as on the Poddle's sources page
_MAPSRC = ["map_rocque", "map_taylor", "map_dcla1908", "map_os1912", "map_os1937"]
_ONLINE = ["wiki", "wiki_kil", "wiki_inch", "wiki_mill", "lansdowne", "grattan", "tower", "brittas", "drimcastle", "bowlane", "guinness2", "hibernia", "logainm_robin"]
_HERITAGE = ["day_fruitfield", "lewis_drim", "lewis_clon", "lewis_kil", "lewis_sag", "niah_holly", "exc_drim", "sweeney", "niah_oil", "ruins_oil", "ball", "niah_mill", "niah_gold", "swift", "clonmills", "corkagh", "bluebell", "drimres", "thack"]
_NEWS = ["boards_lambs", "echo_heritage", "echo_oilfund", "mcgill1", "mcgill2", "echo_swift", "echo_oil", "inq_fas", "inq_stories", "inq_lansdowne", "ardagh", "otters", "crayfish", "ripples"]
_LOCALHIST = ["joyce20", "joyce21", "joyce22", "joyce33", "ball_drim", "jackson1950", "obrennan1940", "brittas_hist", "corkagh_blog", "thack_talk", "ehd_thack", "ih_bow"]
_HERITAGE += ["niah_kilbr", "exc_kearns"]
_NEWS += ["mcnally_well"]
_ONLINE += ["wiki_heuston"]
_HERITAGE += ["dia_wood", "niah_heuston", "niah_quay", "ballyknockan"]
_MAPSRC += ["map_rocque1756"]
_LOCALHIST += ["jacob1944"]
_LOCALHIST += ["barrow1985", "odea1965", "barrow1983", "jacob1945", "dhr1964"]
_REPORTS = ["ifi2017", "camacfas", "lca", "plan_4392", "courtney_parkgate", "dart_fra"]
_HERITAGE += ["aai_corkagh_house", "aai_corkagh_people", "archiseek_corkagh", "wiki_corkagh"]
_NEWS += ["echo_corkagh", "newsgroup_downshire"]
_LOCALHIST += ["porter1912"]
_FILMS = ["ripples_film", "sol_camac", "ccc_film", "cleancoasts", "anglers_event", "arcade_mill", "dfh_mill", "tcb_mill", "houlihan", "fallon_pub", "tcb_con", "tcb_colossus", "ucd_exhib", "nli_mason_wheel", "nli_mason_saggart", "nli_morgan_clond", "bfa_clond", "sdl_wheel"]
_SIGNS = ["panel_clondalkin", "plaque_kearns", "plaque_mill", "plaque_hartnett"]
def _ul(keys):
    return '<ul class="links plain">' + "".join(f'<li><a href="{SOURCES[k][1]}" rel="noopener">{esc(SOURCES[k][0])}</a></li>' if SOURCES[k][1] else f'<li>{esc(SOURCES[k][0])}</li>' for k in keys) + '</ul>'
assert set(_ONLINE + _HERITAGE + _LOCALHIST + _NEWS + _REPORTS + _SIGNS + _MAPSRC + _FILMS) == set(SOURCES), set(SOURCES) - set(_ONLINE + _HERITAGE + _LOCALHIST + _NEWS + _REPORTS + _SIGNS + _MAPSRC + _FILMS)
SOURCES_PAGE = f'''<div class="wrap page narrow"><header class="page-head"><p class="kicker">Sources · Draft</p><h1>Sources</h1>
<p class="dek">Maps, reports and articles about the River Camac, and the books still to read.</p></header>
<section><h2>Reference and encyclopedia</h2>{_ul(_ONLINE)}</section>
<section><h2>Heritage records and local studies</h2>{_ul(_HERITAGE)}</section>
<section><h2>Local history books, journals and groups</h2>{_ul(_LOCALHIST)}</section>
<section><h2>Newspapers and news</h2>{_ul(_NEWS)}</section>
<section><h2>Films, social media and exhibitions</h2>{_ul(_FILMS)}</section>
<section><h2>Reports and surveys</h2>{_ul(_REPORTS)}</section>
<section><h2>Plaques and signs on the river</h2>{_ul(_SIGNS)}</section>
<section><h2>Maps</h2>{_ul(_MAPSRC)}<ul class="links plain"><li>River line: © OpenStreetMap contributors.</li>
<li>Old maps on the <a href="map.html">map</a> and the <a href="history.html">history page</a>: copies of maps from <a href="https://www.dublinhistoricmaps.ie/">Dublin Historic Maps</a>, compiled by Brian Hollinshead, with the courtesy lines given there.</li></ul></section>
<section><h2>Planning files</h2><p>National planning applications map (Department of Housing, Local Government and Heritage) and inspectors’ reports from An Coimisiún Pleanála, listed on the <a href="planning.html">planning page</a>.</p></section>
<section><h2>Still to read</h2><ul class="links plain"><li>Joseph W. Doyle, Ten Dozen Waters: The Rivers and Streams of County Dublin, and P. G. Hoare (1976) on the Slade meltwater channel, as cited by Wikipedia</li>
<li>South Dublin Libraries’ local studies: the Swiftbrook and Clondalkin paper mill histories</li>
<li>Dublin City Library and Archive: Kilmainham Township minutes (1868 to 1900), sewer and culvert maps for Kilmainham, Inchicore and Heuston, and reports on the Camac floods</li>
<li>Dublin City Council, Kilmainham Mill conservation plan (2002)</li>
<li>Old Dublin Society, Dublin Historical Record: articles on Kilmainham, Inchicore and Clondalkin (on JSTOR, needs a sign-in)</li>
<li>Dermot Looney, Saints Rising (St Patrick’s Athletic and Inchicore), and the Three Castles Burning podcast episode on it (November 2022)</li></ul></section></div>'''

# ---- map: the same map code as the Poddle map (map.js): river line, 12 stops, planning files and old maps.
# river.json: OpenStreetMap ways named "Camac" (fetched 27 Dec 2026), plus the unnamed stream that links the
# Mount Seskin headwater to them near Brittas, joined source to mouth and simplified to about 4 m; t=1 where OSM marks it as a tunnel or culvert of 60 m or more.
# Old maps: our own copies of the Dublin Historic Maps tiles along the Camac (img/dhm-camac/<map>-<sheet>/, zoom 12-17,
# made 28 Dec 2026 by the script in project files camac/fetch-dhm-tiles.py), using the Poddle's list of maps (DHMAPS).
RIVER_LINE = json.load(open(os.path.join(RIVER_DIR, "river.json"), encoding="utf-8"))
STOPS_JS = [dict(n=s["n"], slug=s["slug"], name=s["name"], place=s["place"], teaser=s["brief"], lat=s["lat"], lon=s["lon"]) for s in STOPS]
_dh = []
for i, m in enumerate(DHMAPS):
    tiles = []
    for j in range(5):   # sheet numbers as in the original DHMAPS list (the fetch script used them)
        d = f"img/dhm-camac/{i}-{j}"
        if os.path.isdir(os.path.join(OUT_DIR, d)):
            zs = sorted(int(z) for z in os.listdir(os.path.join(OUT_DIR, d)))
            # "../": map.js loads these from /camac/map.html, and in_folder() only fixes HTML attributes, not DATA
            tiles.append(dict(url="../" + d + "/{z}/{x}/{y}.webp", minNativeZoom=zs[0], maxNativeZoom=zs[-1]))
    if tiles:
        _dh.append(dict(name=m["name"], short=m["short"], tiles=tiles))
# All the Dublin Historic Maps layers are offered (Mark, 31 Dec 2026); map.js sorts them by year.

# Mill sites (simple pins, as on the Poddle map): positions approximate unless said otherwise.
MILLS = [
 ("Swift Brook paper mill, Saggart", 53.280046, -6.450323, "Paper mill from the mid-1700s to 1971, making paper for banknotes and stamps. Pin at the centre of the Millrace estate built on the mill lands, so approximate.", "saggart"),
 ("Kilmateed gunpowder mills", 53.30527, -6.42275, "Remains of four gunpowder mills and two mill ponds (1716 to 1815). Approximate site.", "kilmateed"),
 ("Fairview Oil Mills, Corkagh Park", 53.317254, -6.411174, "Water-powered linseed oil mill of the mid-1800s, now ruinous, with works under way in December 2026.", "corkagh"),
 ("Clondalkin paper mill", 53.32343, -6.39484, "Paper mill from the early 1800s to 1987, where the Mill Shopping Centre is now. Approximate site.", "clondalkin"),
 ("Kilmainham Mill", 53.34136, -6.30658, "Flour mill of about 1800 to 1820, later a woollen mill, working until 2000.", "kilmainham-mill"),
]
# Our own Ordnance Survey overlays (the Poddle map's year buttons). Fitted from photographs of the Poddle's sheets,
# so for now they reach the Camac only at Kilmainham and Heuston; more sheets would come from a library visit.
_OLD = [dict(m, img=[["../" + f, b] for f, b in m["img"]]) for m in OLDMAPS if m["name"] in ("c.1890", "1907–11")]
_PLAN_JS = [{k: f[k] for k in ("id", "ref", "council", "name", "addr", "lat", "lon", "date", "what", "why", "page", "outline", "approx", "acp")} for f in PLANNING]
MAPDATA = json.dumps(dict(river=RIVER_LINE, riverName="The Camac", trimPanel=True, fitRiver=True, stops=STOPS_JS, oldmaps=_OLD, dhmaps=_dh, planning=_PLAN_JS,
                          portals=dict(DCC="https://planning.agileapplications.ie/dublincity", SDCC="https://sdcc.ie/en/services/planning-building-control/online-planning/", ACP="https://www.pleanala.ie/en-ie/case/"),
                          mills=MILLS, works=[], gauges=[]), ensure_ascii=False)
MAP = ('<div class="wrap page"><header class="page-head"><p class="kicker">Map · Draft</p><h1>The Camac on today’s map</h1>'
 '<p class="dek">The river from Mount Seskin to the Liffey at Heuston, with the twelve walk stops, the planning files along its banks, and old maps underneath if you want them. Use the panel to choose what to show.</p></header>'
 '<div class="map-shell"><div id="map" role="region" aria-label="Map of the River Camac"></div>'
 '<div id="layers" class="map-panel" aria-label="Choose what to show on the map"></div></div>'
 '<details class="map-notes note" id="map-notes"><summary>How the line was drawn, and where the old maps come from</summary>'
 '<p>Old maps: choose a map from the list at the top right of the map to lay it under the river line, use the slider to fade it, and press Today to take it away. They are copies of maps from ' + DHM_LINK + ', compiled by Brian Hollinshead, who scanned and fitted them to today’s streets with other collectors and libraries. We keep copies only for the area around the river. Shown with thanks: '
 + '; '.join(m["name"] + (' (courtesy ' + m["courtesy"] + ')' if m["courtesy"] else '') for m in DHMAPS if any(d["name"] == m["name"] for d in _dh))
 + '. Some cover only part of the river, and the older surveys are less accurate.</p>'
 '<p>The c.1890 and 1907–11 Ordnance Survey sheets in the list were fitted for this site from photographs, and so far reach the Camac only at Kilmainham and Heuston. ' + ' '.join(m['credit'] + '.' for m in _OLD) + '</p>'
 '<p>Mill sites: from the sources on the stop pages; most positions are approximate.</p>'
 '<p>Planning files: site outlines from the national planning applications map; see <a href="planning.html">what the planning files say</a>.</p>'
 '<p>River line © OpenStreetMap contributors. From its source on Mount Seskin the line follows the stream that OpenStreetMap names Camac, then an unnamed stretch past the ponds near Brittas where the named river begins. Short culverts under roads are drawn as open river. The Kilmateed pin is approximate.</p>'
 '</details>'
 '<noscript><p>The map needs JavaScript. The stops are also listed on the <a href="walk.html">river walk page</a>.</p></noscript></div>'
 '<link rel="stylesheet" href="vendor/leaflet.css">'
 '<script src="vendor/leaflet.js"></script>'
 '<script>const DATA = ' + MAPDATA + ';</script>'
 '<script src="mapsafe.js?v=' + ASSET_V + '"></script><script src="flow.js?v=' + ASSET_V + '"></script><script src="map.js?v=' + ASSET_V + '"></script>')

# ---- pages
PAGES = [
 ("index", "The River Camac, Dublin (draft)", "Draft of a poddle.ie section on the River Camac, from Mount Seskin to the Liffey at Heuston.", HOME),
 ("walk", "The river walk · River Camac (draft)", "Walk the River Camac in twelve stops, from Mount Seskin through Saggart, Clondalkin and Inchicore to the Liffey at Heuston.", WALK),
 ("map", "Map of the River Camac (draft)", "Map of the River Camac, with the walk stops, planning files and old maps.", MAP),
 ("history", "History · River Camac (draft)", "How the River Camac worked for Dublin, from early monasteries to mills, the railway and the flood scheme.", HISTORY_INDEX),
 ("people", "Camac People (draft)", "The people whose lives ran alongside the River Camac.", PEOPLE_PAGE),
 ("wildlife", "Wildlife of the Camac (draft)", "Brown trout, lampreys and the white-clawed crayfish: wildlife of the River Camac.", WILDLIFE_PAGE),
 ("media", "The Camac in film and print (draft)", "Films, archive reports and articles about the River Camac.", MEDIA_PAGE),
 ("floods", "Floods on the River Camac (draft)", "Known floods on the River Camac and the flood scheme for the river.", FLOODS),
 ("planning", "Planning files · River Camac (draft)", "Planning applications along the River Camac and what they say about the river.", PLANNING_PAGE),
 ("sources", "Sources for the Camac pages (draft)", "Where the facts on the Camac pages of poddle.ie come from.", SOURCES_PAGE),
]
for _i, _s in enumerate(STOPS):
    _prev = (STOPS[_i - 1]["slug"], STOPS[_i - 1]["name"]) if _i else None
    _next = (STOPS[_i + 1]["slug"], STOPS[_i + 1]["name"]) if _i + 1 < len(STOPS) else None
    _pl = [f for f in PLANNING if f["stop"] == _s["slug"]]
    if _pl:
        _s["after"] = ('<section class="watch plan"><h2>From the planning files</h2><ul>' + "".join(
            f'<li><a href="planning.html#{f["id"]}">{esc(f["name"])}</a> ({esc(f["ref"])})</li>' for f in _pl) + '</ul></section>')
    _body = article(_s, f'Stop {_s["n"]} of {len(STOPS)} <span>·</span> {esc(_s["place"])} <span>·</span> Draft', _prev, _next, ("walk.html", "The river walk"), top_nav=True)
    PAGES.append((_s["slug"], f'{_s["name"]} · River Camac (draft)', _s["teaser"], _body))
for _i, _h in enumerate(HISTORY):
    _prev = (HISTORY[_i - 1]["slug"], HISTORY[_i - 1]["name"]) if _i else None
    _next = (HISTORY[_i + 1]["slug"], HISTORY[_i + 1]["name"]) if _i + 1 < len(HISTORY) else None
    _body = article(_h, f'History <span>·</span> {esc(_h["when"])} <span>·</span> Draft', _prev, _next, ("history.html", "History"))
    _body = _body.replace("<span>Upstream</span>", "<span>Earlier</span>").replace("<span>Downstream</span>", "<span>Later</span>")
    PAGES.append((_h["slug"], f'{_h["name"]} · River Camac (draft)', _h["teaser"], _body))


# ---- footnotes (31 Dec 2026): each src() marker becomes a small raised number linking to a
# numbered list of sources at the foot of the page, each with its link. Numbers go by first use on
# the page, so a source cited three times keeps one number.
_FN = re.compile(r"\s*\[\[fn:([a-z0-9_,]+)\]\]")
def footnotes(body):
    order, seen = [], {}
    def sup(m):
        out = []
        for k in m.group(1).split(","):
            if k not in seen:
                order.append(k); seen[k] = len(order)
            n = seen[k]
            out.append(f'<a href="#fn-{n}" title="{esc(SOURCES[k][0])}">{n}</a>')
        return '<sup class="fn">' + '<span class="fn-sep">,</span>'.join(out) + '</sup>'
    body = _FN.sub(sup, body)
    if not order:
        return body
    def item(n, k):
        t, u = SOURCES[k]
        t = f'<a href="{u}" rel="noopener">{esc(t)}</a>' if u else esc(t)
        return f'<li id="fn-{n}">{t}</li>'
    notes = ('<section class="fn-notes" aria-labelledby="fn-h"><h2 id="fn-h">Sources</h2><ol>'
             + "".join(item(i + 1, k) for i, k in enumerate(order))
             + '</ol><p class="note">All sources for the Camac pages are on the <a href="sources.html">sources page</a>.</p></section>')
    if "<!--NOTES-->" in body:
        return body.replace("<!--NOTES-->", notes)
    i = body.rfind('<nav class="pn"')
    if i < 0:
        i = max(body.rfind("</article>"), body.rfind("</div>"))
    return body[:i] + notes + body[i:]
PAGES = [(a, b, c, footnotes(d)) for a, b, c, d in PAGES]
