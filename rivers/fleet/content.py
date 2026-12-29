# The River Fleet, London: pages for build_rivers.py (29 Dec 2026). DRAFT, hidden (see config.py).
# First draft, written from published sources only (SOURCES below, listed on sources.html). Anything thin or
# unconfirmed carries a "To check" flag. Stop pins and the river line are approximate (drawn by hand from the
# sources; the Fleet below the Heath ponds is in sewers). The page layout is in ../london_common.py.

RIVER = "Fleet"
FROM_TO = "Hampstead Heath to Blackfriars"

SOURCES = {
 "wiki": ("River Fleet, Wikipedia", "https://en.wikipedia.org/wiki/River_Fleet"),
 "talling": ("River Fleet, London’s Lost Rivers (Paul Talling)", "https://www.londonslostrivers.com/river-fleet.html"),
 "lm": ("Fetid, filthy and full of dead dogs: lost rivers, the Fleet, London Museum", "https://www.londonmuseum.org.uk/collections/london-stories/lost-rivers-the-fleet/"),
 "hh": ("Discovering the River Fleet, Heath Hands", "https://heath-hands.org.uk/fleetriver"),
 "storm": ("London’s forgotten flood: 50 years since the Hampstead storm, SW Londoner", "https://swlondoner.shorthandstories.com/londons-forgotten-flood-50-years-since-the-hampstead-storm/index.html"),
 "camden": ("Lost rivers project, Camden Council (with UCL)", "https://camden.gov.uk/lost-rivers-project"),
}
def src(*keys):
    return "Source: " + "; ".join(SOURCES[k][0] for k in keys) + "."

SOURCE_GROUPS = [
 ("Reference", ["wiki"]),
 ("Museums, councils and local groups", ["lm", "camden", "hh", "talling"]),
 ("News", ["storm"]),
]
STILL_TO_READ = [
 "UCL Fleet Restoration Team, The History of the River Fleet (2009), and Camden’s two lost rivers PDFs",
 "Nicholas Barton, The Lost Rivers of London (1962, revised 2016)",
 "Tom Bolton, London’s Lost Rivers: A Walker’s Guide (2011)",
 "Survey of London volumes 24 (King’s Cross) and 46 to 47 (Clerkenwell), British History Online",
 "Camden Local Studies and Archives Centre, London Metropolitan Archives: sewer plans and the 1975 storm",
 "Heath Hands’ Fleet information pack, when published",
]

