# The River Westbourne, London: pages for build_rivers.py (29 Dec 2026). DRAFT, hidden (see config.py).
# First draft, written from published sources only (SOURCES below, listed on sources.html). Anything thin or
# unconfirmed carries a "To check" flag. Stop pins and the river line are approximate (drawn by hand from the
# sources; most of the Westbourne is in sewers and not in OpenStreetMap). The page layout is in ../london_common.py.

RIVER = "Westbourne"
FROM_TO = "Hampstead to Chelsea"

SOURCES = {
 "wiki": ("River Westbourne, Wikipedia", "https://en.wikipedia.org/wiki/River_Westbourne"),
 "serp": ("The Serpentine, Wikipedia", "https://en.wikipedia.org/wiki/Serpentine_(lake)"),
 "talling": ("River Westbourne, London’s Lost Rivers (Paul Talling)", "https://www.londonslostrivers.com/river-westbourne.html"),
 "lm": ("Lost rivers: the Westbourne, London Museum", "https://londonmuseum.org.uk/collections/london-stories/lost-rivers-the-westbourne"),
 "subriv": ("Subterranean rivers of London, Wikipedia", "https://en.wikipedia.org/wiki/Subterranean_rivers_of_London"),
}
def src(*keys):
    return "Source: " + "; ".join(SOURCES[k][0] for k in keys) + "."

SOURCE_GROUPS = [
 ("Reference", ["wiki", "serp", "subriv"]),
 ("Museums and local histories", ["lm", "talling"]),
]
STILL_TO_READ = [
 "Nicholas Barton, The Lost Rivers of London (1962, revised 2016 with Stephen Myers)",
 "Tom Bolton, London’s Lost Rivers: A Walker’s Guide (2011)",
 "London Geo Partnership, Walking the Westbourne leaflets",
 "Survey of London volumes for Knightsbridge, Paddington and Chelsea (British History Online)",
 "Westminster City Archives and Kensington Central Library local studies: sewer and culvert plans",
 "The Rivers Trust, A journey along the River Westbourne",
]

