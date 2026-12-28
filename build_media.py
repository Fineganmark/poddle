# The Media page (December 2026): films, television, writing and the 236 newspaper articles in one index,
# arranged along the river from source to Liffey (Mark, 13 Dec 2026), with views by date and by theme,
# a type filter and a search box. Executed by build.py after build_archive.py, sharing its namespace
# (ARTS, NEWS, THEME_NAMES, BANK_TUNNEL, STOP_BY, MEANDER_BY, WALK_N, CWHG, CREDIT_NOTE).
# Where each newspaper article sits on the river: data/media-places.txt.

# ---- stretches of the river, in order, and the articles on each
STRETCHES = []
_PLACE_OF = {}
for _ln in open(os.path.join(OUT, "data", "media-places.txt"), encoding="utf-8"):
    if _ln.startswith("## "):
        _k, _name, _stops = [x.strip() for x in _ln[3:].split("|")]
        STRETCHES.append(dict(key=_k, name=_name, stops=_stops.split()))
    elif _ln.strip() and not _ln.startswith("#"):
        for _s in _ln.split():
            _PLACE_OF[_s] = STRETCHES[-1]["key"]
STRETCH_BY = {s["key"]: s for s in STRETCHES}

# ---- films, television and writing on other sites.
# kind, title, description, url, stretch, year (None if not known), themes (keys of THEME_NAMES)
MEDIA = [
 ("Video", "Dublin’s Hidden Rivers", "A short film on the Poddle and the city’s other buried rivers.", "https://www.youtube.com/watch?v=K5ygnHSLKLY", "whole", None, ["culverts"]),
 ("Video", "The Poddle, by Gerard O’Kelly (1975)", "A 1975 film following the river from Fettercairn to Wellington Quay, with the Dubh Linn, the 1244 diversion and Red Hugh O’Donnell’s escape. Shared by the Harold’s Cross Festival.", "https://www.youtube.com/watch?v=42T1AVpYQTM", "whole", 1975, ["general-information"]),
 ("Video", "Poddle River, Dublin: part 1, by Noel Heenan", "The first of two short films on the river posted by Noel Heenan.", "https://www.youtube.com/watch?v=xHRS5iWKziw", "whole", None, ["general-information"]),
 ("Video", "Poddle River, Dublin: part 2, by Noel Heenan", "The second part of Noel Heenan’s films on the river.", "https://www.youtube.com/watch?v=-8o9vQx_90E", "whole", None, ["general-information"]),
 ("Television", "Go Outside and Play: Dublin’s Secret River (RTÉ, 2023)", "Carl Mullan follows his local river, the Poddle, from source to mouth.", "https://www.youtube.com/watch?v=yrl9EXPO2ko", "whole", 2023, ["general-information"]),
 ("Television", "The Liffey, episode 1: Protection and Defence (RTÉ, 2022)", "Dublin City Council’s David Green takes the cameras underground on the Poddle.", "https://presspack.rte.ie/2022/05/15/the-liffey-brand-new-series", "whole", 2022, ["culverts"]),
 ("Article", "Underground Dublin: a pilgrimage through an ancient tunnel network", "Patrick Freyne in The Irish Times, 2021, walking the Poddle beneath the city.", "https://www.irishtimes.com/culture/heritage/underground-dublin-a-pilgrimage-through-an-ancient-tunnel-network-1.4662108", "whole", 2021, ["culverts", "tunnel"]),
 ("Photographs", "Hidden Dublin: the River Poddle", "Photographs of the river, from the culverts under Dublin Castle and Temple Bar to Blackpitts, Donore Avenue and the grating at its outfall.", "https://www.hidden-dublin.com/poddle/river_poddle.html", "whole", None, ["culverts"]),
 ("Writing", "Undercurrents, by Amanda Bell", "Haiku and prose on Irish rivers, with a section on the Poddle.", "https://www.littletoller.co.uk/?p=12682", "whole", None, ["arts"]),
 ("Video", "Tymon Park’s esker", "The Echo, on the glacial ridge beside Tymon Castle.", "https://youtu.be/-oMSnnBhdbI", "source", None, ["general-information"]),
 ("Video", "Kimmage Manor from the air", "Drone footage of the manor where the river is piped under the buildings.", "https://youtu.be/e3bgOMpW9Z4", "kimmage", None, ["churches"]),
 ("Video", "River Poddle in Dublin’s city centre, previously unseen", "Footage from inside the culverted river in the city centre.", "https://www.youtube.com/watch?v=SLwzXheosOI", "castle", None, ["culverts"]),
 ("Article", "The Ship Street archaeological dig", "RTÉ News, June 2020, on the ravine found south of Dublin Castle.", "https://www.rte.ie/news/dublin/2020/0609/1146385-archaeological-dig/", "castle", 2020, ["general-information"]),
 ("Television", "Cities of the Underworld: Viking Underground (History Channel, 2008)", "Don Wildman goes beneath the Viking towns of Europe, including Dublin.", "https://www.youtube.com/watch?v=ue_KBxfdI8Q", "castle", 2008, ["tunnel"]),
 ("Video", "Medieval Dublin Online: Wood Quay", "How the Viking and medieval town grew beside the Poddle and the Liffey.", "https://vimeo.com/147322671", "castle", None, ["general-information"]),
 ("Video", "The Poddle and Temple Bar, by Love Temple Bar (Instagram reel)", "A short reel from Love Temple Bar on the hidden river that runs under Temple Bar to the Liffey.", "https://www.instagram.com/reel/DARIJ2qsINV/", "liffey", None, ["culverts"]),
]
# the Dame Street bank tunnel clips (defined with the meander in build_archive.py)
_BT_YEAR = {"AIB bank robbery foiled (RTÉ News, 1985)": 1985, "Bungling bank robbers tunnel into ladies’ room (UPI, 10 April 1985)": 1985}
MEDIA += [(k, t, d, u, "liffey", _BT_YEAR.get(t), ["crime", "tunnel"]) for k, t, d, u in BANK_TUNNEL]
FILM_KINDS = {"Video", "Television"}