STOPS = [
 dict(slug="heath-ponds", name="The Hampstead and Highgate ponds", place="Hampstead Heath", lat=51.5600, lon=-0.1550,
  teaser="The Fleet rises in two springs on Hampstead Heath, either side of Parliament Hill, and fills the Hampstead and Highgate ponds.",
  brief="The only stretch of the Fleet still in the open.",
  sections=[
   ("Two springs", [
    "The Fleet rises from two springs on Hampstead Heath, separated by Parliament Hill. The western one feeds the Hampstead Ponds and the eastern one, starting among trees at the south-west corner of Kenwood, feeds the Highgate Ponds. Both chains were dammed as reservoirs in the 1700s. " + src("talling", "wiki"),
    "The Heath is one of only two places where the Fleet can still be seen above ground. You can swim in its ponds. " + src("hh", "lm"),
   ]),
   ("Looking after it", [
    "The Heath Hands charity runs a River Fleet project, funded by Thames Water, with research, public walks, school visits and work on habitats along the watercourse. " + src("hh"),
   ]),
  ],
  flag="Pictures: Mark’s photos of the ponds. Heath Hands would be a natural partner to contact."),
 dict(slug="kentish-town", name="Kentish Town and Camden", place="Kentish Town and Camden Town", lat=51.5420, lon=-0.1430,
  teaser="Below the Heath the two streams go underground and meet at Kentish Town, then run on under Camden.",
  brief="Where the two headwaters join.",
  sections=[
   ("The streams meet", [
    "From the ponds the Hampstead and Highgate brooks run in sewers and meet at Hawley Street and Kentish Town Road, then flow on under Camden Town. " + src("wiki", "talling"),
    "The upper reaches were once called the Holbourne or Oldbourne. " + src("talling"),
   ]),
   ("Covered over", [
    "From 1812 the building of the Regent’s Canal covered the river at Camden and King’s Cross, and the last open stretch upstream was covered in the 1870s as Hampstead grew. " + src("wiki", "lm"),
   ]),
  ],
  flag="Where the Fleet crosses the Regent’s Canal (in a pipe under or over it?) needs a source."),
 dict(slug="st-pancras", name="St Pancras Old Church", place="St Pancras", lat=51.5345, lon=-0.1295,
  teaser="St Pancras Old Church stood on the bank of the Fleet, where people bathed in the river as late as 1827.",
  brief="An old church on the river bank, and Thomas Hardy’s tree.",
  sections=[
   ("On the bank", [
    "St Pancras Old Church stood on the banks of the Fleet, and the river’s bend here shaped the building line beside King’s Cross station. A drawing shows people bathing in the river in 1827. " + src("wiki", "talling"),
   ]),
   ("The Hardy Tree", [
    "In 1865 the young Thomas Hardy oversaw the removal of bodies and tombs from the churchyard for the Midland Railway. The headstones were set round an ash tree, the Hardy Tree, which fell in December 2022. " + src("talling"),
   ]),
  ],
  flag="Check whether the Hardy Tree story says Hardy placed the headstones himself."),
 dict(slug="kings-cross", name="King’s Cross: Battle Bridge", place="King’s Cross", lat=51.5310, lon=-0.1225,
  teaser="King’s Cross was once called Battle Bridge, after an old crossing of the Fleet.",
  brief="A ford, a bridge and a short-lived statue.",
  sections=[
   ("Broad ford to Battle Bridge", [
    "King’s Cross was first called Battle Bridge, probably a corruption of ‘Broad Ford Bridge’, an old crossing of the Fleet. The name changed in the 19th century after a statue of George IV put up in 1830; the statue went after fifteen years but the name stayed. " + src("wiki"),
    "Stories that Boudica fought her last battle here, or lies under a station platform, rest on weak evidence. " + src("wiki", "talling"),
   ]),
  ],
  flag="A reader’s letter on Talling’s site says the Fleet flooded the St Pancras hotel basement in the 1980s; it needs a second source."),
 dict(slug="bagnigge-wells", name="Bagnigge Wells and St Chad’s Well", place="King’s Cross Road", lat=51.5262, lon=-0.1150,
  teaser="Along King’s Cross Road, wells on the Fleet’s banks became fashionable spas in the 1700s.",
  brief="The ‘River of Wells’ and its spas.",
  sections=[
   ("The River of Wells", [
    "Wells along the Fleet were said to heal, and in the 13th century it was called the ‘River of Wells’. Wells were dug along its banks from the 11th century. " + src("wiki", "lm"),
   ]),
   ("Spas", [
    "In the 1700s St Chad’s Well and Bagnigge Wells became spas. Both had closed by the mid-1800s. " + src("lm", "talling"),
   ]),
  ],
  flag="Positions of the two wells are approximate."),
 dict(slug="clerkenwell", name="Clerkenwell and the Ray Street grating", place="Clerkenwell", lat=51.5225, lon=-0.1095,
  teaser="In Ray Street, outside The Coach pub, a grating lets you see and hear the Fleet running below.",
  brief="The place to hear the river.",
  sections=[
   ("Hear the river", [
    "A grating in Ray Street, in front of The Coach pub, shows the river, and it can be heard through a grid in the middle of Charterhouse Street where it meets Farringdon Road. The curve of Ray Street, Greville Street and Saffron Street follows its line. " + src("wiki"),
    "The river still forms part of the boundary between Camden and Islington. " + src("wiki"),
   ]),
   ("Saffron Hill", [
    "Dickens set Fagin’s den on Saffron Hill in Oliver Twist. From the late 1400s to the 1600s the Fleet valley from Clerkenwell to the Thames was a centre of metalworking. " + src("lm"),
    "A tributary from Mount Pleasant fed Lamb’s Conduit, and the Fagswell Brook joined from the east near Charterhouse Street. " + src("wiki"),
   ]),
  ],
  flag="Cholera reached Clerkenwell prison in 1832, blamed at the time on the Fleet (Talling); a second source would help."),
 dict(slug="farringdon", name="Farringdon and Holborn Viaduct", place="Farringdon", lat=51.5185, lon=-0.1055,
  teaser="At Farringdon the valley widens, crossed high above by Holborn Viaduct, and the first Underground line runs beside the buried river.",
  brief="Smithfield, the railway and a burst sewer.",
  sections=[
   ("Smithfield’s ditch", [
    "Butchers at Smithfield meat market threw carcasses into the river. In 1710 Jonathan Swift described it full of filth and dead dogs. " + src("lm"),
   ]),
   ("The railway", [
    "The Metropolitan Railway, the first Underground line, was built beside the river along Farringdon Road in 1862. That year the sewer burst and part of the tunnel works collapsed. " + src("talling", "lm"),
    "Holborn Viaduct, opened by Queen Victoria in 1869, carries the road across the Fleet valley. " + src("talling"),
   ]),
  ],
  flag="A picture of the 1862 burst (Illustrated London News?) would help; check licence."),
 dict(slug="fleet-prison", name="Fleet Prison and Fleet Market", place="Farringdon Street", lat=51.5152, lon=-0.1048,
  teaser="A prison on an island in the river, Wren’s canal, and a market built over it.",
  brief="Prison, canal and market.",
  sections=[
   ("The prison", [
    "The Fleet Prison was built on an island in the river in 1197 and stood on the east bank until 1846. Newgate, Ludgate and Bridewell prisons were all nearby. " + src("lm", "talling"),
   ]),
   ("Wren’s New Canal", [
    "After the Great Fire of 1666, Christopher Wren’s plan to widen the river was turned down. Instead the lower Fleet was made into the New Canal, finished in 1680 under Robert Hooke. It soon choked with mud. " + src("wiki", "talling"),
    "In 1728 Alexander Pope called it ‘the king of dykes’ in The Dunciad. " + src("wiki"),
   ]),
   ("Fleet Market", [
    "An Act of 1733 allowed the channel between Holborn Bridge and Fleet Bridge to be filled in, and in 1737 it was covered to make Fleet Market. The market closed in the 1860s when Farringdon Street was built. " + src("wiki", "lm"),
   ]),
  ]),
 dict(slug="ludgate-bridewell", name="Fleet Bridge and Bridewell", place="Ludgate Circus", lat=51.5132, lon=-0.1045,
  teaser="Fleet Street is named for the bridge over the river at today’s Ludgate Circus; downstream stood Bridewell Palace.",
  brief="Where Fleet Street gets its name.",
  sections=[
   ("Fleet Bridge", [
    "Fleet Bridge crossed the river at the east end of Fleet Street, where Ludgate Circus is now. " + src("wiki"),
    "The name Fleet comes from the Old English flēot, a tidal inlet. Its mouth was a marshy tidal basin over 100 yards wide, used as a dock. " + src("wiki", "talling"),
   ]),
   ("Bridewell", [
    "Watergate, a lane off New Bridge Street, was the river entrance to Bridewell Palace, later a prison. Bridewell was one of four bridges Wren built over the New Canal. " + src("wiki", "talling"),
   ]),
  ]),
 dict(slug="blackfriars", name="Blackfriars: the outfall", place="Blackfriars Bridge", lat=51.5100, lon=-0.1040,
  teaser="The Fleet reaches the Thames under Blackfriars Bridge, where Romans built the first bridge over it.",
  brief="Into the Thames.",
  sections=[
   ("A Roman river", [
    "In Roman times the Fleet was a major river guarding the west side of the City, tidal enough for ships. The Romans built the first bridge over it, and its estuary may have held the oldest known tide mill. " + src("wiki", "lm"),
   ]),
   ("New Bridge Street", [
    "The last stretch, from Ludgate Circus to the Thames, was covered in 1769 for the opening of the new Blackfriars Bridge, and named New Bridge Street. " + src("wiki"),
   ]),
   ("The outfall today", [
    "The river’s outfall is the dark arch under Blackfriars Bridge. Joseph Bazalgette’s sewers took the river underground in the mid-1800s; its water now goes to Beckton. The Thames Tideway Tunnel intercepts it under the Bazalgette Embankment, though a new overflow can still spill into the Thames in storms. " + src("talling", "wiki", "lm"),
   ]),
  ]),
]
UNDER = {s["slug"] for s in STOPS} - {"heath-ponds"}