STOPS = [
 dict(slug="hampstead-source", name="The source on Hampstead’s west side", place="Hampstead and West Hampstead", lat=51.5590, lon=-0.1830,
  teaser="The Westbourne rises in streams on the west side of Hampstead Heath and runs south towards Kilburn.",
  brief="Springs west of Hampstead Heath, the start of the river.",
  sections=[
   ("Springs on the hill", [
    "The Westbourne rises in Hampstead and Brondesbury Park, from streams west of Hampstead Heath, and flows south towards Kilburn. " + src("wiki", "talling"),
    "Until the 1800s the land it ran through was mostly rural, known for watercress fields, springs and reservoirs. " + src("lm"),
   ]),
  ],
  flag="The exact springs (Branch Hill, Frognal, West End) need checking against old maps. A second stream, the Kilbourne, comes down from Frognal."),
 dict(slug="kilburn-priory", name="Kilburn Priory and Kilburn Wells", place="Kilburn", lat=51.5395, lon=-0.1925,
  teaser="Two streams met at Kilburn, where a priory took fish and water from the river and a later spa sold its salty spring.",
  brief="A medieval priory, then a Georgian spa.",
  sections=[
   ("The priory", [
    "At Kilburn the Westbourne meets the Kilbourne, which comes down from Frognal. Here stood Kilburn Priory, founded in the reign of Henry I. The river supplied its moat, its water and its fish until the monasteries were dissolved in 1536 and the priory was destroyed. " + src("talling", "lm"),
   ]),
   ("Kilburn Wells", [
    "A spring with medicinal water was found near Kilburn in the late 1500s. In 1714 Kilburn Wells was enclosed and became a spa with music and entertainment, and in 1773 the Public Advertiser praised its rural setting and its waters. " + src("lm", "talling"),
    "Before the 1800s the upper river was itself called the Kilburn, after the places it passed. " + src("lm"),
   ]),
  ],
  flag="The priory site (around Belsize Road and Kilburn High Road) and the spa’s position should be pinned from an old map."),
 dict(slug="westbourne-green", name="Westbourne Green and Westbourne Park", place="Maida Vale and Westbourne Park", lat=51.5205, lon=-0.1900,
  teaser="The river gave its later name to Westbourne Green, Westbourne Park and Westbourne Grove.",
  brief="Where the river’s name lives on in street names.",
  sections=[
   ("A name that came late", [
    "The name Westbourne does not appear before the 19th century. A London map of 1824 calls the river Bayswater Brook. " + src("talling"),
    "From Kilburn the river runs south past Kilburn Park Road and Shirland Road to the west end of Paddington and the edge of Westbourne Grove. " + src("wiki"),
   ]),
  ],
  flag="What Westbourne Green looked like before the railway and the Grand Junction Canal’s Paddington arm needs a source; Survey of London (Paddington) is the next to read."),
 dict(slug="bayswater", name="Bayswater: Bayard’s Watering", place="Bayswater Road", lat=51.5115, lon=-0.1770,
  teaser="Bayswater may take its name from a watering place where the river crossed the road west out of London.",
  brief="A watering place for horses, and water piped to the City.",
  sections=[
   ("Bayard’s Watering", [
    "Bayswater may come from ‘Bayard’s Watering Place’, first recorded in 1380, where the river crossed the Uxbridge Road, now Bayswater Road. Another explanation links the name to a tenant called Bainiardus in the Domesday Book. " + src("talling"),
    "Passing under Bishops Bridge Road, Craven Terrace and Gloucester Terrace, the river reaches Bayswater Road and enters Hyde Park. " + src("wiki"),
   ]),
   ("Water for the City", [
    "From the 1430s, conduits carried spring water from beside the Westbourne into the City of London through underground pipes. " + src("lm", "wiki"),
    "Paul Sandby painted the fields at Bayswater about 1793, and the Bayswater turnpike, with the stream running under the road, about 1807. " + src("lm"),
   ]),
  ],
  flag="Sources differ on when the conduits began: Talling says the 13th century, the London Museum the 1430s, Wikipedia 1437 and 1439."),
 dict(slug="long-water", name="The Long Water and the Italian Gardens", place="Kensington Gardens", lat=51.5085, lon=-0.1750,
  teaser="In 1730 the Westbourne was dammed to make the Long Water and the Serpentine, the lake that still holds its valley.",
  brief="A royal lake made from the river.",
  sections=[
   ("A queen’s lake", [
    "At Queen Caroline’s request the Westbourne was dammed in 1730 to make the lake now called the Serpentine, with its long narrow western arm, the Long Water, in Kensington Gardens. The royal gardener Charles Bridgeman did the work, from 1730 to 1732. The lake covers about 40 acres (16 ha). " + src("serp", "lm"),
    "The river also fed the ornamental waters in Kensington Gardens. " + src("talling"),
   ]),
   ("Cut off from its river", [
    "By 1834 the Westbourne was too polluted, and it stopped supplying the lake. Water was pumped from the Thames for some years. Today three boreholes feed it, the third drilled in 2012, and a borehole feeds the fountains of the Italian Gardens at the head of the Long Water. " + src("serp"),
   ]),
  ],
  flag="Pictures: Mark’s own photos of the Long Water and the Italian Gardens."),
 dict(slug="serpentine", name="The Serpentine", place="Hyde Park", lat=51.5050, lon=-0.1680,
  teaser="The Serpentine is the part of the Westbourne you can still see: swum in, rowed on and skated on for three centuries.",
  brief="The river’s valley, still full of water.",
  sections=[
   ("Above ground", [
    "The Serpentine is the one place the Westbourne’s valley still holds open water. People boat and swim on it, as they have since the 18th century. " + src("lm"),
    "John Rennie the Younger designed the Serpentine Bridge, which divides the Long Water from the Serpentine, in the 1820s. " + src("serp"),
   ]),
   ("On the lake", [
    "Thomas Rowlandson drew ‘Skating on the Serpentine’ in 1786. In December 1816 Harriet Westbrook, Percy Bysshe Shelley’s pregnant wife, was found drowned in the lake. The Serpentine Swimming Club’s Christmas morning race began in 1864. " + src("lm", "serp"),
    "The Diana, Princess of Wales Memorial Fountain opened on the southern shore in 2004. " + src("serp"),
   ]),
  ],
  flag="Where exactly the culvert leaves the lake’s east end (the Dell) should be checked."),
 dict(slug="knightsbridge", name="Knightsbridge", place="Knightsbridge", lat=51.5020, lon=-0.1590,
  teaser="Knightsbridge is named for the bridge that carried the road west over the Westbourne below Hyde Park.",
  brief="A bridge, an empress and highwaymen.",
  sections=[
   ("The knights’ bridge", [
    "A stone bridge carried the road over the river south of Hyde Park, and gave Knightsbridge its name. In 1141 Londoners met Matilda, the Empress, there. For centuries it was a haunt of highwaymen. " + src("talling", "wiki", "lm"),
   ]),
   ("Into a pipe", [
    "The river was put in a culvert between Hyde Park and Sloane Square in 1827, and parts north of Hyde Park stayed open until 1871. " + src("talling"),
    "As new housing went up in Belgravia and Bayswater, its sewage increasingly polluted the river. " + src("lm"),
   ]),
  ],
  flag="Where the bridge stood (near Albert Gate?) needs a source."),
 dict(slug="sloane-square", name="Sloane Square: the pipe over the platforms", place="Sloane Square", lat=51.4925, lon=-0.1565,
  teaser="At Sloane Square station the Westbourne crosses over the tracks in a great iron pipe.",
  brief="The river you can see from a Tube platform.",
  sections=[
   ("Bloody Bridge", [
    "The crossing here was called Blandel Bridge, later Grosvenor Bridge, and from 1590 ‘Bloody Bridge’, after highwaymen killed Lord Harrington’s cook. It began as a plank footbridge and was replaced by a 16-foot bridge in the reign of Charles II. " + src("talling", "lm"),
   ]),
   ("The pipe", [
    "A 19th-century riveted iron pipe carries the river across the station, above the platforms of Sloane Square Tube station. It survived when the station was bombed in 1940. " + src("wiki", "talling"),
    "The noise of the river in its culvert has been blamed for hauntings in cellars near Sloane Square. " + src("talling"),
   ]),
  ],
  flag="A photo of the pipe from the platform would make this stop."),
 dict(slug="ranelagh", name="Ranelagh Gardens and the Royal Hospital", place="Chelsea", lat=51.4870, lon=-0.1535,
  teaser="Below Sloane Square the river ran through Ranelagh pleasure gardens, beside the Royal Hospital Chelsea.",
  brief="Pleasure gardens and a waterworks.",
  sections=[
   ("Ranelagh Gardens", [
    "Ranelagh Gardens opened in 1742, with ornamental canals fed by the Westbourne. The river passes under the south side of the gardens and the grounds of the Royal Hospital and Chelsea Barracks. " + src("lm", "wiki"),
   ]),
   ("Chelsea Waterworks", [
    "The Chelsea Waterworks Company was set up in 1723 to supply drinking water to the West End, partly from the Westbourne. " + src("lm"),
   ]),
  ],
  flag="The Chelsea Flower Show is held in the Royal Hospital grounds; whether the river’s line can be traced there needs a source."),
 dict(slug="chelsea-outfall", name="The Ranelagh outfall", place="Chelsea Embankment", lat=51.4852, lon=-0.1535,
  teaser="The Westbourne reaches the Thames just west of Chelsea Bridge, where its outfall shows at low tide.",
  brief="Where the river meets the Thames.",
  sections=[
   ("The Ranelagh sewer", [
    "The stretch from Sloane Square to the Thames was culverted in 1854 and named the Ranelagh sewer. " + src("talling", "lm"),
    "Today the river runs into London’s combined sewers, and in exceptional storms into the Thames at Chelsea. An emergency overflow shows on a sandbank about 300 yards west of Chelsea Bridge, except at high tide. " + src("wiki"),
   ]),
   ("The Tideway tunnel", [
    "The Thames Tideway Tunnel was built to catch overflows like this one, so that they no longer foul the Thames. " + src("wiki"),
   ]),
  ],
  flag="Check whether the Tideway tunnel now intercepts the Ranelagh overflow, and how often it still spills."),
]
UNDER = {"hampstead-source", "kilburn-priory", "westbourne-green", "bayswater", "knightsbridge", "sloane-square", "ranelagh", "chelsea-outfall"}