# ---- one list entry per item, carrying what the views and filters need
def _media_li(k, t, d, u, place, year, themes):
    typ = "film" if k in FILM_KINDS else "writing"
    return (f'<li class="mitem mcard" data-type="{typ}" data-year="{year or ""}" data-themes="{" ".join(themes)}" data-place="{place}">'
            f'<a href="{u}" target="_blank" rel="noopener noreferrer"><span class="mtype">{esc(k)}{f" · {year}" if year else ""}</span>'
            f'<strong>{esc(t)}</strong><span>{esc(d)}</span></a></li>')

_THEMES_OF = {n["slug"]: n["themes"] for n in NEWS}
def _news_item(a):
    star = ' <span class="star" title="A notable story">★</span>' if a["notable"] else ""
    themes = _THEMES_OF.get(a["slug"], ["general-information"])
    return (f'<li class="mitem" data-type="news" data-year="{a["year"]}" data-themes="{" ".join(themes)}" data-place="{_PLACE_OF.get(a["slug"], "whole")}">'
            f'<a href="news-{a["slug"]}.html">{esc(a["title"])}</a>{star}<small class="news-meta">{esc(_cite(a))}</small>'
            f'<span class="news-sum">{esc(a["summary"])}</span></li>')

def _walk_link(slug):
    if slug in STOP_BY:
        return f'<a href="{slug}.html">Stop {WALK_N[slug]}, {esc(STOP_BY[slug]["name"])}</a>'
    m = MEANDER_BY[slug]
    lab = f'Stop {WALK_N[slug]}' if slug in WALK_N else "Meander"
    return f'<a href="{slug}.html">{lab}, {esc(m["name"])}</a>'