def _h(slug, name, when, teaser, sections, flag=None):
    return dict(slug=slug, name=name, when=when, teaser=teaser, sections=sections, flag=flag)
HISTORY = [
 _h("h-roman-and-saxon", "A Roman river and a Saxon inlet", "AD 50 to 1000",
   "A tidal river guarding Roman London, which gave Fleet Street its name.",
   [("Roman", ["The Fleet guarded the west of Roman London and was tidal enough for ships; the Romans built its first bridge. " + src("wiki", "lm")]),
    ("Saxon", ["Its name is the Old English flēot, a tidal inlet. " + src("wiki")])]),
 _h("h-wells-and-prisons", "Wells and prisons", "1000s to 1600s",
   "Healing wells, the Fleet Prison and a river turned into a dump.",
   [("Wells", ["Wells along its banks from the 11th century gave it the name ‘River of Wells’. " + src("lm", "wiki")]),
    ("Prisons", ["The Fleet Prison was built on an island in the river in 1197. " + src("lm")]),
    ("A dirty river", ["The monks of Whitefriars complained of its stench in the 1200s, and metalworkers lined the valley from the late 1400s. " + src("lm")])]),
 _h("h-canal-and-market", "Wren’s canal and Fleet Market", "1666 to 1769",
   "After the Great Fire the Fleet became a canal, then a market, then a street.",
   [("The canal", ["Wren’s New Canal was finished in 1680. " + src("wiki")]),
    ("Covered", ["It was filled in from 1733, Fleet Market was built over it in 1737, and the mouth was covered in 1769 for Blackfriars Bridge. " + src("wiki")])]),
 _h("h-sewer-and-railway", "Sewer and railway", "1812 to 1870s",
   "The Regent’s Canal, the Great Stink, Bazalgette and the first Underground line.",
   [("Underground", ["The Regent’s Canal covered more of it from 1812, the Great Stink of 1858 brought Bazalgette’s sewers, and the Metropolitan Railway of 1862 pushed more underground. The last open stretch above Camden went in the 1870s. " + src("lm", "wiki")])]),
 _h("h-storm-and-today", "The 1975 storm and the river today", "1975 to today",
   "The Hampstead storm, the Tideway tunnel, and the ponds still open on the Heath.",
   [("The Hampstead storm", ["On 14 August 1975 almost 180 mm of rain fell on Hampstead in about two hours, and the buried Fleet burst back up through the streets. " + src("storm"),
     '<p class="xlink"><a href="floods.html">More on the floods page →</a></p>']),
    ("Today", ["The Tideway tunnel now intercepts the Fleet at Blackfriars, and Heath Hands runs walks and school visits on the open stretch on the Heath. " + src("wiki", "hh")])]),
]
HISTORY_DEK = "From a Roman tidal river to Wren’s canal, a market, a sewer and a storm."

