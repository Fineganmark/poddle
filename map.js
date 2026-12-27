(function () {
  if (!window.L || !document.getElementById("map")) return;
  // MAPOPTS.planning: the planning-files page uses this same map, opened on the planning layer.
  var OPTS = (typeof MAPOPTS !== "undefined" && MAPOPTS) || {};
  var css = getComputedStyle(document.documentElement);
  var river = css.getPropertyValue("--river").trim() || "#2c6b9a";
  var red = css.getPropertyValue("--antiquity").trim() || "#9b3b2a";
  // Faded-paper basemap: street map softened so the river lines stand out.
  var OSM = "https://tile.openstreetmap.org/{z}/{x}/{y}.png";
  var OSMATT = "&copy; <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a> contributors";
  var SKEY = "faded";
  var S = { w: 1.5, casing: "#0f2a44", cw: 3, cls: "bm-faded", river: "#2f86d0" };
  if (S.river) river = S.river;
  if (S.red) red = S.red;
  // Draws a line, with a pale casing or a soft glow underneath when the style asks for one.
  function wline(c, o, group) {
    var w = (o.weight || 3) * S.w;
    var band = (o.opacity || 1) < 0.7;
    if (S.casing && !band) L.polyline(c, { pane: "water", color: S.casing, weight: w + S.cw, opacity: 0.95, lineCap: "round", lineJoin: "round", interactive: false }).addTo(group);
    if (false && !band) {
      L.polyline(c, { color: o.color, weight: w + 10, opacity: 0.16, lineCap: "round", lineJoin: "round", interactive: false }).addTo(group);
      L.polyline(c, { color: o.color, weight: w + 4, opacity: 0.3, lineCap: "round", lineJoin: "round", interactive: false }).addTo(group);
    }
    return L.polyline(c, L.extend({ pane: "water" }, o, { weight: w, lineJoin: "round" }));
  }

  // zoomSnap lets the opening view fit the river closely instead of jumping out a whole zoom level.
  var map = L.map("map", { scrollWheelZoom: false, zoomSnap: 0.25 }).setView([53.318, -6.31], 13);
  if (S.cls) map.getContainer().classList.add(S.cls);
  // All the water lines (and their flow arrows) sit in one pane, so a slider can fade them over an old map.
  map.createPane("water"); map.getPane("water").style.zIndex = 405;
  L.tileLayer(OSM, { maxZoom: 19, attribution: OSMATT }).addTo(map);

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c]; }); }

  // River line: solid where open, dotted where culverted; the City Watercourse dashed.
  var riverLayer = L.layerGroup(), riverLines = [], riverWc = [];
  DATA.river.forEach(function (w) {
    var isWc = /watercourse/i.test(w.n);
    (isWc ? riverWc : riverLines).push(w.c);
    wline(w.c, {
      color: isWc ? red : river, weight: isWc ? 3 : 4, opacity: S.casing || false ? 1 : 0.9,
      dashArray: isWc ? "8 6" : (w.t ? "2 7" : null), lineCap: "round"
    }, riverLayer).bindTooltip(w.n + (w.t ? " (underground)" : "")).addTo(riverLayer);
  });
  riverLayer.addTo(map);

  // Channels: Abbey Stream, City Watercourse, Commons Water, Dodder Overflow, historic courses
  var style = { abbey: { color: "#2a7f9e", weight: 3, dashArray: "6 5", opacity: 0.95 },
                citywc: { color: red, weight: 3, dashArray: "8 6", opacity: 0.95 },
                tenter: { color: red, weight: 3, dashArray: "3 6", opacity: 0.95 },
                commons: { color: "#c98a1b", weight: 9, opacity: 0.45 },
                overflow: { color: "#3b8f6a", weight: 4, dashArray: "10 5", opacity: 0.95 },
                historic: { color: "#7a7a7a", weight: 3, dashArray: "1 6", opacity: 0.85 } };
  var groups = { abbey: L.layerGroup(), watercourse: L.layerGroup(), overflow: L.layerGroup(), historic: L.layerGroup() };
  function chGroup(k) { return k === "abbey" ? groups.abbey : (k === "overflow" ? groups.overflow : (k === "historic" ? groups.historic : groups.watercourse)); }
  (DATA.channels || []).forEach(function (ch) {
    var g = chGroup(ch.k);
    var lines = Array.isArray(ch.c[0][0]) ? ch.c : [ch.c];
    lines.forEach(function (c) {
      wline(c, L.extend({ lineCap: "round" }, style[ch.k], ch.k === "commons" ? { opacity: 0.6 } : {}), g).bindPopup("<div class=\"pop\"><p class=\"pk\">" +
        (ch.k === "historic" ? "Historic course, no record of flows today" : (ch.approx ? "Approximate route" : "Channel")) + "</p><h3>" + esc(ch.n) + "</h3><p>" + esc(ch.note) +
        "</p><a href=\"" + ch.slug + ".html\">Read the history →</a></div>", { maxWidth: 260 }).addTo(g);
    });
  });
  groups.abbey.addTo(map); groups.watercourse.addTo(map); groups.overflow.addTo(map); groups.historic.addTo(map);

  // Arrowheads along every water line, pointing downstream.
  if (window.poddleFlow) {
    var flow = [{ group: riverLayer, pane: "water", color: river, weight: 4 * S.w, lines: riverLines },
                { group: riverLayer, pane: "water", color: red, weight: 3 * S.w, lines: riverWc }];
    var tint = { abbey: "#2a7f9e", citywc: red, tenter: red, commons: "#9a6512", overflow: "#3b8f6a" };
    (DATA.channels || []).forEach(function (ch) {
      if (ch.k === "historic") return;
      flow.push({ group: chGroup(ch.k), pane: "water",
                  color: tint[ch.k], weight: style[ch.k].weight * S.w, lines: Array.isArray(ch.c[0][0]) ? ch.c : [ch.c] });
    });
    poddleFlow(map, flow);
  }

  // River walk stops
  var stops = L.layerGroup();
  DATA.stops.forEach(function (s) {
    var icon = L.divIcon({ className: "pin-stop", html: "<span>" + s.n + "</span>", iconSize: [28, 28], iconAnchor: [14, 14] });
    var img = s.img ? "<img src=\"" + (s.src || "img/" + s.img + ".jpg") + "\" alt=\"\" loading=\"lazy\">" : "";
    L.marker([s.lat, s.lon], { icon: icon, title: s.name, keyboard: true })
      .bindPopup("<div class=\"pop\">" + img + "<p class=\"pk\">Stop " + s.n + " · " + esc(s.place) + "</p><h3>" + esc(s.name) +
        "</h3><p>" + esc(s.teaser) + "</p>" + (s.slug ? "<a href=\"" + s.slug + ".html\">Read the history →</a>" : "") + "</div>", { maxWidth: 260 })
      .addTo(stops);
  });
  // Meanders: short detours off the main walk, shown in the same layer as the stops
  var meanderById = {};
  var PINT = '<svg viewBox="0 0 24 32" width="28" height="37" aria-hidden="true" focusable="false">' +
    '<path d="M4.2 3.5h15.6l-1.9 25.1a2 2 0 0 1-2 1.9H8.1a2 2 0 0 1-2-1.9z" fill="#1d130d" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/>' +
    '<path d="M4.9 4.3h14.2l-.5 5.6H5.4z" fill="#f2e6c9"/>' +
    '<path d="M4.2 3.5c1.2-1.9 3-1.4 4.2-.9 1.3-1.4 3.4-1.4 4.5-.2 1.3-1 3.4-.9 4.4.2 1.2-.4 2.2.2 2.5.9" fill="#f2e6c9" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"/>' +
    '<path d="M7.2 12.5l.9 14" stroke="#4a3426" stroke-width="1.2" stroke-linecap="round" opacity=".8"/></svg>';
  (DATA.meanders || []).forEach(function (m) {
    // The Guinness meander gets a little pint (our own drawing, not a brand mark).
    var icon = m.slug === "meander-st-jamess-gate"
      ? L.divIcon({ className: "pin-pint", html: PINT + (m.n ? "<b>" + m.n + "</b>" : ""), iconSize: [28, 37], iconAnchor: [14, 35] })
      : L.divIcon({ className: "pin-stop pin-meander", html: "<span>M</span>", iconSize: [22, 22], iconAnchor: [11, 11] });
    meanderById[m.slug] = L.marker([m.lat, m.lon], { icon: icon, title: (m.n ? "Stop " + m.n + ": " : "Meander: ") + m.name, keyboard: true })
      .bindPopup("<div class=\"pop\"><p class=\"pk\">" + (m.n ? "Stop " + m.n : "Meander off stop " + m.parent) + " · " + esc(m.place) + "</p><h3>" + esc(m.name) +
        "</h3><p>" + esc(m.teaser) + "</p><a href=\"" + m.slug + ".html\">" + (m.n ? "Read the history →" : "Take the meander →") + "</a></div>", { maxWidth: 260 })
      .addTo(stops);
  });
  if (!OPTS.planning) stops.addTo(map);

  var byId = {};
  function simple(list, cls, kicker) {
    var g = L.layerGroup();
    list.forEach(function (m) {
      var icon = L.divIcon({ className: cls, iconSize: [14, 14], iconAnchor: [7, 7] });
      L.marker([m[1], m[2]], { icon: icon, title: m[0] })
        .bindPopup("<div class=\"pop\"><p class=\"pk\">" + kicker + "</p><h3>" + esc(m[0]) + "</h3><p>" + esc(m[3]) + "</p>" + (m[4] && kicker === "Mill site" ? "<a href=\"mill-sites.html#" + m[4] + "\">Read about this mill →</a> · <a href=\"https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=" + m[1] + "," + m[2] + "\" rel=\"noopener\">Street View →</a>" : "") + "</div>", { maxWidth: 240 })
        .addTo(g);
      byId[m[4] || m[0]] = g.getLayers()[g.getLayers().length - 1];
    });
    return g;
  }
  var mills = simple(DATA.mills, "pin-mill", "Mill site");
  var works = simple(DATA.works, "pin-works", "Flood scheme works");
  var digs = simple(DATA.digs || [], "pin-dig", "Archaeological dig");
  (DATA.digs || []).forEach(function (d, i) { digs.getLayers()[i].bindPopup("<div class=\"pop\"><p class=\"pk\">" + esc(d[5] || "Archaeological site") + "</p><h3>" + esc(d[0]) + "</h3><p>" + esc(d[3]) + "</p><a href=\"" + d[4] + ".html\">What the planning file says →</a></div>", { maxWidth: 240 }); });
  if (!OPTS.planning) mills.addTo(map);

  // Where the river and the City Watercourse pass the Grand Canal
  var crossings = L.layerGroup();
  (DATA.crossings || []).forEach(function (c) {
    var icon = L.divIcon({ className: "pin-cross", iconSize: [16, 16], iconAnchor: [8, 8] });
    var img = c[5] ? "<img src=\"img/" + c[5] + "\" alt=\"Diagram of the siphon\" loading=\"lazy\">" : "";
    L.marker([c[1], c[2]], { icon: icon, title: c[0] })
      .bindPopup("<div class=\"pop\">" + img + "<p class=\"pk\">Canal crossing</p><h3>" + esc(c[0]) + "</h3><p>" + esc(c[3]) +
        "</p><a href=\"" + c[4] + "\">How it works →</a></div>", { maxWidth: 280 })
      .addTo(crossings);
  });
  if (!OPTS.planning) crossings.addTo(map);

  // Photos taken on the river, pinned where they were taken
  var photos = L.layerGroup();
  (DATA.photos || []).forEach(function (p) {
    var icon = L.divIcon({ className: "pin-photo", iconSize: [14, 14], iconAnchor: [7, 7] });
    var mk = L.marker([p[1], p[2]], { icon: icon, title: p[0] })
      .bindPopup("<div class=\"pop\"><img src=\"" + p[5] + "\" alt=\"" + esc(p[0]) + "\" loading=\"lazy\"><p class=\"pk\">Photo taken here</p><h3>" + esc(p[0]) + "</h3><p>" + esc(p[3]) +
        " Photo: Mark Finegan, December 2026.</p><a href=\"" + p[6] + "\">Read more →</a></div>", { maxWidth: 260 })
      .addTo(photos);
    byId[p[4]] = mk;
  });
  if (!OPTS.planning) photos.addTo(map);

  // Planning applications along the river: the site outline where we have it, otherwise a pin.
  // Files with a page of their own are in colour and link to it; the rest are grey until we read them.
  var planning = L.layerGroup(), readPlans = [];
  var P = DATA.portals || {};
  (DATA.planning || []).forEach(function (f) {
    var col = f.page ? "#b5541b" : "#8a8a8a";
    var src = [];
    if (f.acp) src.push("<a href=\"" + P.ACP + f.acp + "\" rel=\"noopener\">Appeal file, An Coimisiún Pleanála →</a>");
    if (P[f.council]) src.push("<a href=\"" + P[f.council] + "\" rel=\"noopener\">" + (f.council === "SDCC" ? "South Dublin" : "Dublin City") + " Council planning search (" + esc(f.ref) + ") →</a>");
    var html = "<div class=\"pop\"><p class=\"pk\">Planning application " + esc(f.ref) + "</p><h3>" + esc(f.name) + "</h3><p class=\"muted\">" + esc(f.addr) + ". " + esc(f.date) + ".</p><p>" + esc(f.what) + "</p><p>" + esc(f.why) + "</p>" +
      "<p class=\"muted\">" + (f.outline ? (f.approx ? "Outline approximate, drawn by us." : "Outline from the council’s site boundary.") : "Pin placed from the site address, so approximate.") + (f.page ? "" : " Not yet written up on this site.") + "</p>" +
      (f.page ? "<a href=\"" + f.page + ".html\">Read about this application →</a><br>" : "") + src.join("<br>") + "</div>";
    var shape;
    if (f.outline) {
      shape = L.polygon(f.outline, { color: col, weight: 2, fillColor: col, fillOpacity: 0.18, dashArray: f.approx ? "5 4" : null });
    } else {
      shape = L.marker([f.lat, f.lon], { icon: L.divIcon({ className: f.page ? "pin-plan" : "pin-plan pin-plan-grey", iconSize: [14, 14], iconAnchor: [7, 7] }), title: f.ref + " " + f.name });
    }
    shape.bindTooltip(f.ref + " · " + f.name, { sticky: !!f.outline });
    shape.bindPopup(html, { maxWidth: 290 }).addTo(planning);
    if (f.page) readPlans.push(f.outline || [[f.lat, f.lon]]);
    byId[f.id] = shape;
  });

  var gauges = L.layerGroup();
  DATA.gauges.forEach(function (g) {
    var icon = L.divIcon({ className: "pin-gauge", iconSize: [16, 16], iconAnchor: [8, 8] });
    L.marker([g[2], g[3]], { icon: icon, title: g[1] })
      .bindPopup("<div class=\"pop\"><p class=\"pk\">River gauge</p><h3>" + esc(g[1]) + "</h3><p>Office of Public Works station " + g[0] +
        ". <a href=\"river-data.html\">Latest levels →</a></p></div>", { maxWidth: 240 })
      .addTo(gauges);
  });

  // Old maps: our Ordnance Survey maps (image overlays) and Dublin Historic Maps (tiles), in one list by year.
  map.createPane("oldmap"); map.getPane("oldmap").style.zIndex = 350;
  var oldOpacity = 0.85, oldMaps = (DATA.oldmaps || []).map(function (m) {
    var g = L.layerGroup();
    m.img.forEach(function (im) { L.imageOverlay(im[0], im[1], { pane: "oldmap", opacity: oldOpacity, attribution: m.short, interactive: false }).addTo(g); });
    return { name: m.title || m.name, layer: g };
  });
  var moreMaps = (DATA.dhmaps || []).map(function (m) {
    var g = L.layerGroup();
    m.tiles.forEach(function (t) {
      L.tileLayer(t.url, { pane: "oldmap", opacity: oldOpacity, attribution: m.short, maxZoom: 19,
        minNativeZoom: t.minNativeZoom, maxNativeZoom: t.maxNativeZoom || 18 }).addTo(g);
    });
    return { name: m.name, layer: g };
  });
  function yr(m) { var y = /\d{4}/.exec(m.name); return y ? +y[0] : 9999; }
  var allOld = oldMaps.concat(moreMaps).sort(function (a, b) { return yr(a) - yr(b); });
  if (OPTS.planning) planning.addTo(map);

  // One panel beside the map that is both the key and the switches, in three groups, plus the old-map chooser.
  var FLOW = "<svg viewBox=\"0 0 26 14\" width=\"26\" height=\"14\"><path d=\"M1 7h24\" stroke=\"currentColor\" stroke-width=\"4\"/><path d=\"M10 2.5l5.5 4.5-5.5 4.5\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.5\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>";
  function k(cls, inner) { return "<span class=\"k " + cls + "\">" + (inner || "") + "</span>"; }
  var PANEL = [
    ["Waterways", [
      [riverLayer, DATA.riverName || "The Poddle", k("k-open"), "Solid where it runs open, dotted where it is underground. Arrows show the way it flows.", k("k-under")],
      [groups.abbey, "Abbey Stream", k("k-abbey")],
      [groups.watercourse, "City Watercourse, Hangman’s Stream and Commons Water", k("k-water"), "Thick amber band: Commons Water.", k("k-commons")],
      [groups.overflow, "Dodder Overflow", k("k-overflow")],
      [groups.historic, "Historic courses, no record of flows today", k("k-historic")]]],
    ["Places", [
      [stops, "River walk stops", k("k-stop", "1"), DATA.pint ? "Dashed " + k("k-meander") + " a side trip off the walk. " + k("k-pint", DATA.pint) + " stop " + (DATA.pintStop || 15) + ", Guinness." : ""],
      [mills, "Mill sites", k("k-mill")],
      [crossings, "Canal crossings", k("k-cross")],
      [photos, "Photos taken here", k("k-photo")]]],
    ["Records", [
      [works, "Flood scheme works", k("k-works")],
      [digs, "Archaeology and monuments", k("k-dig")],
      [planning, "Planning files", k("k-plan"), "Grey: a file we have not read yet.", k("k-plan k-plan-grey")],
      [gauges, "River gauges (Dodder)", k("k-gauge")]]]
  ];
  // A river section with fewer layers (the Camac draft) leaves out rows with nothing in them.
  if (DATA.trimPanel) PANEL = PANEL.map(function (grp) { return [grp[0], grp[1].filter(function (row) { return row[0] === riverLayer || (row[0].getLayers && row[0].getLayers().length); })]; })
                                   .filter(function (grp) { return grp[1].length; });
  var panel = document.getElementById("layers"), boxes = [];
  if (panel) {
    var h = "";
    PANEL.forEach(function (grp, gi) {
      h += "<fieldset class=\"lp-group\"><legend>" + grp[0] + "</legend>";
      grp[1].forEach(function (row, ri) {
        h += "<label class=\"lp-row\"><input type=\"checkbox\" data-g=\"" + gi + "\" data-r=\"" + ri + "\"> <span class=\"lp-sw\">" + row[2] + (row[4] || "") + "</span> <span class=\"lp-name\">" + row[1] + "</span></label>";
        if (row[3]) h += "<p class=\"lp-hint\">" + row[3] + "</p>";
      });
      h += "</fieldset>";
    });
    panel.innerHTML = h;
    PANEL.forEach(function (grp, gi) { grp[1].forEach(function (row, ri) {
      var cb = panel.querySelector("input[data-g=\"" + gi + "\"][data-r=\"" + ri + "\"]");
      cb.checked = map.hasLayer(row[0]); boxes.push([cb, row[0]]);
      cb.addEventListener("change", function () { if (cb.checked) row[0].addTo(map); else map.removeLayer(row[0]); });
    }); });
    map.on("layeradd layerremove", function () { boxes.forEach(function (b) { b[0].checked = map.hasLayer(b[1]); }); });
  }
  // Old maps: one "Choose a map" list on the map itself, a Today button to clear it, and a fade slider once a map is chosen.
  if (allOld.length) {
    var OldCtl = L.Control.extend({ options: { position: "topright" }, onAdd: function () {
      var d = L.DomUtil.create("div", "oldmap-ctl");
      d.innerHTML = "<p class=\"oc-h\">Old maps</p><div class=\"oc-row\">" +
        "<button type=\"button\" class=\"oc-today\" aria-pressed=\"true\">Today</button>" +
        "<select aria-label=\"Choose an old map\"><option value=\"\">Choose a map…</option>" +
        allOld.map(function (m, i) { return "<option value=\"" + i + "\">" + esc(m.name) + "</option>"; }).join("") + "</select></div>" +
        "<label class=\"oc-fade\" hidden>Fade map <input type=\"range\" min=\"10\" max=\"100\" value=\"85\" aria-label=\"Fade the old map\"></label>" +
        "<label class=\"oc-fade oc-lines\">Fade lines <input type=\"range\" min=\"0\" max=\"100\" value=\"100\" aria-label=\"Fade the river and drainage lines\"></label>" +
        "<a class=\"oc-src\" href=\"#map-notes\" hidden>About the old maps</a>";
      L.DomEvent.disableClickPropagation(d); L.DomEvent.disableScrollPropagation(d);
      var fade = d.querySelector(".oc-fade"), src = d.querySelector(".oc-src"), sel = d.querySelector("select"), today = d.querySelector(".oc-today");
      function show(i) {
        allOld.forEach(function (m) { if (map.hasLayer(m.layer)) map.removeLayer(m.layer); });
        if (i !== "") allOld[+i].layer.addTo(map);
        sel.value = i;
        today.setAttribute("aria-pressed", i === "" ? "true" : "false");
        fade.hidden = src.hidden = i === "";
      }
      today.addEventListener("click", function () { show(""); });
      sel.addEventListener("change", function () { show(sel.value); });
      fade.querySelector("input").addEventListener("input", function (e) {
        oldOpacity = e.target.value / 100;
        allOld.forEach(function (m) { m.layer.eachLayer(function (l) { l.setOpacity(oldOpacity); }); });
      });
      d.querySelector(".oc-lines input").addEventListener("input", function (e) {
        map.getPane("water").style.opacity = e.target.value / 100;
      });
      src.addEventListener("click", function () { var n = document.getElementById("map-notes"); if (n) n.open = true; });
      return d;
    } });
    new OldCtl().addTo(map);
  }

  var all = L.featureGroup(stops.getLayers().filter(function (l) { return !/Meander/.test(l.options.title || ""); }));
  if (!all.getLayers().length || DATA.fitRiver) all = L.featureGroup(riverLayer.getLayers());   // frame the whole river line (Camac draft)
  if (OPTS.planning) all = L.latLngBounds((function flat(a) { return typeof a[0] === "number" ? [a] : [].concat.apply([], a.map(flat)); })(readPlans));
  function home() { if (OPTS.planning) return map.fitBounds(all, { paddingTopLeft: [30, 90], paddingBottomRight: [30, 30] });
    map.fitBounds(all.getBounds(), { padding: map.getSize().x < 500 ? [10, 10] : [28, 28] }); }
  home();
  if (window.poddleMapSafe) poddleMapSafe(map, home);
  var q = /[?&]mill=([\w-]+)/.exec(location.search);
  if (q && byId[q[1]]) { var mk = byId[q[1]]; if (/^plan-/.test(q[1])) planning.addTo(map); if (mk.getBounds) map.fitBounds(mk.getBounds(), { maxZoom: 18, padding: [40, 40] }); else map.setView(mk.getLatLng(), 17); mk.openPopup(); }
  // ?at=lat,lon&n=Name drops a temporary marker for one place on the walk or a meander (no extra layer)
  var at = /[?&]at=(-?[\d.]+),(-?[\d.]+)/.exec(location.search);
  if (at) {
    var nm = /[?&]n=([^&]+)/.exec(location.search);
    var label = nm ? decodeURIComponent(nm[1].replace(/\+/g, " ")) : "This place";
    var here = L.marker([+at[1], +at[2]], { icon: L.divIcon({ className: "pin-here", iconSize: [18, 18], iconAnchor: [9, 9] }), title: label })
      .bindPopup("<div class=\"pop\"><p class=\"pk\">Approximate position</p><h3>" + esc(label) + "</h3><a href=\"javascript:history.back()\">← Back to the page</a></div>", { maxWidth: 240 })
      .addTo(map);
    map.setView(here.getLatLng(), 16); here.openPopup();
  }
  // ?meander=slug shows the meander and its places
  var mq = /[?&]meander=([\w-]+)/.exec(location.search);
  if (mq) {
    var md = (DATA.meanders || []).filter(function (m) { return m.slug === mq[1]; })[0];
    if (md) {
      var g = L.featureGroup();
      md.pts.forEach(function (p) {
        L.marker([p[1], p[2]], { icon: L.divIcon({ className: "pin-here", iconSize: [14, 14], iconAnchor: [7, 7] }), title: p[0] })
          .bindPopup("<div class=\"pop\"><p class=\"pk\">" + esc(md.name) + "</p><h3>" + esc(p[0]) + "</h3><a href=\"" + p[3] + "\">Read more →</a></div>", { maxWidth: 240 })
          .addTo(g);
      });
      g.addTo(map);
      if (g.getLayers().length) map.fitBounds(g.getBounds().pad(0.3));
      if (meanderById[md.slug]) meanderById[md.slug].openPopup();
    }
  }
})();