def _counts(films, writing, news):
    bits = []
    if films: bits.append(f'{films} film{"" if films == 1 else "s"}')
    if writing: bits.append(f'{writing} other link{"" if writing == 1 else "s"}')
    if news: bits.append(f'{news} newspaper article{"" if news == 1 else "s"}')
    return " · ".join(bits)

_groups = []
for _n, s in enumerate(STRETCHES):
    films = [m for m in MEDIA if m[4] == s["key"]]
    films.sort(key=lambda m: (m[0] not in FILM_KINDS, m[5] or 9999))
    news = sorted((a for a in ARTS.values() if _PLACE_OF.get(a["slug"], "whole") == s["key"]), key=lambda a: (a["year"], a["title"].lower()))
    intro = ("Films and articles about the river as a whole, and newspaper stories that don’t belong to one place." if s["key"] == "whole"
             else "On the walk: " + " · ".join(_walk_link(x) for x in s["stops"]) + ".")
    if s["key"] == "liffey":
        intro += (' Includes the clips on the 1985 Dame Street bank robbery, when a gang tunnelled through the sewers beside the Poddle and came up in the ladies’ toilet; '
                  'the whole story is on the <a href="meander-bank-tunnel.html">bank tunnel meander</a>.')
    nf = sum(m[0] in FILM_KINDS for m in films)
    _groups.append(
        f'<details class="news-group mgroup" id="{s["key"]}" data-key="{s["key"]}"><summary><strong><span class="mnum">{_n + 1}</span>{esc(s["name"])}</strong>'
        f'<span class="mcount">{_counts(nf, len(films) - nf, len(news))}</span></summary>'
        f'<div class="mgroup-body"><p class="mgroup-intro">{intro}</p>'
        + (f'<ol class="media-list">{"".join(_media_li(*m) for m in films)}</ol>' if films else '<ol class="media-list" hidden></ol>')
        + f'<ul class="arch-news">{"".join(_news_item(a) for a in news)}</ul></div></details>')

_river_nav = ('<ol class="river-line" aria-label="Along the river, source to Liffey">'
  + "".join(f'<li><a href="#{s["key"]}" data-key="{s["key"]}"><span class="mnum">{i + 1}</span>{esc(s["name"])}</a></li>' for i, s in enumerate(STRETCHES))
  + '</ol>')
_THEME_JS = _json.dumps({k: v for k, v in THEME_NAMES.items()}, ensure_ascii=False)
_STRETCH_JS = _json.dumps({s["key"]: s["name"] for s in STRETCHES}, ensure_ascii=False)
_TOTAL = len(MEDIA) + len(ARTS)