FLOODS_INTRO = "A river forced into a sewer still finds its way out in a storm."
FLOODS_LIST = [
 ("1862", "The Fleet sewer burst into the Metropolitan Railway works along Farringdon Road, and part of the tunnel collapsed.", "talling"),
 ("14 August 1975", "The Hampstead storm: almost 180 mm of rain in about two hours, the largest daily total recorded in London. The Heath ponds overflowed towards Gospel Oak, water stood nearly 7 feet deep near South End Green, and one person died in a flooded basement.", "storm"),
]
FLOODS_FLAG = "Camden’s own flood pages and the 2021 London floods (12 and 25 July 2021) should be checked for Fleet streets."

HERO_H1 = "The river that gave Fleet Street its name"
HERO_LEDE = [
 "The Fleet rises in two springs on Hampstead Heath and runs under Kentish Town, Camden, King’s Cross, Clerkenwell and Farringdon to the Thames at Blackfriars.",
 "It was a Roman river, a ‘River of Wells’, a prison moat, Wren’s canal and a market. Today it is a sewer, but it still fills the ponds on the Heath, and you can hear it under a grating in Clerkenwell.",
]
WALK_DEK = "The Fleet runs from the ponds on Hampstead Heath to Blackfriars. Here it is in ten stops, all but the ponds underground."

LINE = [
 ("The Fleet (Hampstead ponds)", 0, [(51.5615, -0.1665), (51.5590, -0.1640), (51.5565, -0.1615)]),
 ("The Fleet (Hampstead brook)", 1, [(51.5565, -0.1615), (51.5545, -0.1560), (51.5525, -0.1515), (51.5480, -0.1460), (51.5420, -0.1430)]),
 ("The Fleet (Highgate ponds)", 0, [(51.5700, -0.1640), (51.5650, -0.1560), (51.5620, -0.1520), (51.5585, -0.1490)]),
 ("The Fleet (Highgate brook)", 1, [(51.5585, -0.1490), (51.5530, -0.1440), (51.5480, -0.1415), (51.5420, -0.1430)]),
 ("The Fleet", 1, [(51.5420, -0.1430), (51.5370, -0.1380), (51.5345, -0.1295), (51.5310, -0.1225), (51.5270, -0.1160), (51.5240, -0.1130),
                   (51.5225, -0.1095), (51.5200, -0.1062), (51.5175, -0.1055), (51.5152, -0.1048), (51.5132, -0.1045), (51.5100, -0.1040)]),
]
MAP_NOTE = ("Below the Heath the Fleet runs in sewers, so this line is drawn by hand from the route described in the sources and is approximate. "
            "The pond chains on the Heath are shown as open water. Old Ordnance Survey maps would fix the line; that is the next step.")

exec(open(os.path.join(RIVER_DIR, "..", "london_common.py"), encoding="utf-8").read())
