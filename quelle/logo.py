"""Erzeugt das Apollo-Logo (Bildmarke + Wortmarke) als SVG mit Text in Pfaden."""
import os, subprocess
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
NAVY, GOLD = '#14284B', '#D9A21B'
FONT_DIR = '/usr/share/fonts/opentype/inter/'


def text_path(text, font_file, size, x, y, tracking=0.0):
    f = TTFont(FONT_DIR + font_file)
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    upm = f['head'].unitsPerEm
    s = size / upm
    pen = SVGPathPen(gs)
    cx = 0.0
    for ch in text:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (s, 0, 0, -s, x + cx, y))
        gs[g].draw(tp)
        cx += gs[g].width * s + tracking * size
    return pen.getCommands(), cx - tracking * size


def mark(cx, cy, r, ring, sun):
    """Bildmarke: Sonne über Horizontlinie mit Umlaufbahn."""
    return f'''<g>
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ring}" stroke-width="{r*0.13:.2f}"/>
  <path d="M{cx-r*0.58:.2f} {cy+r*0.22:.2f} A{r*0.58:.2f} {r*0.58:.2f} 0 0 1 {cx+r*0.58:.2f} {cy+r*0.22:.2f} Z" fill="{sun}"/>
  <rect x="{cx-r*0.78:.2f}" y="{cy+r*0.34:.2f}" width="{r*1.56:.2f}" height="{r*0.12:.2f}" rx="{r*0.06:.2f}" fill="{ring}"/>
  <rect x="{cx-r*0.52:.2f}" y="{cy+r*0.55:.2f}" width="{r*1.04:.2f}" height="{r*0.10:.2f}" rx="{r*0.05:.2f}" fill="{ring}" opacity="0.55"/>
</g>'''


def wordmark(main_color, sub_color, ring, sun):
    h = 120
    m = mark(58, 60, 48, ring, sun)
    p1, w1 = text_path('APOLLO', 'Inter-ExtraBold.otf', 60, 130, 70, tracking=0.06)
    p2, w2 = text_path('FACILITY MANAGEMENT', 'Inter-SemiBold.otf', 17.2, 132, 100, tracking=0.16)
    w = int(130 + max(w1, w2) + 8)
    return w, h, f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Apollo Facility Management">
{m}
<path d="{p1}" fill="{main_color}"/>
<path d="{p2}" fill="{sub_color}"/>
</svg>
'''


def icon(bg):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128">
<rect width="128" height="128" rx="26" fill="{bg}"/>
{mark(64, 62, 44, '#FFFFFF', GOLD)}
</svg>
'''


if __name__ == '__main__':
    os.makedirs(OUT + '/img', exist_ok=True)
    w, h, svg = wordmark(NAVY, '#4B5B73', NAVY, GOLD)
    open(OUT + '/img/logo-wortmarke.svg', 'w').write(svg)
    _, _, svgw = wordmark('#FFFFFF', '#C9D3E3', '#FFFFFF', GOLD)
    open(OUT + '/img/logo-wortmarke-weiss.svg', 'w').write(svgw)
    open(OUT + '/img/logo.svg', 'w').write(icon(NAVY))
    for name, size in [('favicon-32.png', 32), ('apple-touch-icon.png', 180), ('logo-192.png', 192), ('logo-512.png', 512)]:
        subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), OUT + '/img/logo.svg', '-o', OUT + '/' + name], check=True)
    print('Wortmarke', w, 'x', h)
