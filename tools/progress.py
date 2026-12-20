# Redraws the "Currently learning" badges from learning.json
# and keeps the README alt text matching.
import json
import re
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
SCALE = 0.0124
GAP = 0.9  # extra space between letters
BAR = 96

font = TTFont(sys.argv[1])
glyphs = font.getGlyphSet()
cmap = font.getBestCmap()


def glyph(char, x):
    name = cmap[ord(char)]
    pen = SVGPathPen(glyphs)
    glyphs[name].draw(pen)
    path = f'<path transform="translate({x:.2f} 20.40) scale({SCALE:.5f} -{SCALE:.5f})" d="{pen.getCommands()}"/>'
    return path, font["hmtx"][name][0] * SCALE


def redraw(name, percent):
    file = ROOT / "images" / "badges" / f"{name.lower()}-progress.svg"
    svg = file.read_text()
    bar_x = float(re.search(r'<rect x="([\d.]+)" y="12" width="96"', svg).group(1))

    # the number goes just after the bar
    x = bar_x + BAR + 9
    paths = []
    for char in f"{percent}%":
        path, width = glyph(char, x)
        paths.append(path)
        x += width + GAP
    width = round(x - GAP) + 12

    # drop the old number, keep the name and icon
    for match in re.finditer(r'<path transform="translate\(([\d.]+) 20\.40\)[^>]*/>', svg):
        if float(match.group(1)) > bar_x + BAR:
            svg = svg.replace(match.group(0), "", 1)
    svg = svg.replace("</g></svg>", "".join(paths) + "</g></svg>")

    svg = re.sub(r'width="\d+" height="38" viewBox="0 0 \d+ 38"', f'width="{width}" height="38" viewBox="0 0 {width} 38"', svg)
    svg = re.sub(r'(<rect x="\.5" y="\.5" width=")\d+', rf"\g<1>{width - 1}", svg)
    svg = re.sub(r'(<rect x="3" y="3" width=")\d+', rf"\g<1>{width - 6}", svg)
    svg = re.sub(rf'(<rect x="{bar_x:g}" y="12" width=")[\d.]+(" height="8" rx="4" fill="url)',
                 rf"\g<1>{round(BAR * percent / 100, 1):g}\g<2>", svg)
    svg = re.sub(r'aria-label="[^"]*"', f'aria-label="{name}, {percent}% learned"', svg)
    file.write_text(svg)


learning = json.loads((ROOT / "learning.json").read_text())
readme = ROOT / "README.md"
text = readme.read_text()
for name, percent in learning.items():
    percent = max(0, min(100, int(percent)))
    redraw(name, percent)
    text = re.sub(rf'alt="{re.escape(name)}, \d+% learned"', f'alt="{name}, {percent}% learned"', text)
    # new link each time, so GitHub doesn't show an old saved picture
    text = re.sub(rf'src="images/badges/{name.lower()}-progress\.svg(\?v=\d+)?"', f'src="images/badges/{name.lower()}-progress.svg?v={percent}"', text)
    print(f"{name}: {percent}%")
readme.write_text(text)