def _h(slug, name, when, teaser, sections, flag=None):
    return dict(slug=slug, name=name, when=when, teaser=teaser, sections=sections, flag=flag)
HISTORY = [
 _h("h-priory-and-bridges", "A priory and two bridges", "1100s to 1500s",
   "Kilburn Priory, the bridge at Knightsbridge and the first water piped to the City.",
   [("Kilburn Priory", ["Kilburn Priory, founded under Henry I, took its water and fish from the river until it was dissolved in 1536. " + src("talling")]),
    ("Knightsbridge", ["In 1141 Londoners met Matilda at the bridge over the river at Knightsbridge. " + src("wiki")]),
    ("Water for the City", ["Bayard’s Watering is first recorded in 1380, and from the 1430s conduits carried water from beside the Westbourne to the City. " + src("talling", "lm")])]),
 _h("h-spas-and-gardens", "Spas, lakes and pleasure gardens", "1700s",
   "Kilburn Wells, the Serpentine and Ranelagh Gardens: the river as a place of pleasure.",
   [("Kilburn Wells", ["Kilburn Wells became a spa in 1714. " + src("lm")]),
    ("The Serpentine", ["Queen Caroline had the river dammed in 1730 to make the Serpentine. " + src("serp")]),
    ("Ranelagh", ["Ranelagh Gardens opened in 1742, with canals fed by the river, and the Chelsea Waterworks Company drew on it from 1723. " + src("lm")])]),
 _h("h-into-the-sewers", "Into the sewers", "1827 to 1871",
   "As Belgravia and Bayswater were built, the river became a sewer and went underground.",
   [("Culverts", ["The river was culverted from Hyde Park to Sloane Square in 1827 and from Sloane Square to the Thames in 1854; parts north of Hyde Park lasted until 1871. " + src("talling")]),
    ("The Serpentine cut off", ["By 1834 the river was too polluted to feed the Serpentine. " + src("serp")])]),
 _h("h-today", "The river today", "1940 to today",
   "The pipe at Sloane Square, the Serpentine, and the Tideway tunnel.",
   [("What is left", ["The pipe over Sloane Square station survived the bombing of 1940, the Serpentine is fed by boreholes, and the Tideway tunnel catches the river’s storm overflows. " + src("wiki", "serp")])]),
]
HISTORY_DEK = "From a medieval priory and a royal lake to a sewer pipe over a Tube platform."

