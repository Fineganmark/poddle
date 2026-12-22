# About & News (Dec 2026): the About page (about.html, URL unchanged) now opens with a list of news
# articles, newest first. Each article has its own page. Executed by build.py in its namespace
# (shell, write, esc, ASSET_V, SITE). To add an article, put a new dict at the top of NEWS_POSTS.

def _story(slug, when, text):
    return f'<li><a href="news-{slug}.html"><strong>{when}</strong></a> {text}</li>'

NEWS_POSTS = [
 dict(slug="henry-guinness-notes", date="22 December 2026",
      title="The pickaxe story, in the brewery’s own notes",
      summary="The Guinness Archive has let us show a page from Henry S. Guinness’s 1930s notes on Arthur Guinness’s 1775 stand-off with the city over the water of the City Watercourse.",
      image=None,
      body=[
   '<p>Last week we wrote about <a href="guinness-water-lease.html">Arthur Guinness, a pickaxe and a lease for 8,975 years</a>: how, in May 1775, Arthur Guinness faced down a Corporation committee sent to cut off the water the City Watercourse brought from the Poddle and the Dodder to his brewery at St James’s Gate. Part of that story comes from notes compiled in the 1930s by Henry S. Guinness, which are kept in the Guinness Archive.</p>',
   '<p>The Archive has now kindly given us permission to show the page itself. It is a typed page, and it tells the story in the words of the Corporation committee’s own report: Arthur “violently rushed upon them, wrenching a pick-axe from one”, and “with much improper language” stood in their way until they gave up. It goes on to the bill he filed against the Corporation, the injunction served on the Lord Mayor, and the lease of September 1784 that settled the matter.</p>',
   (_hsg_fig() if os.path.exists(os.path.join(OUT, HSG_NOTES)) else ''),
   '<p>It is a rare thing to read about the Poddle’s water in a document from the brewery itself. You can see the page, with the full story of the lease and the pickaxe, on our <a href="meander-st-jamess-gate.html#the-pickaxe-1775">Guinness and St James’s Gate</a> page.</p>',
   '<h2>Thank you</h2>',
   '<p>Many thanks again to Sarah and the Guinness Archive, Diageo Ireland, for their help and for letting us share this page. If you know more about the Poddle and the brewery, we would love to hear from you at <a href="mailto:hello@poddle.ie">hello@poddle.ie</a>.</p>',
 ]),
 dict(slug="guinness-water-lease", date="18 December 2026",
      title="Arthur Guinness, a pickaxe and a lease for 8,975 years",
      summary="The Guinness Archive has confirmed the date of the 1784 water lease that ended Arthur Guinness’s fight with the city over the City Watercourse.",
      image=None,
      body=[
   '<p>Guinness was first brewed with water from the Poddle. It came down the City Watercourse, fed by the Poddle and the Dodder, to St James’s Gate. Arthur Guinness’s lease of 1759 gave him that water free. When the city decided he was taking far too much, he went to extraordinary lengths to keep it. The full story is on the <a href="meander-st-jamess-gate.html#the-pickaxe-1775">Guinness and St James’s Gate</a> page, which we have now updated with help from the Guinness Archive.</p>',
   '<h2>The pickaxe</h2>',
   '<p>In May 1775 a Corporation committee arrived with labourers to fill in the channel that fed the brewery. Notes written in the 1930s by Henry S. Guinness, now in the Guinness Archive, quote the committee’s report: Arthur “violently rushed upon them, wrenching a pick-axe from one” and stood in their way until they stopped work. He then went to law. He filed a bill against the Corporation and won an injunction, which was served on the Lord Mayor. Years of lawsuits and quarrels followed.</p>',
   '<h2>A lease for 8,975 years</h2>',
   '<p>Accounts of how the fight ended have given different dates, 1784 or 1785. The Guinness Archive has now confirmed that the lease was dated 28 September 1784. Dublin Corporation leased Arthur Guinness part of the Pipes, the city’s water supply, for 8,975 years at £10 a year. The number is not as odd as it looks: 1784 plus 8,975 comes to 10759, the same year his 9,000-year brewery lease of 1759 runs out. The water lease was simply made to match it.</p>',
   '<h2>Thank you</h2>',
   '<p>Many thanks to the Guinness Archive, Diageo Ireland, for answering our questions and sharing these records. If you know more about the Poddle and the brewery, we would love to hear from you at <a href="mailto:hello@poddle.ie">hello@poddle.ie</a>.</p>',
 ]),
 dict(slug="kingfisher-on-camera", date="15 December 2026",
      title="A kingfisher on camera in Kimmage",
      summary="The Kingfisher Project’s cameras beside the Poddle at Blarney Park have caught their first good video of a kingfisher.",
      image="kingfisher-hub-dec-2026",
      body=[
   '<p>The Kingfisher Project, the community nature hub on the banks of the Poddle at Blarney Park in Kimmage, has caught a kingfisher on its cameras. The bird has been seen at the hub once or twice before, but as the project told us, it “never really got on camera up to now”. This short clip is the first decent video from their cameras at the Kingfisher Hub, and they have kindly let us share it here.</p>',
   '<figure class="fig news-video"><video controls muted playsinline preload="none" width="960" height="540" poster="img/kingfisher-hub-dec-2026.jpg">'
   '<source src="img/kingfisher-hub-dec-2026.mp4" type="video/mp4">'
   '<a href="img/kingfisher-hub-dec-2026.mp4">Watch the video</a></video>'
   '<figcaption>A kingfisher perched by the river at the Kingfisher Hub, Blarney Park, Kimmage, December 2026. The bird is at the bottom left. Video: The Kingfisher Project, shared with thanks.</figcaption></figure>',
   '<p class="note"><strong>Update, 15 December 2026:</strong> the kingfisher is back. <a href="https://www.instagram.com/reel/Dg-9_Osow6u/" rel="noopener">Watch the reel about its return on Instagram</a>.</p>',
   '<p>It is a welcome sight. The ecology surveys done for the flood scheme recorded no kingfishers on the Poddle, though they are known on the Dodder nearby. Kingfishers feed on small fish, so one sitting by the river in Kimmage is good news for this stretch of the Poddle.</p>',
   '<p>The project’s volunteers also keep a record of the wildlife they see at the hub, from dippers and little egrets to bats, bees and moths. We have added their species list to the <a href="wildlife.html#the-kingfisher-project-kimmage">Wildlife page</a>, with thanks.</p>',
   '<h2>Visit the hub</h2>',
   '<p>The Kingfisher Hub is at Blarney Park Allotments, Kimmage, Dublin 12, reached by the laneway opposite Pickles café. Everyone is welcome to call in on Wednesday and Saturday mornings between 10am and 12pm. You can find out more on <a href="https://kingfisherproject.ie" rel="noopener">kingfisherproject.ie</a> and follow them on <a href="https://www.instagram.com/kingfisherprojectgrow/" rel="noopener">Instagram</a>.</p>',
 ]),
 dict(slug="newspaper-archive", date="8 December 2026",
      title="236 old newspaper articles about the Poddle",
      summary="Newspaper reports from 1730 to 2019, gathered by the Crumlin and Walkinstown History Group, are now on the Media page, arranged along the river.",
      image=None,
      body=[
   '<p>The volunteers of the Crumlin and Walkinstown History Group spent many hours finding and sorting old newspaper reports about the Poddle. With their kind agreement, all 236 of those articles are now on this site. Each has its own page, and the <a href="media.html">Media page</a> lists them along the river, from the source at Tallaght down to the Liffey, so you can see what was written about your own stretch. You can also sort them by date or by theme, or search them.</p>',
   '<p>The articles run from 1730 to 2019, though most are from the 20th century. For the older ones, up to 1939, you can read the full text and, for most, see the original cutting. For more recent articles there is a short summary and the details of where to find the original.</p>',
   '<h2>A few stories from the archive</h2>',
   '<p>There is a lot in there: floods, mills, pollution campaigns, culverts and court cases. Here are a few that stood out.</p>',
   '<ul class="news-stories">'
   + _story("two-centuries-ago", "1770.", "Several hundred live herrings were taken out of the Poddle where it ran under a house at Nicholas’ Gate, to the amazement of the people watching.")
   + _story("two-centuries-ago-4", "1778.", "An illegal distillery was found at work behind Dame Street, in a vault built over the Poddle and reached only by a trapdoor. Curious people went down to look, but the steam and the smell of the river soon drove them out.")
   + _story("bull-in-poddle", "1789.", "Drinkers in a tavern on Essex Street heard roaring under the kitchen floor. They lifted the flagstones over the Poddle and found a young bull, which they rescued for its owner.")
   + _story("remarkable-city-scenes", "1910.", "The river burst its banks near Mount Argus and the Kimmage roads ran three or four feet deep. People were brought to Mass in carts, lorries and a “float” sent by the Rathmines council.")
   + _story("its-a-proud-day-for-irish-amateur-boxing", "1939.", "When the National Stadium opened on the South Circular Road, readers learned that the builders had found the Poddle under one corner of the site and had to lay a concrete platform across it first.")
   + _story("stage-which-poddle-flows", "1961.", "St Gabriel’s Boys’ Club in Kimmage put on a show in a hall with the Poddle running under the stage, which the paper called “the only theatre in Dublin with its own private river”.")
   + _story("wanderly-wagon", "1971.", "The Poddle appeared as a character, with its own song, on RTÉ’s children’s programme Wanderly Wagon.")
   + _story("anglers-take-the-biscuit", "1995.", "An angling column remembered two boilermen at Jacob’s on Aungier Street who, when work was quiet, would lift a manhole and fish in the Poddle below.")
   + '</ul>',
   '<h2>Thank you</h2>',
   '<p>Many thanks to the Crumlin and Walkinstown History Group for sharing their research. If you have a cutting, a photograph or a memory of the Poddle that is not here, we would love to hear from you at <a href="mailto:hello@poddle.ie">hello@poddle.ie</a>.</p>',
 ]),
]

