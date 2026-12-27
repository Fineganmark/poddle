"""Put a small "poddle.ie" watermark on the site's pictures at publish time (Dec 2026).

The pictures in the repository stay clean. The publish workflow (pages.yml) runs
this on its own throwaway copy just before uploading, so the live site shows
watermarked pictures while img/ keeps the originals. To change the wording, size,
position or strength, edit the settings below and push: every picture updates on
the next publish.

Both the full-size pictures (opened by clicking) and the small copies in img/sm
are marked, normally bottom-right; if that corner is much busier than the
bottom-left (a drawing's notes, printed lettering) it goes bottom-left, and
CORNER below can fix the corner for any one picture. Left alone: the old-map layers and tiles of the interactive map
(img/oldmaps, img/dhm), shop covers, newspaper scans and clippings, the home
page photo band and the social-sharing card, SVG drawings, and anything smaller
than MIN_SIDE pixels.

It refuses to run outside GitHub Actions unless given --here, so the clean
originals are not overwritten by mistake. To preview:
    python3 scripts/watermark.py --preview img/tymon-lake-path.jpg out.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageStat

TEXT = "poddle.ie"
OPACITY = 0.7          # 0 = invisible, 1 = solid
SIZE = 0.045           # text height as a share of the picture's shorter side
MIN_SIZE_W = 0.028     # ...but at least this share of its width
MIN_SIDE = 300         # skip pictures smaller than this
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "YoungSerif-Regular.ttf")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img")

SKIP_DIRS = ("oldmaps", "dhm", "shop", "scans", "news", "sm/scans", "sm/news", "sm/shop")
SKIP_FILES = ("hero-mount-argus", "og-poddle", "poster-preview")


def skipped(rel):
    rel = rel.replace(os.sep, "/")
    if any(rel.startswith(d + "/") for d in SKIP_DIRS):
        return True
    base = os.path.basename(rel)
    return any(base.startswith(s) for s in SKIP_FILES)


# Pictures whose bottom-right corner holds something that must stay readable
# (a title block, a credit). Corners: "br", "bl", "tr", "tl".
CORNER = {"eiar-catchment": "tl"}


def place(rgb, tw, th, m, name=""):
    """Bottom-right, or bottom-left when the bottom-right is clearly busier
    (printed lettering, a drawing's notes), or the corner set in CORNER."""
    w, h = rgb.size
    spots = {"br": (w - tw - m, h - th - m), "bl": (m, h - th - m), "tr": (w - tw - m, m), "tl": (m, m)}
    if name in CORNER:
        return spots[CORNER[name]]
    edges = rgb.convert("L").filter(ImageFilter.FIND_EDGES)
    def busy(k):
        x, y = spots[k]
        return ImageStat.Stat(edges.crop((x - m // 2, y - m // 2, x + tw + m // 2, y + th + m // 2))).mean[0]
    return spots["bl"] if busy("br") > 2 * busy("bl") + 6 else spots["br"]


def mark(im, name=""):
    """Return the picture with the watermark in its bottom-right corner."""
    mode = im.mode
    rgb = im.convert("RGB")
    w, h = rgb.size
    size = max(14, round(SIZE * min(w, h) * (1 if w / h < 1.6 else 0.9)), round(MIN_SIZE_W * w))
    f = ImageFont.truetype(FONT, size)
    l, t, r, b = f.getbbox(TEXT)
    m = round(size * 0.7)
    x, y = place(rgb, r - l, b - t, m, name)
    x, y = x - l, y - t
    # dark text on light corners (maps, paper), white text on dark ones
    box = rgb.convert("L").crop((max(0, x + l), max(0, y + t), min(w, x + r), min(h, y + b)))
    light = ImageStat.Stat(box).mean[0] > 150
    fg, halo = ((40, 40, 40), (255, 255, 255)) if light else ((255, 255, 255), (0, 0, 0))
    glow = Image.new("L", rgb.size, 0)
    ImageDraw.Draw(glow).text((x, y), TEXT, font=f, fill=255, stroke_width=max(1, size // 10), stroke_fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(max(1, size / 8)))
    rgb = Image.composite(Image.new("RGB", rgb.size, halo), rgb, glow.point(lambda v: int(v * OPACITY * 0.6)))
    txt = Image.new("L", rgb.size, 0)
    ImageDraw.Draw(txt).text((x, y), TEXT, font=f, fill=255)
    rgb = Image.composite(Image.new("RGB", rgb.size, fg), rgb, txt.point(lambda v: int(v * OPACITY)))
    if mode == "L":
        return rgb.convert("L")
    if mode in ("RGBA", "LA", "P") and im.convert("RGBA").getextrema()[3][0] < 255:
        rgb.putalpha(im.convert("RGBA").getchannel("A"))
    return rgb


def mark_file(src, dst=None):
    im = Image.open(src)
    fmt = im.format
    icc = im.info.get("icc_profile")
    im = ImageOps.exif_transpose(im)
    if min(im.size) < MIN_SIDE:
        return False
    name = os.path.basename(src).split(".")[0]
    out = mark(im, name)
    kw = {"icc_profile": icc} if icc else {}
    dst = dst or src
    ext = os.path.splitext(dst)[1].lower()
    if ext in (".jpg", ".jpeg"):
        out.convert("L" if out.mode == "L" else "RGB").save(dst, "JPEG", quality=86, **kw)
    elif ext == ".webp":
        out.save(dst, "WEBP", quality=72 if "/sm/" in dst.replace(os.sep, "/") else 82, method=4, **kw)
    else:
        out.save(dst, fmt or "PNG", **kw)
    return True


def main():
    if "--preview" in sys.argv:
        i = sys.argv.index("--preview")
        mark_file(sys.argv[i + 1], sys.argv[i + 2])
        return
    if not os.environ.get("GITHUB_ACTIONS") and "--here" not in sys.argv:
        sys.exit("watermark.py marks pictures in place; it runs only in the publish workflow (or pass --here).")
    n = s = 0
    for d, _, files in os.walk(ROOT):
        for f in files:
            if not f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                continue
            src = os.path.join(d, f)
            rel = os.path.relpath(src, ROOT)
            if skipped(rel):
                s += 1
                continue
            try:
                n += mark_file(src)
            except Exception as e:  # never stop a publish over one picture
                print("skipped", rel, e)
    print(f"watermarked {n} pictures ({s} left alone by rule)")


if __name__ == "__main__":
    main()
