# Sister sections for other Dublin rivers (Dec 2026). Executed from build.py after
# build_walks.py, sharing its namespace (shell, write, esc, BASE, ...).
#
# Each river other than the Poddle has a folder rivers/<river>/ with:
#   config.py   SITE, OG_DEFAULT, NAV, BRAND, TAGLINE as for the Poddle, plus
#               FOLDER (the site folder, e.g. "camac") and HIDDEN.
#   content.py  PAGES = [(slug, title, description, body_html), ...]; it can use esc, json,
#               os, ASSET_V, article (the stop-page template), DHMAPS and DHM_LINK (the
#               old maps list), OLDMAPS (our own OS overlays) and RIVER_DIR (its own folder, e.g. to read river.json)
# Its pages are written to /<FOLDER>/. Links in a page are written as if the page
# sat at the top level; links to the river's own pages stay as they are, and every
# other relative link (site.css, img/, resources.html, ...) gets "../" in front.
# While HIDDEN is True a river's pages carry noindex, so they stay out of the
# sitemap and the site search, and nothing on the Poddle pages links to them.

_REL = re.compile(r'(\s(?:href|src|srcset|data-sm)=")([^"]*)"')

def in_folder(page, own):
    def fix(m):
        url = m.group(2)
        if not url or re.match(r"(?:[a-z][a-z0-9+.-]*:|/|#|\.\./)", url):
            return m.group(0)
        if m.group(1).strip().startswith("srcset"):
            return m.group(1) + ", ".join(p if re.match(r"(?:[a-z]+:|/)", p) else "../" + p
                                          for p in (x.strip() for x in url.split(","))) + '"'
        if re.split(r"[?#]", url)[0] in own:
            return m.group(0)
        return m.group(1) + "../" + url + '"'
    return _REL.sub(fix, page)

_RIVER_KEYS = ("SITE", "OG_DEFAULT", "NAV", "BRAND", "TAGLINE")
_POD = {k: globals()[k] for k in _RIVER_KEYS}
for _r in sorted(os.listdir(os.path.join(OUT, "rivers"))):
    _dir = os.path.join(OUT, "rivers", _r)
    if _r == RIVER or not os.path.isfile(os.path.join(_dir, "config.py")):
        continue
    _cfg = {}
    exec(open(os.path.join(_dir, "config.py"), encoding="utf-8").read(), _cfg)
    _con = {"esc": esc, "re": re, "ASSET_V": ASSET_V, "RIVER_DIR": _dir, "json": json, "os": os, "article": article,
            "DHMAPS": DHMAPS, "DHM_LINK": DHM_LINK, "OLDMAPS": OLDMAPS}
    exec(open(os.path.join(_dir, "content.py"), encoding="utf-8").read(), _con)
    globals().update({k: _cfg[k] for k in _RIVER_KEYS})
    _folder = _cfg["FOLDER"]
    os.makedirs(os.path.join(OUT, _folder), exist_ok=True)
    _own = {f"{slug}.html" for slug, *_ in _con["PAGES"]}
    for _slug, _title, _desc, _body in _con["PAGES"]:
        _html = shell(f"{_folder}/{_slug}", _title, _desc, _body, f"{_slug}.html", noindex=_cfg["HIDDEN"])
        # the same picture and link clean-up as write(), then the folder fix on the result
        _html = in_folder(plan_relink(new_tabs(fast_pictures(_html))), _own)
        with open(os.path.join(OUT, _folder, f"{_slug}.html"), "w", encoding="utf-8") as _fh:
            _fh.write(_html)
    globals().update(_POD)
