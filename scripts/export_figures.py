#!/usr/bin/env python3
"""Export each diagram of visual-summary.html as a PNG, for pasting into Notion.

Notion cannot take inline SVG, so the diagrams have to become raster images. This
renders the page once in headless Chrome at 2x and crops each one out of it, so
they stay pixel-identical to the web page and the PDF.

Only the legend and the drawing are cropped -- NOT the heading, caption or
takeaway. Those travel as real Markdown next to the image, so in Notion they stay
searchable and editable instead of being frozen into a picture.

    python3 scripts/export_figures.py          -> figures/fig-NN-<slug>.png

The page itself is left untouched: the box-reporting hook is injected into a
temporary copy, not into the shipped file.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "visual-summary.html"
OUT = ROOT / "figures"
SCALE = 2
WIDTH = 980
PAD = 12          # css px of breathing room kept around each drawing

PROBE = """
<script>
(function () {
  var out = [];
  document.querySelectorAll('figure').forEach(function (f) {
    var h = f.querySelector('h2');
    var svg = f.querySelector('svg');
    var lead = f.querySelector('.legend') || svg;      // legend belongs with the drawing
    var a = lead.getBoundingClientRect(), b = svg.getBoundingClientRect();
    out.push({
      title: h ? h.textContent.trim() : '',
      x: b.left + scrollX, y: a.top + scrollY,
      w: b.width, h: (b.bottom - a.top)
    });
  });
  var pre = document.createElement('pre');
  pre.id = 'figboxes';
  pre.textContent = JSON.stringify(out);
  document.body.appendChild(pre);
})();
</script>
"""


def slug(title):
    # the section marker is a <span> glued to the heading text: "3What..." for a
    # numbered figure, "AAppendix..." for a lettered one
    t = re.sub(r'^(\d+|[A-Z](?=[A-Z]))', '', title).strip()
    # "Appendix - the coil configuration" says nothing on its own, and two
    # appendices would collide: take what comes after the dash instead
    if t.lower().startswith('appendix') and '—' in t:
        t = t.split('—', 1)[1]
    t = re.split(r'[:,—]', t)[0].strip().lower()
    t = re.sub(r'^(the|where|what|which)\s+', '', t)
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    # four words is enough to name a figure; more just trails filler
    return '-'.join(t.split('-')[:4])[:34].rstrip('-')


def chrome(args, tmp):
    return subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
         "--hide-scrollbars", "--force-color-profile=srgb",
         "--blink-settings=preferredColorScheme=1",
         f"--user-data-dir={tmp}/cd", "--virtual-time-budget=6000"] + args,
        capture_output=True, text=True, timeout=180)


def main():
    html = SRC.read_text()
    with tempfile.TemporaryDirectory() as td:
        probe = Path(td) / "probe.html"
        probe.write_text(html.replace("</body>", PROBE + "</body>"))
        url = probe.as_uri() + "?print=1"

        # 1. where is each figure
        dom = chrome(["--dump-dom", f"--window-size={WIDTH},2000", url], td).stdout
        m = re.search(r'<pre id="figboxes">(.*?)</pre>', dom, re.S)
        if not m:
            sys.exit("could not read figure boxes from the page")
        boxes = json.loads(m.group(1).replace("&quot;", '"'))
        total = int(max(b["y"] + b["h"] for b in boxes)) + 80

        # 2. one full-page shot at 2x
        shot = Path(td) / "page.png"
        chrome([f"--force-device-scale-factor={SCALE}",
                f"--window-size={WIDTH},{total}",
                f"--screenshot={shot}", url], td)
        if not shot.exists():
            sys.exit("chrome produced no screenshot")

        # 3. crop
        OUT.mkdir(exist_ok=True)
        for old in OUT.glob("fig-*.png"):
            old.unlink()
        img = Image.open(shot)
        made = []
        for i, b in enumerate(boxes, 1):
            box = (max(int((b["x"] - PAD) * SCALE), 0),
                   max(int((b["y"] - PAD) * SCALE), 0),
                   min(int((b["x"] + b["w"] + PAD) * SCALE), img.width),
                   min(int((b["y"] + b["h"] + PAD) * SCALE), img.height))
            name = f"fig-{i:02d}-{slug(b['title'])}.png"
            img.crop(box).save(OUT / name, optimize=True)
            made.append((name, b["title"]))
            print(f"{name:<44}{(OUT / name).stat().st_size // 1024:>5} KB   {b['title']}")
    shutil.rmtree(Path(td), ignore_errors=True)
    print(f"\n{len(made)} figures -> {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
