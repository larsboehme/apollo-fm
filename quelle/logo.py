"""Apollo Facility Management – Logo (Serifen-Wortmarke, Variante C) und Favicon, Text in Pfaden.
Varianten A/B bleiben als Funktionen erhalten, werden aber nicht exportiert."""
import os, subprocess
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

G = '/usr/share/fonts/truetype/google-fonts/ofl/'
FONTS = {
    'mont': G + 'montserrat/Montserrat[wght].ttf',
    'dm': G + 'dmsans/DMSans[opsz,wght].ttf',
    'gelasio': G + 'gelasio/Gelasio[wght].ttf',
}
NAVY, GOLD, GREY = '#14284B', '#C9952B', '#5A6780'
OUT = os.path.dirname(os.path.abspath(__file__))


@lru_cache(None)
def font(key, wght, opsz=None):
    f = TTFont(FONTS[key])
    if 'fvar' in f:
        loc = {'wght': wght}
        if opsz and any(a.axisTag == 'opsz' for a in f['fvar'].axes):
            loc['opsz'] = opsz
        f = instancer.instantiateVariableFont(f, loc)
    return f


def advance(key, wght, text, size, tracking, opsz=None):
    f = font(key, wght, opsz)
    gs, cmap, s = f.getGlyphSet(), f.getBestCmap(), size / f['head'].unitsPerEm
    w = sum(gs[cmap[ord(c)]].width * s for c in text)
    return w + tracking * size * (len(text) - 1)


def text(key, wght, txt, size, x, y, tracking=0.0, opsz=None, kern=True):
    """Liefert (Pfad-d, Breite, Ink-Bounds). y = Grundlinie."""
    f = font(key, wght, opsz)
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    s = size / f['head'].unitsPerEm
    pen = SVGPathPen(gs)
    bp = BoundsPen(gs)
    cx = 0.0
    for c in txt:
        g = cmap[ord(c)]
        t = (s, 0, 0, -s, x + cx, y)
        gs[g].draw(TransformPen(pen, t))
        gs[g].draw(TransformPen(bp, t))
        cx += gs[g].width * s + tracking * size
    return pen.getCommands(), cx - tracking * size, bp.bounds


def tracking_for(key, wght, txt, size, target, opsz=None):
    base = advance(key, wght, txt, size, 0, opsz)
    return (target - base) / (size * (len(txt) - 1))


def svg(w, h, body, label='Apollo Facility Management'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'role="img" aria-label="{label}">\n{body}\n</svg>\n')


# ---------- A: reine Wortmarke ----------
def wortmarke(c_main=NAVY, c_sub=GREY, c_acc=GOLD):
    d1, w1, b1 = text('mont', 600, 'APOLLO', 64, 0, 64, tracking=0.16)
    # Ink-Breite von APOLLO (ohne Laufweite am Ende)
    ink_l, ink_r = b1[0], b1[2]
    target = ink_r - ink_l
    sub = 'FACILITY MANAGEMENT'
    tr = tracking_for('mont', 500, sub, 12.5, target)
    d2, w2, b2 = text('mont', 500, sub, 12.5, ink_l - 0.4, 104, tracking=tr)
    rule_y = 80
    body = (f'<g transform="translate({-ink_l + 2:.2f} 0)">'
            f'<path d="{d1}" fill="{c_main}"/>'
            f'<rect x="{ink_l:.2f}" y="{rule_y}" width="{target:.2f}" height="1.6" fill="{c_acc}"/>'
            f'<path d="{d2}" fill="{c_sub}"/></g>')
    return svg(target + 4, 110, body)


