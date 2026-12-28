/* Photo gallery and picture carousel: picking a thumbnail shows that picture large, with its caption.
   A carousel (Dec 2026) also has Previous/Next buttons, a "3 of 14" count, answers the arrow keys and a
   swipe on a phone, and its large picture opens full size in the viewer (lightbox.js).
   Without JavaScript the thumbnails are plain links to the full-size pictures. */
(function () {
  var boxes = document.querySelectorAll(".gallery");
  for (var b = 0; b < boxes.length; b++) (function (box) {
    if (box.getAttribute("data-ready")) return;
    box.setAttribute("data-ready", "1");
    var big = box.querySelector(".gal-stage img"), cap = box.querySelector(".gal-cap");
    var zoom = box.querySelector(".gal-zoom"), count = box.querySelector(".gal-count");
    var thumbs = box.querySelectorAll(".gal-thumb"), cur = 0;
    function show(k) {
      k = (k + thumbs.length) % thumbs.length;
      var t = thumbs[k];
      big.src = t.getAttribute("data-sm") || t.getAttribute("href");
      big.alt = cap.textContent = t.getAttribute("data-cap");
      if (zoom) zoom.setAttribute("href", t.getAttribute("href"));
      if (count) count.textContent = (k + 1) + " of " + thumbs.length;
      for (var j = 0; j < thumbs.length; j++) thumbs[j].removeAttribute("aria-current");
      t.setAttribute("aria-current", "true");
      cur = k;
    }
    for (var k = 0; k < thumbs.length; k++) (function (k) {
      thumbs[k].addEventListener("click", function (e) { e.preventDefault(); show(k); });
    })(k);
    var prev = box.querySelector(".gal-prev"), next = box.querySelector(".gal-next");
    if (prev) prev.addEventListener("click", function () { show(cur - 1); });
    if (next) next.addEventListener("click", function () { show(cur + 1); });
    if (!box.classList.contains("carousel")) return;
    box.classList.add("live");   // the Previous/Next buttons only show once they work
    box.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { show(cur - 1); e.preventDefault(); }
      else if (e.key === "ArrowRight") { show(cur + 1); e.preventDefault(); }
    });
    var x0 = null, y0 = 0, stage = box.querySelector(".gal-stage");
    stage.addEventListener("touchstart", function (e) {
      if (e.touches.length !== 1) { x0 = null; return; }
      x0 = e.touches[0].clientX; y0 = e.touches[0].clientY;
    }, { passive: true });
    stage.addEventListener("touchend", function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      x0 = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > 1.5 * Math.abs(dy)) show(cur + (dx < 0 ? 1 : -1));
    }, { passive: true });
  })(boxes[b]);
})();