HERO_H1 = "The river that made the Serpentine"
HERO_LEDE = [
 "The Westbourne rises on the west side of Hampstead and runs through Kilburn, Bayswater, Hyde Park, Knightsbridge and Chelsea to the Thames.",
 "Most of it is now a sewer, but you can still see it: as the Serpentine, dammed from the river in 1730, and as an iron pipe over the platforms at Sloane Square station.",
]
WALK_DEK = "The Westbourne runs from Hampstead to the Thames at Chelsea. Here it is in ten stops, all but the lake underground."

# River line: drawn by hand from the route in the sources (approximate). t=1 underground.
LINE = [
 ("The Westbourne", 1, [(51.5590, -0.1830), (51.5540, -0.1870), (51.5490, -0.1900), (51.5440, -0.1915), (51.5395, -0.1925), (51.5330, -0.1940),
                        (51.5260, -0.1945), (51.5205, -0.1900), (51.5160, -0.1810), (51.5115, -0.1770), (51.5103, -0.1757)]),
 ("The Serpentine (Long Water)", 0, [(51.5103, -0.1757), (51.5085, -0.1748), (51.5068, -0.1738), (51.5055, -0.1727), (51.5050, -0.1680), (51.5040, -0.1630), (51.5036, -0.1605)]),
 ("The Westbourne (Ranelagh sewer)", 1, [(51.5036, -0.1605), (51.5020, -0.1590), (51.4975, -0.1575), (51.4925, -0.1565), (51.4905, -0.1552), (51.4870, -0.1535), (51.4852, -0.1535)]),
]
MAP_NOTE = ("Most of the Westbourne runs in sewers and is not shown on today’s maps, so this line is drawn by hand from the route described in the sources "
            "and is approximate. Only the Long Water and the Serpentine are in the open. Old Ordnance Survey maps would fix the line; that is the next step.")

exec(open(os.path.join(RIVER_DIR, "..", "london_common.py"), encoding="utf-8").read())