# ---------- B: Monogramm + Wortmarke ----------
def monogramm_pfade(x, y, s, fg='#FFFFFF', acc=GOLD, bg=NAVY, tile=True):
    """Quadrat (Kantenlänge s) mit geometrischem A als Giebel: zwei Schenkel + goldener Querbalken."""
    k = s / 100
    t = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{7 * k:.2f}" fill="{bg}"/>' if tile else ''
    # A als Giebel: Außenkontur und ausgesparte Innenfläche (Strichstärke ~12)
    ax = lambda v: x + v * k
    ay = lambda v: y + v * k
    a = (f'<path d="M{ax(21)} {ay(80)} L{ax(50)} {ay(20)} L{ax(79)} {ay(80)} L{ax(66.5)} {ay(80)} '
         f'L{ax(50)} {ay(45.5)} L{ax(33.5)} {ay(80)} Z" fill="{fg}"/>')
    bar = f'<rect x="{ax(37.2)}" y="{ay(60)}" width="{25.6 * k:.2f}" height="{8.5 * k:.2f}" fill="{acc}"/>'
    return t + a + bar


def monogramm_logo(c_main=NAVY, c_sub=GREY, tile_bg=NAVY, tile_fg='#FFFFFF'):
    s = 92
    m = monogramm_pfade(0, 4, s, fg=tile_fg, bg=tile_bg)
    d1, w1, b1 = text('dm', 700, 'Apollo', 56, 116, 56, tracking=-0.015, opsz=40)
    d2, w2, b2 = text('dm', 500, 'Facility Management', 19.5, 117.5, 87, tracking=0.01, opsz=14)
    w = 116 + max(w1, w2) + 4
    return svg(w, 100, m + f'<path d="{d1}" fill="{c_main}"/><path d="{d2}" fill="{c_sub}"/>')


# ---------- C: Serifen-Wortmarke mit Trennlinie ----------
def serif_logo(c_main=NAVY, c_sub=GREY, c_acc=GOLD):
    d1, w1, b1 = text('gelasio', 600, 'Apollo', 62, 0, 62, tracking=0.0)
    x2 = w1 + 24
    line = f'<rect x="{w1 + 12:.2f}" y="14" width="2" height="54" fill="{c_acc}"/>'
    d2, w2, _ = text('mont', 600, 'FACILITY', 15.5, x2, 37, tracking=0.2)
    d3, w3, _ = text('mont', 600, 'MANAGEMENT', 15.5, x2, 60, tracking=0.2)
    w = x2 + max(w2, w3) + 4
    return svg(w, 80, f'<path d="{d1}" fill="{c_main}"/>{line}<path d="{d2}" fill="{c_sub}"/><path d="{d3}" fill="{c_sub}"/>')


def icon_svg(bg=NAVY):
    d, w, b = text('gelasio', 700, 'A', 96, 0, 0)
    gw, gh = b[2] - b[0], b[3] - b[1]
    x = (128 - gw) / 2 - b[0]
    y = 18 + gh - (b[3])  # Oberkante auf 18 px
    d, w, b = text('gelasio', 700, 'A', 96, x, 18 - b[1])
    return svg(128, 128, f'<rect width="128" height="128" rx="10" fill="{bg}"/><path d="{d}" fill="#FFFFFF"/>'
                         f'<rect x="30" y="{b[3] + 9:.1f}" width="68" height="5" fill="{GOLD}"/>')


if __name__ == '__main__':
    a = os.path.join(OUT, 'assets')
    W = lambda n, t: open(os.path.join(a, n), 'w').write(t)
    W('img/logo-wortmarke.svg', serif_logo(NAVY, GREY, '#FFFFFF'))
    W('img/logo-wortmarke-weiss.svg', serif_logo('#FFFFFF', '#C9D3E3', '#FFFFFF'))
    W('img/logo.svg', icon_svg())
    for n, px in [('favicon-32.png', 32), ('apple-touch-icon.png', 180), ('logo-192.png', 192), ('logo-512.png', 512)]:
        subprocess.run(['rsvg-convert', '-w', str(px), '-h', str(px), os.path.join(a, 'img/logo.svg'), '-o', os.path.join(a, n)], check=True)
    print(open(os.path.join(a, 'img/logo-wortmarke.svg')).read()[:200])