def _news_card(p):
    img = (f'<img src="img/{p["image"]}.jpg" alt="" width="320" height="180" loading="lazy">' if p.get("image") else "")
    return (f'<li class="news-card{" has-img" if img else ""}"><a href="{p["slug"]}.html">{img}<div>'
            f'<time>{esc(p["date"])}</time><strong>{esc(p["title"])}</strong><span>{esc(p["summary"])}</span></div></a></li>')

NEWS_LIST = '<ul class="news-list">' + "".join(_news_card(p) for p in NEWS_POSTS) + '</ul>'

for _p in NEWS_POSTS:
    _body = (f'<div class="wrap page narrow"><p class="crumb"><a href="about.html#news">About &amp; News</a></p>'
             f'<article class="news-post"><header class="page-head"><p class="kicker">News · <span>{esc(_p["date"])}</span></p>'
             f'<h1>{esc(_p["title"])}</h1><p class="dek">{esc(_p["summary"])}</p></header>'
             + "\n".join(_p["body"]) +
             '</article><p class="xlink"><a href="about.html#news">More news →</a></p></div>')
    write(f'{_p["slug"]}.html', shell(_p["slug"], f'{_p["title"]} · {SITE}', _p["summary"], _body, "about.html",
                                      image=_p.get("image"), article=True))