med = ('<div class="wrap page"><header class="page-head"><p class="kicker">Media and sources</p><h1>Watch, read and listen</h1>'
  f'<p class="dek">Films, television, writing and {len(ARTS)} newspaper articles about the Poddle, arranged along the river from its source in Tallaght to the Liffey. '
  'You can also see them by date or by theme. The <a href="#sources">sources and further reading</a> used for this site are at the bottom of the page.</p></header>'
  '<div class="mcontrols" id="mcontrols" hidden>'
  '<div class="mseg" role="group" aria-label="Arrange"><span>Arrange</span>'
  '<button type="button" data-view="river" aria-pressed="true">Along the river</button><button type="button" data-view="date" aria-pressed="false">By date</button>'
  '<button type="button" data-view="theme" aria-pressed="false">By theme</button></div>'
  '<div class="mseg" role="group" aria-label="Show"><span>Show</span>'
  '<button type="button" data-show="all" aria-pressed="true">Everything</button><button type="button" data-show="film" aria-pressed="false">Films and TV</button>'
  '<button type="button" data-show="news" aria-pressed="false">Newspapers</button><button type="button" data-show="writing" aria-pressed="false">Other writing and audio</button></div>'
  '<label class="arch-search"><span>Search</span><input type="search" id="news-q" placeholder="e.g. flood, mill, Swift, Kimmage" autocomplete="off"></label>'
  '</div>'
  f'<nav class="mjump" id="mjump" aria-label="Jump to" hidden>{_river_nav}</nav>'
  f'<p class="note" id="news-n" aria-live="polite">{_TOTAL} items along the river, in {len(STRETCHES)} stretches. Open a stretch to see what’s there.</p>'
  f'<div class="news-groups mgroups" id="view-river" data-view="river">{"".join(_groups)}</div>'
  '<div class="news-groups mgroups" id="view-other" hidden></div>'
  '<aside class="brief mhow"><strong>About the newspaper articles</strong><p>Every headline opens its own page. '
  f'The {NEWS_FULL} articles from before 1950 are given in full, transcribed and corrected, most with a picture of the original cutting; '
  'later ones, still in copyright, have a summary and a short quotation. A star marks a story worth reading first. '
  'Films and other links open on other sites.</p></aside>'
  + CREDIT_NOTE + SOURCES_PART + '</div>'
  '<script>(function(){'
  f'var TH={_THEME_JS},ST={_STRETCH_JS},TOTAL={_TOTAL};'
  'var d=document,river=d.getElementById("view-river"),other=d.getElementById("view-other"),jump=d.getElementById("mjump"),n=d.getElementById("news-n"),q=d.getElementById("news-q");'
  'd.getElementById("mcontrols").hidden=false;'
  'var all=[].slice.call(river.querySelectorAll(".mitem")),riverNav=jump.innerHTML,view="river",show="all";'
  'function nm(k,c){return c+" "+k+(c==1?"":"s");}'
  'function cnt(g){var f=0,w=0,nw=0;[].forEach.call(g.querySelectorAll(".mitem"),function(li){if(li.hidden)return;var t=li.getAttribute("data-type");if(t=="film")f++;else if(t=="news")nw++;else w++;});'
  'var b=[];if(f)b.push(nm("film",f));if(w)b.push(nm("other link",w));if(nw)b.push(nm("newspaper article",nw));g.querySelector(".mcount").textContent=b.join(" · ");'
  'var ol=g.querySelector(".media-list");ol.hidden=!ol.querySelector(".mitem:not([hidden])");return f+w+nw;}'
  'function grp(id,num,title){var g=d.createElement("details");g.className="news-group mgroup";g.id=id;'
  'g.innerHTML="<summary><strong>"+(num?"<span class=\\"mnum\\">"+num+"</span>":"")+title+"</strong><span class=\\"mcount\\"></span></summary><div class=\\"mgroup-body\\"><ol class=\\"media-list\\"></ol><ul class=\\"arch-news\\"></ul></div>";return g;}'
  'function where(li){var p=li.getAttribute("data-place");return p=="whole"?"":ST[p];}'
  'function build(v){other.innerHTML="";var gs={},order=[];'
  'var items=all.slice().sort(function(a,b){return (+a.getAttribute("data-year")||9999)-(+b.getAttribute("data-year")||9999);});'
  'items.forEach(function(li){var keys;if(v=="date"){var y=+li.getAttribute("data-year");keys=[!y?"undated":y<1800?"1700s":y<1900?"1800s":String(Math.floor(y/10)*10)];}'
  'else{keys=li.getAttribute("data-themes").split(" ").filter(function(t){return TH[t];});if(!keys.length)keys=["general-information"];}'
  'keys.forEach(function(k){if(!gs[k]){gs[k]=grp("g-"+k,"",v=="theme"?TH[k]:k=="undated"?"Date not known":k=="1700s"?"The 1700s":k=="1800s"?"The 1800s":"The "+k+"s");order.push(k);}'
  'var c=li.cloneNode(true),s=where(li);if(s){if(c.classList.contains("mcard")){var e=d.createElement("span");e.className="mwhere";e.textContent=s;c.querySelector("a").appendChild(e);}else{c.querySelector(".news-meta").textContent+=" · "+s;}}'
  'gs[k].querySelector(c.classList.contains("mcard")?".media-list":".arch-news").appendChild(c);});});'
  'if(v=="theme"){var ko=Object.keys(TH);order.sort(function(a,b){return ko.indexOf(a)-ko.indexOf(b);});}'
  'else order.sort(function(a,b){return a=="undated"?1:b=="undated"?-1:(a<b?-1:1);});'
  'order.forEach(function(k){other.appendChild(gs[k]);});'
  'jump.innerHTML="<ol class=\\"river-line chips\\">"+order.map(function(k){return "<li><a href=\\"#g-"+k+"\\">"+gs[k].querySelector("summary strong").textContent+"</a></li>";}).join("")+"</ol>";}'
  'function apply(){var s=q.value.trim().toLowerCase(),box=view=="river"?river:other,c=0;'
  '[].forEach.call(box.querySelectorAll(".mgroup"),function(g){var k=0;[].forEach.call(g.querySelectorAll(".mitem"),function(li){'
  'var ok=(show=="all"||li.getAttribute("data-type")==show)&&(!s||li.textContent.toLowerCase().indexOf(s)>-1);li.hidden=!ok;});'
  'k=cnt(g);g.hidden=!k;if(s)g.open=k>0;c+=k;'
  'var a=jump.querySelector("a[href=\\"#"+g.id+"\\"]");if(a)a.parentNode.hidden=!k;});'
  'var what=show=="all"?"items":show=="film"?"films":show=="news"?"newspaper articles":"other items";'
  'n.textContent=s?c+" matching "+what+".":c+" "+what+(view=="river"?" along the river, source to Liffey. Open a stretch to see what’s there.":view=="date"?" by date, oldest first.":" by theme. Items with more than one theme appear under each.");}'
  'function setView(v){view=v;river.hidden=v!="river";other.hidden=v=="river";jump.hidden=v=="river";if(v=="river")jump.innerHTML=riverNav;else build(v);'
  '[].forEach.call(d.querySelectorAll("[data-view]"),function(b){if(b.tagName=="BUTTON")b.setAttribute("aria-pressed",b.getAttribute("data-view")==v);});apply();save();}'
  'function setShow(v){show=v;[].forEach.call(d.querySelectorAll("[data-show]"),function(b){b.setAttribute("aria-pressed",b.getAttribute("data-show")==v);});apply();save();}'
  'function save(){var p=new URLSearchParams();if(view!="river")p.set("view",view);if(show!="all")p.set("show",show);var u=location.pathname+(p.toString()?"?"+p:"")+location.hash;history.replaceState(null,"",u);}'
  '[].forEach.call(d.querySelectorAll("button[data-view]"),function(b){b.onclick=function(){setView(b.getAttribute("data-view"));};});'
  '[].forEach.call(d.querySelectorAll("button[data-show]"),function(b){b.onclick=function(){setShow(b.getAttribute("data-show"));};});'
  'q.addEventListener("input",apply);'
  'jump.addEventListener("click",function(e){var a=e.target.closest("a");if(!a)return;var g=d.getElementById(a.getAttribute("href").slice(1));if(g){g.open=true;}});'
  'var P=new URLSearchParams(location.search);show=P.get("show")||"all";setShow(show);setView(P.get("view")||"river");'
  'if(location.hash){var g=d.getElementById(location.hash.slice(1));if(g&&g.tagName=="DETAILS"){g.open=true;g.scrollIntoView();}}'
  '})();</script>')
write("media.html", shell("media", f"Media and sources · {SITE}",
      f"Films, television, writing and {len(ARTS)} newspaper articles about Dublin’s River Poddle, arranged along the river from Tallaght to the Liffey, or by date and theme, with the sources and further reading used for this site.",
      med, "media.html"))
