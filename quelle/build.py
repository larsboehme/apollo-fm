"""Baut apollo-fm.de als statische Website.

  python3 build.py            -> ../docs     (für GitHub Pages, saubere URLs)
  python3 build.py vorschau   -> ../vorschau (Links auf index.html, für Vorschau ohne Webserver)
"""
import os, re, sys, json, shutil, html
from datetime import date
from PIL import Image
from inhalte import *
from details import DETAILS, ABLAUF_LEISTUNG, WARUM, ZIELGRUPPEN, PAKETE, UEBER_UNS, DUISBURG, BRANCHEN_SEITEN, NIEDERRHEIN

HIER = os.path.dirname(os.path.abspath(__file__))
MODUS = sys.argv[1] if len(sys.argv) > 1 else 'live'
VORSCHAU = MODUS == 'vorschau'
OUT = os.path.join(HIER, '..', 'vorschau' if VORSCHAU else 'docs')
E = html.escape
STAND = '30.12.2026'

offen = [k for k in ('firma', 'vertreten_durch', 'verantwortlich', 'mail_anbieter') if not RECHTLICHES[k]]
if not ENTWURF and offen:
    sys.exit('Abbruch: ENTWURF=False, aber diese Pflichtangaben fehlen noch: ' + ', '.join(offen))

if not ENTWURF and not VORSCHAU and not re.fullmatch(r'https://script\.google\.com/macros/s/[\w-]+/exec', FORM_ENDPOINT):
    sys.exit('Abbruch: FORM_ENDPOINT in inhalte.py ist keine Web-App-Adresse (https://script.google.com/macros/s/…/exec).')

ANZEIGENAME = RECHTLICHES['firma'] or MARKE   # bis zur Gründung nur die Marke, kein Rechtsformzusatz
ENDPOINT = '' if (ENTWURF or VORSCHAU) else FORM_ENDPOINT

# ---------------- Icons (Lucide, ISC-Lizenz) ----------------
I = {
    'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/>',
    'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    'doc': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    'check': '<path d="M20 6 9 17l-5-5"/>',
    'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
    'close': '<path d="M18 6 6 18M6 6l12 12"/>',
    'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    'euro': '<path d="M4 10h12"/><path d="M4 14h9"/><path d="M19 6a7.7 7.7 0 0 0-5.2-2A7.9 7.9 0 0 0 6 12c0 4.4 3.5 8 7.8 8 2 0 3.8-.8 5.2-2"/>',
    'user': '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    'eye': '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
    'droplet': '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
    'sparkles': '<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/><path d="M20 3v4"/><path d="M22 5h-4"/>',
    'window': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 12h18M12 3v18"/>',
    'wrench': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    'stairs': '<path d="M2 21h5v-5h5v-5h5V6h5"/>',
    'hardhat': '<path d="M2 18a1 1 0 0 0 1 1h18a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1H3a1 1 0 0 0-1 1v2z"/><path d="M10 10V5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v5"/><path d="M4 15v-3a6 6 0 0 1 6-6"/><path d="M14 6a6 6 0 0 1 6 6v3"/>',
    'snow': '<path d="M12 2v20M2 12h20M4.93 4.93l14.14 14.14M19.07 4.93 4.93 19.07"/>',
    'leaf': '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
    'box': '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/>',
    'building': '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
    'utensils': '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
    'stethoscope': '<path d="M11 2v2"/><path d="M5 2v2"/><path d="M5 3H4a2 2 0 0 0-2 2v4a6 6 0 0 0 12 0V5a2 2 0 0 0-2-2h-1"/><path d="M8 15a6 6 0 0 0 12 0v-3"/><circle cx="20" cy="10" r="2"/>',
    'chev': '<path d="m6 9 6 6 6-6"/>',
    'pause': '<rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/>',
    'play': '<path d="M7 4v16l13-8z"/>',
    'map': '<path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/><path d="M15 5.764v15"/><path d="M9 3.236v15"/>',
}


def ico(n, cls='ico'):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{I[n]}</svg>')


ORBIT = ('<svg class="hero-orbit" viewBox="0 0 720 720" aria-hidden="true" focusable="false">'
         '<circle cx="360" cy="360" r="350" fill="none" stroke="#8FA6C8" stroke-width="1.5"/>'
         '<circle cx="360" cy="360" r="260" fill="none" stroke="#FFFFFF" stroke-width="1" stroke-dasharray="2 10"/>'
         '<circle cx="360" cy="360" r="170" fill="none" stroke="#8FA6C8" stroke-width="1"/>'
         '<circle cx="610" cy="115" r="9" fill="#8FA6C8"/></svg>')

# ---------------- Pfade ----------------

def link(ziel, tiefe):
    """ziel: '' (Start), 'leistungen/', 'kontakt/', ... ; liefert relativen Link."""
    pre = '../' * tiefe
    if ziel.startswith('#'):
        ziel = '' + ziel
    pfad, _, anker = ziel.partition('#')
    if VORSCHAU:
        pfad = pfad + 'index.html'
    elif pfad == '':
        pfad = './' if tiefe == 0 else ''
    out = pre + pfad
    if out == '':
        out = './'
    return out + ('#' + anker if anker else '')


def bild(name, alt, tiefe, sizes, cls='', eager=False, w=1200, h=None):
    pre = '../' * tiefe
    hh = h or BILDMASSE[name][1]
    ww = BILDMASSE[name][0]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture><source type="image/webp" srcset="{pre}assets/img/{name}-640.webp 640w, {pre}assets/img/{name}-1200.webp {ww}w" sizes="{sizes}">'
            f'<img{" class=" + chr(34) + cls + chr(34) if cls else ""} src="{pre}assets/img/{name}.jpg" alt="{E(alt)}" width="{ww}" height="{hh}" {load}></picture>')


BILDMASSE = {}


def bilder_vorbereiten():
    src = os.path.join(HIER, 'assets', 'img')
    dst = os.path.join(OUT, 'assets', 'img')
    os.makedirs(dst, exist_ok=True)
    for f in sorted(os.listdir(src)):
        p = os.path.join(src, f)
        if f.endswith('.svg'):
            shutil.copy(p, dst)
            continue
        if not f.endswith('.jpg'):
            continue
        name = f[:-4]
        im = Image.open(p).convert('RGB')
        if im.width > 1200:
            im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        BILDMASSE[name] = im.size
        im.save(os.path.join(dst, name + '.jpg'), quality=80, optimize=True, progressive=True)
        im.save(os.path.join(dst, name + '-1200.webp'), quality=76, method=6)
        im.resize((640, round(im.height * 640 / im.width)), Image.LANCZOS).save(os.path.join(dst, name + '-640.webp'), quality=74, method=6)


# ---------------- Seitengerüst ----------------
NAV = [('leistungen/', 'Leistungen'), ('branchen/', 'Branchen'), ('standorte/duisburg/', 'Duisburg'), ('einsatzgebiet/niederrhein/', 'Niederrhein'), ('ueber-uns/', 'Über uns')]


def csp():
    connect = "'self'" + ('' if not ENDPOINT else ' https://script.google.com https://script.googleusercontent.com')   # Apps Script leitet die Antwort um
    return (f"default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; font-src 'self'; "
            f"connect-src {connect}; form-action 'self'; base-uri 'self'; object-src 'none'")


def ld_json():
    org = {
        '@context': 'https://schema.org', '@type': 'HomeAndConstructionBusiness', '@id': URL + '/#unternehmen',
        'name': MARKE, 'url': URL + '/', 'email': EMAIL, 'telephone': TEL_LINK,
        'image': URL + '/assets/og-image.jpg', 'logo': URL + '/assets/logo-512.png',
        'address': {'@type': 'PostalAddress', 'streetAddress': STRASSE, 'postalCode': PLZ, 'addressLocality': ORT,
                    'addressRegion': 'Nordrhein-Westfalen', 'addressCountry': 'DE'},
        'areaServed': AREA,
        'priceRange': 'ab 1.000 € netto/Monat (laufende Unterhaltsreinigung)',
        'sameAs': [],
        'knowsAbout': [l['titel'] for l in LEISTUNGEN],
    }
    if RECHTLICHES['firma']:
        org['legalName'] = RECHTLICHES['firma']
    faq = {'@context': 'https://schema.org', '@type': 'FAQPage',
           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
    site = {'@context': 'https://schema.org', '@type': 'WebSite', '@id': URL + '/#website', 'url': URL + '/', 'name': MARKE, 'inLanguage': 'de-DE',
            'publisher': {'@id': URL + '/#unternehmen'}}
    return ld_tags([org, site, faq])


AREA = ([{'@type': 'AdministrativeArea', 'name': n} for n in ('Niederrhein', 'Ruhrgebiet', 'Düsseldorf')] +
        [{'@type': 'City', 'name': o} for o in dict.fromkeys(ORTE + [o for _, os_ in NIEDERRHEIN['kreise'] + DUISBURG['umland'] for o in os_])])


def ld_tags(objs):
    return ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in objs if x)


def ld_faq(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def ld_service(name, beschreibung, pfad):
    return {'@context': 'https://schema.org', '@type': 'Service', 'name': name, 'serviceType': name, 'description': beschreibung,
            'url': URL + pfad, 'provider': {'@id': URL + '/#unternehmen', '@type': 'HomeAndConstructionBusiness', 'name': MARKE,
                                             'telephone': TEL_LINK, 'address': {'@type': 'PostalAddress', 'streetAddress': STRASSE, 'postalCode': PLZ, 'addressLocality': ORT, 'addressCountry': 'DE'}},
            'areaServed': AREA}


def ld_breadcrumb(crumbs):
    """crumbs: Liste (pfad, name) mit Pfad relativ zur Startseite, z. B. ('leistungen/', 'Leistungen')."""
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': URL + '/' + p} for i, (p, n) in enumerate(crumbs, 1)]}


def seite(pfad, tiefe, titel, beschreibung, inhalt, aktiv='', index=True, ld=False, crumbs=None, ld_extra=None, og=None, schlank=False):
    """schlank=True: Kopf ohne Menü, kurzer Fuß, Schnellkontakt auf #anfrage (Seite für Direktlinks)."""
    pre = '../' * tiefe
    robots = 'index, follow' if (index and not ENTWURF) else 'noindex, nofollow'
    nav_html = ''.join(
        f'<li><a href="{link(h if not h.startswith("#") else h, tiefe)}"{" aria-current=" + chr(34) + "page" + chr(34) if h == aktiv else ""}>{t}</a></li>'
        for h, t in NAV)
    leist = ''.join(f'<li><a href="{link("leistungen/" + l["id"] + "/", tiefe)}">{l["titel"]}</a></li>' for l in LEISTUNGEN)
    og_name = og or 'hero'
    og_url = f'{URL}/assets/img/{og_name}.jpg'
    og_w, og_h = BILDMASSE.get(og_name, (1200, 630))
    ld_html = (ld_json() if ld else '') + ld_tags((ld_extra or []) + ([ld_breadcrumb(crumbs)] if crumbs else []))
    band = ('<div class="draft-bar" role="note"><strong>Entwurf</strong> – nicht veröffentlicht. Registerdaten und Datenschutzangaben werden vor dem Livegang ergänzt.</div>'
            if ENTWURF else '')
    css_extra = ''
    if schlank:
        css_extra = f'\n<link rel="stylesheet" href="{pre}assets/landing.css?v={VERSION}">'
        kopf = f'''<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="{link('', tiefe)}"><img src="{pre}assets/img/logo-wortmarke.svg" alt="{MARKE} – Startseite" width="376" height="80"></a>
    <div class="lp-head-actions"><a class="nav-tel" href="tel:{TEL_LINK}" aria-label="Anrufen: {TEL}">{ico('phone')}<span>{TEL}</span></a><a class="btn btn-gold btn-sm" href="#anfrage">Angebot anfragen</a></div>
  </div>
</header>'''
        fuss = f'''<footer class="site-footer"><div class="wrap lp-foot">
  <span>{E(ANZEIGENAME)}, {STRASSE}, {PLZ} {ORT}</span>
  <ul><li><a href="{link('impressum/', tiefe)}">Impressum</a></li><li><a href="{link('datenschutz/', tiefe)}">Datenschutz</a></li></ul>
</div></footer>'''
    else:
        kopf = f'''<div class="topbar"><div class="wrap topbar-in">
  <ul><li><a href="tel:{TEL_LINK}">{ico('phone')}{TEL}</a></li><li><a href="mailto:{EMAIL}">{ico('mail')}{EMAIL}</a></li></ul>
  <ul><li><span>{ico('pin')}{STRASSE}, {PLZ} {ORT}</span></li><li><span>{ico('map')}{GEBIET_KURZ}</span></li></ul>
</div></div>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="{link('', tiefe)}"><img src="{pre}assets/img/logo-wortmarke.svg" alt="{MARKE} – Startseite" width="376" height="80"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="hauptnavigation" aria-label="Menü öffnen">{ico('menu', 'ico i-open')}{ico('close', 'ico i-close')}</button>
    <nav class="nav" id="hauptnavigation" aria-label="Hauptnavigation">
      <ul>{nav_html}</ul>
      <a class="nav-tel" href="tel:{TEL_LINK}">{ico('phone')}<span>{TEL}</span></a>
      <a class="btn btn-gold btn-sm" href="{link('kontakt/', tiefe)}">Angebot anfragen</a>
    </nav>
  </div>
</header>'''
        fuss = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <img src="{pre}assets/img/logo-wortmarke-weiss.svg" alt="{MARKE}" width="376" height="80" loading="lazy">
        <p>Facility Management und Gebäudereinigung für Gewerbeimmobilien {GEBIET}.</p>
      </div>
      <div><h2>Leistungen</h2><ul>{leist}</ul></div>
      <div><h2>Kontakt</h2><address>{E(ANZEIGENAME)}<br>{STRASSE}<br>{PLZ} {ORT}<br><a href="tel:{TEL_LINK}">{TEL}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></address></div>
      <div><h2>Branchen und Region</h2><ul>
        <li><a href="{link('leistungen/unterhaltsreinigung/', tiefe)}">Unterhaltsreinigung</a></li>
        {''.join(f'<li><a href="{link("branchen/" + b["id"] + "/", tiefe)}">{b["kurztitel"]}</a></li>' for b in BRANCHEN_SEITEN)}
        <li><a href="{link('standorte/duisburg/', tiefe)}">Gebäudereinigung Duisburg</a></li>
        <li><a href="{link('einsatzgebiet/niederrhein/', tiefe)}">Gebäudereinigung Niederrhein</a></li>
      </ul></div>
      <div><h2>Unternehmen</h2><ul>
        <li><a href="{link('ueber-uns/', tiefe)}">Über uns</a></li>
        <li><a href="{link('kontakt/', tiefe)}">Kontakt und Anfrage</a></li>
        <li><a href="{link('impressum/', tiefe)}">Impressum</a></li>
        <li><a href="{link('datenschutz/', tiefe)}">Datenschutz</a></li>
      </ul></div>
    </div>
    <div class="foot-bottom"><span>© 2026 {E(ANZEIGENAME)}</span><span>{STRASSE}, {PLZ} {ORT}</span></div>
  </div>
</footer>'''
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titel)}</title>
<meta name="description" content="{E(beschreibung)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{URL}{pfad}">
<meta http-equiv="Content-Security-Policy" content="{csp()}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#0E1B33">
<meta name="format-detection" content="telephone=no">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="{MARKE}">
<meta property="og:title" content="{E(titel)}">
<meta property="og:description" content="{E(beschreibung)}">
<meta property="og:url" content="{URL}{pfad}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:width" content="{og_w}">
<meta property="og:image:height" content="{og_h}">
<meta name="geo.region" content="DE-NW">
<meta name="geo.placename" content="Duisburg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}assets/img/logo.svg" type="image/svg+xml">
<link rel="icon" href="{pre}assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">
<link rel="manifest" href="{pre}site.webmanifest">
<link rel="preload" href="{pre}assets/fonts/dmsans-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/style.css?v={VERSION}">{css_extra}
{ld_html}
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
{band}
{kopf}
<main id="inhalt" tabindex="-1">
{inhalt}
</main>
{fuss}
<div class="quick" aria-label="Schnellkontakt">
  <a class="btn btn-line" href="tel:{TEL_LINK}">{ico('phone')} Anrufen</a>
  <a class="btn btn-gold" href="{'#anfrage' if schlank else link('kontakt/', tiefe)}">{ico('doc')} Angebot anfragen</a>
</div>
<script src="{pre}assets/site.js?v={VERSION}" defer></script>
</body>
</html>
'''


def checks(punkte):
    return '<ul class="checks">' + ''.join(f'<li>{ico("check")}<span>{E(p)}</span></li>' for p in punkte) + '</ul>'


def cta(tiefe):
    return f'''<section class="band"><div class="wrap"><div class="cta">
  <div><h2>Lassen Sie uns Ihr Objekt ansehen</h2><p>Kostenlose Besichtigung, danach ein Leistungsverzeichnis mit festem Monatspreis.</p></div>
  <div class="cta-actions"><a class="btn btn-gold" href="{link('kontakt/', tiefe)}">{ico('doc')} Angebot anfragen</a><a class="btn btn-ghost" href="tel:{TEL_LINK}">{ico('phone')} {TEL}</a></div>
</div></div></section>'''


def formular(prefix, tiefe, vorwahl=''):
    obj = ['Büro / Verwaltung', 'Gastronomie', 'Arztpraxis', 'Sonstiges Gewerbeobjekt']
    leist = [l['titel'] for l in LEISTUNGEN]
    opt = lambda xs: ''.join(f'<option{" selected" if x == vorwahl else ""}>{E(x)}</option>' for x in xs)
    def feld(name, label, typ='text', req=True, auto='', extra='', hint=''):
        fid = f'{prefix}-{name}'
        hint_html = f'<span class="hint" id="{fid}-hint">{hint}</span>' if hint else ''
        desc = f'{fid}-err' + (f' {fid}-hint' if hint else '')
        return (f'<div class="field"><label for="{fid}">{label}{" <span class=" + chr(34) + "req" + chr(34) + " aria-hidden=" + chr(34) + "true" + chr(34) + ">*</span>" if req else ""}</label>'
                f'<input id="{fid}" name="{name}" type="{typ}"{" required" if req else ""}{" autocomplete=" + chr(34) + auto + chr(34) if auto else ""} aria-describedby="{desc}" {extra}>'
                f'{hint_html}<span class="err" id="{fid}-err" aria-live="polite"></span></div>')
    sel = lambda name, label, xs, req=True: (
        f'<div class="field"><label for="{prefix}-{name}">{label}{" <span class=" + chr(34) + "req" + chr(34) + " aria-hidden=" + chr(34) + "true" + chr(34) + ">*</span>" if req else ""}</label>'
        f'<select id="{prefix}-{name}" name="{name}"{" required" if req else ""} aria-describedby="{prefix}-{name}-err" data-msg="Bitte wählen Sie eine Option."><option value="">Bitte wählen</option>{opt(xs)}</select>'
        f'<span class="err" id="{prefix}-{name}-err" aria-live="polite"></span></div>')
    info = '' if ENDPOINT else f'''  <p class="notice notice-info" data-state="info" role="status" tabindex="-1" hidden>Alle Angaben sind korrekt. Dies ist eine Entwurfsversion, deshalb wurde nichts versendet. Nach der Freischaltung geht die Anfrage an {EMAIL}.</p>
'''
    return f'''<form class="form" data-form="anfrage" data-ziel="{EMAIL}" data-endpoint="{ENDPOINT}" novalidate>
  <p class="notice notice-err err-summary" data-state="summary" role="alert" tabindex="-1" hidden></p>
  <p class="hint">Felder mit <span class="req">*</span> sind Pflichtfelder.</p>
  <div class="form-row">{feld('name', 'Ihr Name', auto='name', extra='minlength="2" maxlength="120"')}{feld('firma', 'Unternehmen', auto='organization', extra='minlength="2" maxlength="160"')}</div>
  <div class="form-row">{feld('email', 'E-Mail', 'email', auto='email', extra='maxlength="200"')}{feld('telefon', 'Telefon', 'tel', req=False, auto='tel', extra='maxlength="40" pattern="[0-9+\\(\\)\\/\\- ]{6,}" data-pattern="Bitte nur Ziffern, Leerzeichen und + ( ) / -."')}</div>
  <div class="form-row">{sel('objektart', 'Art des Objekts', obj)}{feld('ort', 'PLZ und Ort des Objekts', auto='postal-code', extra='minlength="4" maxlength="120"', hint='z. B. 47051 Duisburg')}</div>
  <div class="form-row">{sel('leistung', 'Hauptsächlich gewünschte Leistung', leist)}{feld('flaeche', 'Fläche (ca. m²)', req=False, extra='inputmode="numeric" maxlength="20" pattern="[0-9 .,]*" data-pattern="Bitte nur eine Zahl angeben."')}</div>
  <div class="field"><label for="{prefix}-nachricht">Rhythmus und Wünsche <span class="req" aria-hidden="true">*</span></label>
    <textarea id="{prefix}-nachricht" name="nachricht" required minlength="10" maxlength="5000" aria-describedby="{prefix}-nachricht-err" placeholder="Zum Beispiel: Büro mit 12 Arbeitsplätzen, Reinigung 3× pro Woche nach 18 Uhr, Sanitär täglich"></textarea>
    <span class="err" id="{prefix}-nachricht-err" aria-live="polite"></span></div>
  <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" name="_seite" value="website">
  <div class="field"><label class="consent" for="{prefix}-ds"><input id="{prefix}-ds" type="checkbox" name="datenschutz" value="ja" required aria-describedby="{prefix}-ds-err">
    <span>Ich bin einverstanden, dass meine Angaben zur Bearbeitung der Anfrage verarbeitet werden. Details in der <a href="{link('datenschutz/', tiefe)}">Datenschutzerklärung</a>. <span class="req" aria-hidden="true">*</span></span></label>
    <span class="err" id="{prefix}-ds-err" aria-live="polite"></span></div>
  <p class="hint">Hinweis: Laufende gewerbliche Reinigung bieten wir ab {MINDEST} netto im Monat an.</p>
  <div class="form-actions"><button class="btn btn-gold" type="submit">{ico('doc')} Anfrage senden</button><a class="btn btn-line" href="tel:{TEL_LINK}">{ico('phone')} Lieber anrufen</a></div>
  <p class="notice notice-ok" data-state="ok" role="status" tabindex="-1" hidden>Danke, Ihre Anfrage ist angekommen. Wir melden uns, um einen Termin für die Besichtigung abzustimmen.</p>
  <p class="notice notice-err" data-state="err" role="alert" tabindex="-1" hidden>Die Anfrage konnte gerade nicht gesendet werden. Sie können sie <a data-mailto href="mailto:{EMAIL}">per E-Mail schicken</a> ({EMAIL}) oder uns unter {TEL} anrufen.</p>
{info}</form>'''


def kontakt_aside(tiefe):
    return f'''<div class="aside">
  <div class="aside-card">
    <h2>Direkt erreichen</h2>
    <p>Per Telefon oder E-Mail, wie es Ihnen lieber ist. Ein paar Eckdaten zum Objekt reichen für den ersten Schritt.</p>
    <ul class="c-list">
      <li><a href="tel:{TEL_LINK}">{ico('phone')}<span>{TEL}</span></a></li>
      <li><a href="mailto:{EMAIL}">{ico('mail')}<span>{EMAIL}</span></a></li>
      <li><span class="c-item">{ico('pin')}<span>{STRASSE}, {PLZ} {ORT}</span></span></li>
    </ul>
  </div>
  <div class="aside-box">
    <h2>So geht es weiter</h2>
    {checks(['Wir melden uns und vereinbaren einen Termin', 'Kostenlose Besichtigung vor Ort', 'Leistungsverzeichnis mit festem Monatspreis'])}
  </div>
</div>'''


# ---------------- Seiten ----------------

def karten(t, liste=None):
    return ''.join(f'''<article class="svc{' svc-key' if i == 0 else ''}">
  <div class="svc-media">{bild(l['bild'], l['alt'], t, '(max-width: 600px) 100vw, (max-width: 1080px) 50vw, 300px')}</div>
  <div class="svc-body">{'<span class="svc-tag">Schwerpunkt</span>' if i == 0 else ''}<h3><a href="{link('leistungen/' + l['id'] + '/', t)}">{l['titel']}</a></h3><p>{E(l['kurz'])}</p><span class="svc-more">Mehr erfahren {ico('arrow')}</span></div>
</article>''' for i, l in enumerate(liste or LEISTUNGEN))


def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(q)}{ico("chev")}</summary><div class="faq-a"><p>{E(a)}</p></div></details>' for q, a in items) + '</div>'


def kontakt_karte(t, titel='So erreichen Sie uns'):
    return f'''<div class="hero-card">
  <p class="hero-card-kicker">Direkter Draht</p>
  <h2>{titel}</h2>
  <a class="hero-tile" href="tel:{TEL_LINK}"><span class="hero-tile-icon">{ico('phone')}</span><span><strong>{TEL}</strong><small>Rufen Sie uns an</small></span></a>
  <a class="hero-tile" href="mailto:{EMAIL}"><span class="hero-tile-icon">{ico('mail')}</span><span><strong>{EMAIL}</strong><small>Eckdaten zum Objekt genügen</small></span></a>
  <a class="btn btn-gold btn-block" href="{link('kontakt/', t)}">{ico('doc')} Angebot anfragen</a>
  <p class="hero-card-note">Besichtigung kostenlos · Festpreis · fester Ansprechpartner</p>
</div>'''


def startseite():
    t = 0
    warum = ''.join(f'<article class="benefit"><span class="benefit-ico">{ico(i)}</span><h3>{h}</h3><p>{E(x)}</p></article>' for i, h, x in WARUM)
    schritte = ''.join(f'<li class="step"><div class="step-top"><span class="step-ico">{ico(i)}</span><span class="step-label">Schritt {n}</span></div><h3>{h}</h3><p>{E(x)}</p></li>'
                       for n, (i, h, x) in enumerate(SCHRITTE, 1))
    ziel_links = [f'branchen/{b["id"]}/' for b in BRANCHEN_SEITEN] + ['leistungen/bauendreinigung/']
    ziel = ''.join(f'<article class="sector"><span class="sector-ico">{ico(i)}</span><h3><a class="sector-link" href="{link(ziel_links[n], t)}">{h}</a></h3><p>{E(x)}</p><span class="sector-more">Mehr erfahren {ico("arrow")}</span></article>' for n, (i, h, x) in enumerate(ZIELGRUPPEN))
    hero_medien = bild('hero', '', t, '100vw', cls='hero-bg', eager=True)
    if HERO_VIDEO:
        hero_rechts = (f'<figure class="hero-video-box">'
                       f'<div class="video-frame"><video class="hero-player" controls playsinline preload="metadata" poster="assets/img/hero.jpg">'
                       f'<source src="assets/video/{HERO_VIDEO_DATEI}" type="video/mp4">Ihr Browser kann dieses Video nicht abspielen.</video>'
                       f'<button class="video-play" type="button" aria-label="Video abspielen" data-video-play>{ico("play")}</button>'
                       + ('<span class="video-label">Platzhalter-Video</span>' if ENTWURF else '') +
                       f'</div><figcaption><strong>Lars Böhme</strong><span>Geschäftsführer der {E(ANZEIGENAME)}</span></figcaption></figure>')
        hero_tel = f'<a class="btn btn-ghost" href="tel:{TEL_LINK}">{ico("phone")} {TEL}</a>'
    else:
        hero_rechts = kontakt_karte(t)
        hero_tel = ''
    inhalt = f'''<section class="hero hero-bild" aria-labelledby="hero-h">
  {hero_medien}
  <div class="wrap hero-in">
    <div>
      <p class="kicker">Facility Management in Duisburg und am Niederrhein</p>
      <h1 id="hero-h">Facility Management für Ihre Gewerbeimmobilie</h1>
      <p class="lead">Reinigung, Haustechnik, Glas, Außenanlagen und Winterdienst aus einer Hand, {GEBIET}. Mit Leistungsverzeichnis, fester Monatspauschale und einem Ansprechpartner, der Ihr Objekt kennt.</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="{link('kontakt/', t)}">{ico('doc')} Kostenlose Besichtigung anfragen</a>
        {hero_tel or f'<a class="btn btn-ghost" href="{link("leistungen/", t)}">Alle Leistungen {ico("arrow")}</a>'}
      </div>
      <p class="hero-note">{ico('check')}<span>Laufende Unterhaltsreinigung für Gewerbe ab {MINDEST} netto im Monat.</span></p>
    </div>
    {hero_rechts}
  </div>
</section>
<div class="facts"><div class="wrap"><ul>
  <li>{ico('search')}Kostenlose Besichtigung</li><li>{ico('doc')}Festpreisangebot</li><li>{ico('user')}Fester Ansprechpartner</li><li>{ico('pin')}{GEBIET_KURZ}</li>
</ul></div></div>

<section class="band" id="leistungen" aria-labelledby="leistungen-h">
  <div class="wrap">
    <div class="head"><p class="kicker">Leistungen</p><h2 id="leistungen-h">Reinigung, Objektbetreuung und Außenanlagen aus einer Hand</h2>
      <p>Einzeln buchbar oder als Paket, immer mit schriftlichem Plan, eingearbeitetem Team und fester Pauschale. Im Mittelpunkt steht die laufende Unterhaltsreinigung.</p></div>
    <div class="services services-even">{karten(t)}</div>
    <div class="services-foot"><a class="btn btn-gold" href="{link('kontakt/', t)}">{ico('doc')} Angebot anfragen</a><a class="btn btn-line" href="{link('leistungen/', t)}">Alle Leistungen im Überblick</a></div>
  </div>
</section>

<section class="band band-alt" id="warum" aria-labelledby="warum-h">
  <div class="wrap">
    <div class="head"><p class="kicker">Warum Apollo</p><h2 id="warum-h">Ein Partner, auf den Sie sich verlassen können</h2></div>
    <div class="benefits benefits-6">{warum}</div>
    <p class="band-foot">Klingt passend? <a href="{link('kontakt/', t)}">Vereinbaren Sie jetzt Ihre kostenlose Besichtigung.</a></p>
  </div>
</section>

<section class="band" id="ablauf" aria-labelledby="ablauf-h">
  <div class="wrap">
    <div class="head"><p class="kicker">So einfach geht es</p><h2 id="ablauf-h">In drei Schritten zur laufenden Reinigung</h2></div>
    <ol class="steps">{schritte}</ol>
    <p class="band-foot">Schritt 1 dauert zwei Minuten: <a href="{link('kontakt/', t)}">Anfrage stellen</a> oder <a href="tel:{TEL_LINK}">{TEL}</a> anrufen.</p>
  </div>
</section>

<section class="band band-navy" id="branchen" aria-labelledby="branchen-h">
  <div class="wrap">
    <div class="head"><p class="kicker">Unsere Schwerpunkte</p><h2 id="branchen-h">Besonders zu Hause in Büros, Gastronomie und Arztpraxen</h2><p>Für diese Objekte haben wir eigene Reinigungspläne und Abläufe entwickelt. Für Verwaltungen und Bauträger übernehmen wir Treppenhaus, Außenanlagen und Bauendreinigung.</p></div>
    <div class="sectors sectors-4">{ziel}</div>
  </div>
</section>

<section class="band" id="standort" aria-labelledby="standort-h">
  <div class="wrap standort">
    <div>
      <p class="kicker">Standort</p><h2 id="standort-h">Gebäudereinigung in Duisburg und am Niederrhein</h2>
      <p class="muted">Unser Standort liegt in Duisburg-Meiderich. Von hier aus betreuen wir Objekte am gesamten Niederrhein, im westlichen Ruhrgebiet und in Düsseldorf, zum Beispiel in:</p>
      <ul class="orte">{''.join(f'<li>{o}</li>' for o in ORTE)}</ul>
      <div class="btn-row"><a class="btn btn-navy" href="{link('standorte/duisburg/', t)}">Standort Duisburg {ico('arrow')}</a><a class="btn btn-line" href="{link('einsatzgebiet/niederrhein/', t)}">Einsatzgebiet Niederrhein {ico('arrow')}</a></div>
    </div>
    <div class="standort-karte">
      <div class="standort-pic">{bild('hero', 'Duisburger Innenhafen', t, '(max-width: 860px) 100vw, 520px')}</div>
      <div class="standort-info"><h3>{MARKE}</h3><address>{STRASSE}<br>{PLZ} {ORT}</address><a href="tel:{TEL_LINK}">{ico('phone')}{TEL}</a><a href="mailto:{EMAIL}">{ico('mail')}{EMAIL}</a></div>
    </div>
  </div>
</section>

<section class="band band-alt" id="faq" aria-labelledby="faq-h">
  <div class="wrap">
    <div class="head"><p class="kicker">FAQ</p><h2 id="faq-h">Häufige Fragen an {MARKE}</h2></div>
    {faq_html(FAQ)}
  </div>
</section>
{cta(t)}'''
    return seite('/', 0, 'Facility Management & Gebäudereinigung Duisburg | Apollo FM',
                 'Facility Management und Gebäudereinigung für Gewerbeimmobilien in Duisburg, am Niederrhein und in Düsseldorf: Reinigung, Haustechnik, Außenanlagen, Winterdienst.',
                 inhalt, aktiv='', ld=True)


def page_head(t, crumbs, h1, lead):
    cr = ''.join(f'<li><a href="{link(h, t)}">{n}</a></li>' for h, n in crumbs[:-1]) + f'<li aria-current="page">{crumbs[-1][1]}</li>'
    return f'''<section class="page-head">{ORBIT}<div class="wrap">
  <nav class="crumbs" aria-label="Brotkrumen"><ol>{cr}</ol></nav>
  <h1>{h1}</h1>
  <p>{lead}</p>
</div></section>'''


def leistungsseite():
    t = 1
    pakete = ''.join(f'<article class="benefit"><h3>{h}</h3><p>{E(x)}</p></article>' for h, x in PAKETE)
    inhalt = page_head(t, [('', 'Startseite'), ('leistungen/', 'Leistungen')], 'Unsere Leistungen im Überblick',
                       'Von der täglichen Unterhaltsreinigung über Glas und Haustechnik bis zur Bauendreinigung vor der Eröffnung. Jede Leistung mit Leistungsverzeichnis und festem Preis.')
    inhalt += f'''<section class="band" aria-labelledby="alle-h"><div class="wrap"><h2 class="sr-only" id="alle-h">Alle Leistungen</h2><div class="services services-even">{karten(t)}</div></div></section>
<section class="band band-alt" aria-labelledby="pakete-h"><div class="wrap">
  <div class="head"><p class="kicker">Kombinieren</p><h2 id="pakete-h">Typische Pakete</h2><p>Mehrere Leistungen lassen sich frei kombinieren. Ein Ansprechpartner, eine Rechnung.</p></div>
  <div class="benefits">{pakete}</div>
</div></section>
{cta(t)}'''
    return seite('/leistungen/', t, f'Leistungen | {MARKE}',
                 'Unterhaltsreinigung, Glasreinigung, Facility Management, Winterdienst und mehr für Gewerbe am Niederrhein, im Ruhrgebiet und in Düsseldorf.',
                 inhalt, aktiv='leistungen/', crumbs=[('', 'Startseite'), ('leistungen/', 'Leistungen')])


SEO_TITEL = {
    'unterhaltsreinigung': 'Unterhaltsreinigung & Büroreinigung Duisburg | Apollo FM',
    'glas-und-fensterreinigung': 'Glas- und Fensterreinigung Duisburg | Apollo FM',
    'facility-management': 'Facility Management & Hausmeisterservice | Apollo FM',
    'treppenhausreinigung': 'Treppenhausreinigung Duisburg & Niederrhein | Apollo FM',
    'bauendreinigung': 'Bauendreinigung Duisburg & Niederrhein | Apollo FM',
    'winterdienst': 'Winterdienst Gewerbe Duisburg & Niederrhein | Apollo FM',
    'entruempelung': 'Entrümpelung Gewerbe Duisburg & Niederrhein | Apollo FM',
    'aussenanlagen': 'Grünpflege & Außenanlagen Duisburg | Apollo FM',
}


def leistung_einzeln(l):
    t = 2
    d = DETAILS[l['id']]
    intro = ''.join(f'<p>{E(x)}</p>' for x in l['text'])
    vort = ''.join(f'<article class="mini"><h3>{h}</h3><p>{E(x)}</p></article>' for h, x in d['vorteile'])
    ablauf = ''.join(f'<li><strong>{h}:</strong> {E(x)}</li>' for h, x in ABLAUF_LEISTUNG)
    verw = [x for x in LEISTUNGEN if x['id'] in d['verwandt']]
    verw_html = ''.join(f'<li><a href="{link("leistungen/" + x["id"] + "/", t)}">{ico(x["icon"])}<span>{x["titel"]}</span></a></li>' for x in verw)
    inhalt = page_head(t, [('', 'Startseite'), ('leistungen/', 'Leistungen'), ('', l['titel'])], d['h1'], E(l['kurz']))
    inhalt += f'''<section class="band"><div class="wrap layout">
  <div class="layout-main">
    <div class="prose-lead">{intro}</div>
    <figure class="detail-pic">{bild(l['bild'], l['alt'], t, '(max-width: 900px) 100vw, 760px')}</figure>
    <h2>{l['titel']}: Leistungen im Überblick</h2>
    {checks(d['umfang'])}
    <p><a class="btn btn-gold" href="#anfrage">{ico('doc')} {l['titel']} anfragen</a></p>
    <h2>Für wen diese Leistung gedacht ist</h2>
    <ul class="dots">{''.join(f'<li>{E(x)}</li>' for x in d['fuer'])}</ul>
    <h2>Ihre Vorteile</h2>
    <div class="minis">{vort}</div>
    <h2>Ablauf</h2>
    <ol class="ablauf">{ablauf}</ol>
    <div class="card" id="anfrage">
      <h2>Angebot für Ihre {l['titel']}</h2>
      <p class="muted">Ein paar Angaben genügen. Danach schlagen wir Ihnen einen Termin für die Besichtigung vor.</p>
      {formular('f', t, vorwahl=l['titel'])}
    </div>
  </div>
  <aside class="sidebar" aria-label="Kontakt und weitere Leistungen">
    <div class="aside-card"><h2>{l['titel']} anfragen</h2><p>Kostenlose Besichtigung, Festpreisangebot, fester Ansprechpartner.</p>
      <ul class="c-list"><li><a href="tel:{TEL_LINK}">{ico('phone')}<span>{TEL}</span></a></li><li><a href="mailto:{EMAIL}">{ico('mail')}<span>{EMAIL}</span></a></li></ul></div>
    <div class="aside-box"><h2>Verwandte Leistungen</h2><ul class="side-links">{verw_html}</ul></div>
    <div class="aside-box"><h2>Einsatzgebiet</h2><ul class="side-links"><li><a href="{link('standorte/duisburg/', t)}">{ico('pin')}<span>{l['titel']} in Duisburg</span></a></li><li><a href="{link('einsatzgebiet/niederrhein/', t)}">{ico('map')}<span>{l['titel']} am Niederrhein</span></a></li></ul></div>
    <div class="aside-box"><h2>Branchen</h2><ul class="side-links">{''.join(f'<li><a href="{link("branchen/" + b["id"] + "/", t)}">{ico(b["icon"])}<span>{b["kurztitel"]}</span></a></li>' for b in BRANCHEN_SEITEN)}</ul></div>
  </aside>
</div></section>
<section class="band band-alt" aria-labelledby="faq-h"><div class="wrap">
  <div class="head"><p class="kicker">FAQ</p><h2 id="faq-h">Häufige Fragen zur {l['titel']}</h2></div>
  {faq_html(d['faq'])}
</div></section>
{cta(t)}'''
    titel = SEO_TITEL[l['id']]
    besch = f'{l["titel"]} in Duisburg, am Niederrhein und in Düsseldorf: {l["kurz"][0].lower() + l["kurz"][1:]}'
    if len(besch) > 160:
        besch = f'{l["titel"]} in Duisburg und am Niederrhein. {l["kurz"]}'
    if len(besch) > 160:
        besch = besch[:157].rsplit(' ', 1)[0] + ' …'
    pfad = f'/leistungen/{l["id"]}/'
    return seite(pfad, t, titel, besch, inhalt, aktiv='leistungen/', og=l['bild'],
                 crumbs=[('', 'Startseite'), ('leistungen/', 'Leistungen'), (pfad[1:], l['titel'])],
                 ld_extra=[ld_service(l['titel'], l['kurz'], pfad), ld_faq(d['faq'])])


def ueber_uns():
    t = 1
    u = UEBER_UNS
    werte = ''.join(f'<article class="mini"><h3>{h}</h3><p>{E(x)}</p></article>' for h, x in u['werte'])
    leist = ''.join(f'<li><a href="{link("leistungen/" + x["id"] + "/", t)}">{ico(x["icon"])}<span>{x["titel"]}</span></a></li>' for x in LEISTUNGEN)
    inhalt = page_head(t, [('', 'Startseite'), ('ueber-uns/', 'Über uns')], f'Über {MARKE}', E(u['lead']))
    inhalt += f'''<section class="band"><div class="wrap layout">
  <div class="layout-main">
    <h2>Wer wir sind</h2>{''.join(f'<p>{E(x)}</p>' for x in u['wer'])}
    <h2>Wofür wir stehen</h2><div class="minis">{werte}</div>
    <h2>Wie wir arbeiten</h2>{''.join(f'<p>{E(x)}</p>' for x in u['arbeit'])}
    <h2>Unsere Region</h2><p>{E(u['region'])}</p>
    <ul class="orte">{''.join(f'<li>{o}</li>' for o in ORTE)}</ul>
  </div>
  <aside class="sidebar" aria-label="Kontakt und Leistungen">
    <div class="aside-card"><h2>Lernen Sie uns kennen</h2><p>Kostenlose Besichtigung, Festpreisangebot, fester Ansprechpartner.</p>
      <ul class="c-list"><li><a href="tel:{TEL_LINK}">{ico('phone')}<span>{TEL}</span></a></li><li><a href="mailto:{EMAIL}">{ico('mail')}<span>{EMAIL}</span></a></li></ul></div>
    <div class="aside-box"><h2>Unsere Leistungen</h2><ul class="side-links">{leist}</ul></div>
  </aside>
</div></section>
{cta(t)}'''
    return seite('/ueber-uns/', t, f'Über uns | {MARKE}',
                 f'{MARKE} aus Duisburg: Gebäudereinigung und Objektbetreuung für Büro, Gastronomie und Arztpraxen mit festen Teams und Kontrolle vor Ort.',
                 inhalt, aktiv='ueber-uns/', crumbs=[('', 'Startseite'), ('ueber-uns/', 'Über uns')])


def standort_duisburg():
    t = 2
    d = DUISBURG
    leist = ''.join(f'<li><a href="{link("leistungen/" + x["id"] + "/", t)}">{x["titel"]} Duisburg</a></li>' for x in LEISTUNGEN)
    inhalt = page_head(t, [('', 'Startseite'), ('standorte/duisburg/', 'Standort Duisburg')], 'Gebäudereinigung und Objektbetreuung in Duisburg', E(d['lead']))
    inhalt += f'''<section class="band"><div class="wrap layout">
  <div class="layout-main">
    <div class="prose-lead">{''.join(f'<p>{E(x)}</p>' for x in d['text'])}</div>
    <figure class="detail-pic">{bild('hero', 'Bürogebäude am Duisburger Innenhafen', t, '(max-width: 900px) 100vw, 760px')}</figure>
    <h2>Unsere Leistungen in Duisburg</h2>
    <p>In Duisburg bieten wir das komplette Leistungsspektrum an, als Einzelleistung oder im Paket:</p>
    <ul class="dots dots-2">{leist}</ul>
    <h2>Einsatzgebiet in Duisburg</h2>
    <p>Wir sind in allen sieben Duisburger Stadtbezirken und ihren Stadtteilen im Einsatz:</p>
    <div class="minis minis-3">{''.join(f'<div class="mini"><h3>{E(k)}</h3><ul class="orte orte-tight">{"".join(f"<li>{E(o)}</li>" for o in teile)}</ul></div>' for k, teile in d['bezirke'])}</div>
    <h2>Über Duisburg hinaus</h2>
    <p>Über die Stadtgrenze hinaus betreuen wir Objekte im westlichen Ruhrgebiet, in Düsseldorf und am gesamten Niederrhein:</p>
    <div class="minis minis-3">{''.join(f'<div class="mini"><h3>{E(k)}</h3><ul class="orte orte-tight">{"".join(f"<li>{E(o)}</li>" for o in orte)}</ul></div>' for k, orte in d['umland'])}</div>
    <p><a class="link-arrow" href="{link('einsatzgebiet/niederrhein/', t)}">Gebäudereinigung am Niederrhein {ico('arrow')}</a></p>
    <h2>Warum {MARKE} in Duisburg</h2>
    {checks(d['warum'])}
  </div>
  <aside class="sidebar" aria-label="Kontakt">
    <div class="aside-card"><h2>Anfrage für Duisburg</h2><p>Kostenlose Besichtigung, Festpreisangebot, fester Ansprechpartner.</p>
      <ul class="c-list"><li><a href="tel:{TEL_LINK}">{ico('phone')}<span>{TEL}</span></a></li><li><a href="mailto:{EMAIL}">{ico('mail')}<span>{EMAIL}</span></a></li></ul>
      <a class="btn btn-gold btn-block" href="{link('kontakt/', t)}">Angebot anfragen</a></div>
    <div class="aside-box"><h2>Standort Duisburg</h2><address>{E(ANZEIGENAME)}<br>{STRASSE}<br>{PLZ} {ORT}</address>
      <a class="link-arrow" href="https://www.google.com/maps/search/?api=1&amp;query=Auf+dem+Damm+112%2C+47137+Duisburg" rel="noopener" target="_blank">Route planen {ico('arrow')}</a></div>
  </aside>
</div></section>
<section class="band band-alt" aria-labelledby="faq-h"><div class="wrap">
  <div class="head"><p class="kicker">FAQ</p><h2 id="faq-h">Häufige Fragen zum Standort Duisburg</h2></div>
  {faq_html(d['faq'])}
</div></section>
{cta(t)}'''
    return seite('/standorte/duisburg/', t, 'Gebäudereinigung Duisburg | Apollo FM',
                 f'Gebäudereinigung und Facility Management in Duisburg: Standort Auf dem Damm 112, im Einsatz in allen Stadtbezirken und der Region. Telefon {TEL}.',
                 inhalt, aktiv='standorte/duisburg/', crumbs=[('', 'Startseite'), ('standorte/duisburg/', 'Standort Duisburg')],
                 ld_extra=[ld_faq(d['faq'])])


def branchen_index():
    t = 1
    eintraege = [('sparkles', 'Unterhaltsreinigung', 'leistungen/unterhaltsreinigung/', 'Laufende Reinigung für alle Gewerbeobjekte nach festem Plan, außerhalb Ihrer Öffnungszeiten, mit fester Monatspauschale.')] + \
                [(b['icon'], b['kurztitel'], 'branchen/' + b['id'] + '/', b['lead']) for b in BRANCHEN_SEITEN]
    karten_b = ''.join(f'''<article class="benefit benefit-link"><span class="benefit-ico">{ico(i)}</span>
  <h2 class="h3"><a href="{link(z, t)}">{h}</a></h2><p>{E(x)}</p><span class="svc-more">Mehr erfahren {ico('arrow')}</span></article>''' for i, h, z, x in eintraege)
    inhalt = page_head(t, [('', 'Startseite'), ('branchen/', 'Branchen')], 'Gebäudereinigung nach Branche',
                       'Büros, Arztpraxen und Gastronomie haben unterschiedliche Zeiten, Flächen und Anforderungen. Darauf richten wir Plan, Team und Material aus.')
    inhalt += f'''<section class="band"><div class="wrap"><div class="benefits">{karten_b}</div>
<p class="band-foot">Ihr Objekt passt in keine dieser Kategorien, etwa Handel, Kanzlei oder Gewerbehalle? <a href="{link('kontakt/', t)}">Fragen Sie trotzdem an.</a></p></div></section>
{cta(t)}'''
    return seite('/branchen/', t, 'Unterhalts-, Büro-, Praxis- & Gastroreinigung | Apollo FM',
                 'Unterhaltsreinigung, Büroreinigung, Praxisreinigung und Gastronomiereinigung in Duisburg und am Niederrhein, mit Plan passend zu Ihrer Branche.',
                 inhalt, aktiv='branchen/', crumbs=[('', 'Startseite'), ('branchen/', 'Branchen')])


def branche(b):
    t = 2
    pfad = f'/branchen/{b["id"]}/'
    mini = ''.join(f'<article class="mini"><h3>{h}</h3><p>{E(x)}</p></article>' for h, x in b['besonders'])
    ablauf = ''.join(f'<li><strong>{h}:</strong> {E(x)}</li>' for h, x in ABLAUF_LEISTUNG)
    verw = [x for x in LEISTUNGEN if x['id'] in b['leistungen']]
    verw_html = ''.join(f'<li><a href="{link("leistungen/" + x["id"] + "/", t)}">{ico(x["icon"])}<span>{x["titel"]}</span></a></li>' for x in verw)
    andere = f'<li><a href="{link("leistungen/unterhaltsreinigung/", t)}">{ico("sparkles")}<span>Unterhaltsreinigung</span></a></li>' + \
             ''.join(f'<li><a href="{link("branchen/" + x["id"] + "/", t)}">{ico(x["icon"])}<span>{x["kurztitel"]}</span></a></li>' for x in BRANCHEN_SEITEN if x['id'] != b['id'])
    pic = f'<figure class="detail-pic">{bild(b["bild"], b["alt"], t, "(max-width: 900px) 100vw, 760px")}</figure>' if b['bild'] else ''
    inhalt = page_head(t, [('', 'Startseite'), ('branchen/', 'Branchen'), ('', b['kurztitel'])], b['h1'], E(b['lead']))
    inhalt += f'''<section class="band"><div class="wrap layout">
  <div class="layout-main">
    <div class="prose-lead">{''.join(f'<p>{E(x)}</p>' for x in b['text'])}</div>
    {pic}
    <h2>Das gehört zur {b['kurztitel']}</h2>
    {checks(b['punkte'])}
    <p><a class="btn btn-gold" href="#anfrage">{ico('doc')} {b['kurztitel']} anfragen</a></p>
    <h2>Worauf wir achten</h2>
    <div class="minis">{mini}</div>
    <h2>Einsatzgebiet</h2>
    <p>{b['kurztitel']} bieten wir in Duisburg, am gesamten Niederrhein, im westlichen Ruhrgebiet und in Düsseldorf an, zum Beispiel in:</p>
    <ul class="orte">{''.join(f'<li>{o}</li>' for o in ORTE)}</ul>
    <h2>Ablauf</h2>
    <ol class="ablauf">{ablauf}</ol>
    <div class="card" id="anfrage">
      <h2>Angebot für Ihre {b['kurztitel']}</h2>
      <p class="muted">Ein paar Angaben genügen. Danach schlagen wir Ihnen einen Termin für die Besichtigung vor.</p>
      {formular('f', t, vorwahl='Unterhaltsreinigung')}
    </div>
  </div>
  <aside class="sidebar" aria-label="Kontakt und weitere Seiten">
    <div class="aside-card"><h2>{b['kurztitel']} anfragen</h2><p>Kostenlose Besichtigung, Festpreisangebot, fester Ansprechpartner.</p>
      <ul class="c-list"><li><a href="tel:{TEL_LINK}">{ico('phone')}<span>{TEL}</span></a></li><li><a href="mailto:{EMAIL}">{ico('mail')}<span>{EMAIL}</span></a></li></ul></div>
    <div class="aside-box"><h2>Passende Leistungen</h2><ul class="side-links">{verw_html}</ul></div>
    <div class="aside-box"><h2>Weitere Branchen</h2><ul class="side-links">{andere}</ul></div>
  </aside>
</div></section>
<section class="band band-alt" aria-labelledby="faq-h"><div class="wrap">
  <div class="head"><p class="kicker">FAQ</p><h2 id="faq-h">Häufige Fragen zur {b['kurztitel']}</h2></div>
  {faq_html(b['faq'])}
</div></section>
{cta(t)}'''
    return seite(pfad, t, b['seo_titel'], b['beschreibung'], inhalt, aktiv='branchen/', og=b['bild'] or 'hero',
                 crumbs=[('', 'Startseite'), ('branchen/', 'Branchen'), (pfad[1:], b['kurztitel'])],
                 ld_extra=[ld_service(b['kurztitel'], b['lead'], pfad), ld_faq(b['faq'])])


def niederrhein():
    t = 2
    n = NIEDERRHEIN
    pfad = '/einsatzgebiet/niederrhein/'
    kreise = ''.join(f'<div class="mini"><h3>{k}</h3><ul class="orte orte-tight">{"".join(f"<li>{o}</li>" for o in orte)}</ul></div>' for k, orte in n['kreise'])
    leist = ''.join(f'<li><a href="{link("leistungen/" + x["id"] + "/", t)}">{x["titel"]} am Niederrhein</a></li>' for x in LEISTUNGEN)
    br = ''.join(f'<li><a href="{link("branchen/" + b["id"] + "/", t)}">{b["kurztitel"]} am Niederrhein</a></li>' for b in BRANCHEN_SEITEN)
    inhalt = page_head(t, [('', 'Startseite'), ('', 'Einsatzgebiet Niederrhein')], n['h1'], E(n['lead']))
    inhalt += f'''<section class="band"><div class="wrap layout">
  <div class="layout-main">
    <div class="prose-lead">{''.join(f'<p>{E(x)}</p>' for x in n['text'])}</div>
    <h2>Städte und Gemeinden am Niederrhein</h2>
    <p>Wir betreuen Gewerbeobjekte unter anderem in diesen Orten:</p>
    <div class="minis minis-3">{kreise}</div>
    <h2>Branchen am Niederrhein</h2>
    <ul class="dots">{br}</ul>
    <h2>Unsere Leistungen am Niederrhein</h2>
    <ul class="dots dots-2">{leist}</ul>
    <h2>Warum {MARKE}</h2>
    {checks(['Kostenlose Besichtigung vor Ort, auch am Niederrhein', 'Leistungsverzeichnis und feste Monatspauschale, Anfahrt inklusive', 'Fester Ansprechpartner und festes Team', 'Regelmäßige Kontrolle vor Ort'])}
  </div>
  <aside class="sidebar" aria-label="Kontakt">
    <div class="aside-card"><h2>Anfrage vom Niederrhein</h2><p>Kostenlose Besichtigung, Festpreisangebot, fester Ansprechpartner.</p>
      <ul class="c-list"><li><a href="tel:{TEL_LINK}">{ico('phone')}<span>{TEL}</span></a></li><li><a href="mailto:{EMAIL}">{ico('mail')}<span>{EMAIL}</span></a></li></ul>
      <a class="btn btn-gold btn-block" href="{link('kontakt/', t)}">Angebot anfragen</a></div>
    <div class="aside-box"><h2>Unser Standort</h2><address>{E(ANZEIGENAME)}<br>{STRASSE}<br>{PLZ} {ORT}</address>
      <a class="link-arrow" href="{link('standorte/duisburg/', t)}">Standort Duisburg {ico('arrow')}</a></div>
  </aside>
</div></section>
<section class="band band-alt" aria-labelledby="faq-h"><div class="wrap">
  <div class="head"><p class="kicker">FAQ</p><h2 id="faq-h">Häufige Fragen zum Einsatzgebiet Niederrhein</h2></div>
  {faq_html(n['faq'])}
</div></section>
{cta(t)}'''
    return seite(pfad, t, n['seo_titel'], n['beschreibung'], inhalt, aktiv='einsatzgebiet/niederrhein/',
                 crumbs=[('', 'Startseite'), (pfad[1:], 'Einsatzgebiet Niederrhein')], ld_extra=[ld_faq(n['faq'])])


def kontaktseite():
    t = 1
    inhalt = f'''<section class="page-head">{ORBIT}<div class="wrap">
  <nav class="crumbs" aria-label="Brotkrumen"><ol><li><a href="{link('', t)}">Startseite</a></li><li aria-current="page">Kontakt</li></ol></nav>
  <h1>Besichtigung und Angebot anfragen</h1>
  <p>Ein paar Eckdaten genügen. Wir melden uns, sehen uns Ihr Objekt kostenlos an und schicken Ihnen ein Leistungsverzeichnis mit festem Monatspreis.</p>
</div></section>
<section class="band band-alt"><div class="wrap contact"><div class="card"><h2 class="sr-only">Anfrageformular</h2>{formular('k', t)}</div>{kontakt_aside(t)}</div></section>'''
    return seite('/kontakt/', t, f'Kontakt und Anfrage | {MARKE}',
                 f'Kostenlose Besichtigung und Festpreisangebot für die Gebäudereinigung {GEBIET}. Telefon {TEL}, E-Mail {EMAIL}.',
                 inhalt, aktiv='kontakt/', crumbs=[('', 'Startseite'), ('kontakt/', 'Kontakt')])


def gebietskarte():
    """Eigene SVG-Karte des Einsatzgebiets (kein Kartendienst, keine Objekte). Klick auf Region oder Ort: landing.js."""
    xy = lambda la, lo: (round((lo - 6.0) * 0.623 * 850 + 10), round((51.90 - la) * 850))
    pfad = lambda ps: ' '.join(f'{x},{y}' for x, y in (xy(*p) for p in ps))
    rhein = [(51.845, 6.16), (51.825, 6.26), (51.76, 6.38), (51.70, 6.45), (51.665, 6.52), (51.64, 6.60), (51.59, 6.66), (51.55, 6.68), (51.50, 6.69),
             (51.44, 6.70), (51.39, 6.70), (51.35, 6.67), (51.30, 6.73), (51.25, 6.725), (51.215, 6.745), (51.20, 6.74), (51.175, 6.80)]
    flaechen = ''.join(f'<polygon class="lp-flaeche" data-region="{r["id"]}" points="{pfad(r["flaeche"])}"/>' for r in LANDING_REGIONEN)
    namen = ''.join(f'<text class="{c}" data-region="{r["id"]}" data-ort="{n}" x="{xy(la, lo)[0]}" y="{xy(la, lo)[1]}">{n.replace(" an der Ruhr", "").replace(" am Rhein", "")}</text>'
                    for r in LANDING_REGIONEN for n, la, lo, c in r['orte'])
    # Für Screenreader und Tastatur gibt es dieselbe Auswahl als Schaltflächen neben der Karte
    return f'<svg class="lp-karte" viewBox="30 10 620 640" aria-hidden="true" focusable="false">{flaechen}<polyline class="lp-rhein" points="{pfad(rhein)}"/>{namen}</svg>'


def landingseite():
    t = 1
    v = f'../assets/video/{LANDING_VIDEO}'
    knopf = f'<a class="btn btn-gold" href="#anfrage">{ico("doc")} Angebot anfragen</a>'
    vorteile = ''.join(f'<article><h3>{h}</h3><p>{E(x)}</p></article>' for h, x in LANDING_VORTEILE)
    vergleich = ''.join(f'<tr><td>{E(a)}</td><td>{ico("check")}{E(b)}</td></tr>' for a, b in LANDING_VERGLEICH)
    wahl = ''.join(f'<button type="button" data-region="{r["id"]}" aria-pressed="false">{r["name"]}</button>' for r in LANDING_REGIONEN)
    regionen = ''.join(f'''<div class="lp-region" data-region="{r['id']}"><h3>{r['name']}</h3><p>{E(r['text'])}</p>
    <ul>{''.join(f'<li><button type="button" data-region="{r["id"]}" data-ort="{o[0]}" aria-pressed="false">{o[0]}</button></li>' for o in r['orte'])}</ul></div>''' for r in LANDING_REGIONEN)
    schritte = ''.join(f'<li class="step"><div class="step-top"><span class="step-ico">{ico(i)}</span><span class="step-label">Schritt {n}</span></div><h3>{h}</h3><p>{E(x)}</p></li>'
                       for n, (i, h, x) in enumerate(SCHRITTE, 1))
    form = formular('k', t).replace('name="_seite" value="website"', 'name="_seite" value="kennenlernen"')
    inhalt = f'''<section class="lp-hero" aria-labelledby="lp-h"><div class="lp-hero-in">
  <div class="lp-hero-text">
    <p class="kicker">Eine Minute mit Lars Böhme</p>
    <h1 id="lp-h">Gebäude&shy;reinigung, auf die Sie sich verlassen können</h1>
    <p class="lead">Für Gastronomie, Büros, Arztpraxen und Industrie. Im Video erfahren Sie, wie wir arbeiten und ab wann wir der richtige Partner sind.</p>
    {knopf}
    <p class="lp-ab">Laufende Reinigung ab {MINDEST} netto im Monat</p>
  </div>
  <figure class="lp-video"><div class="video-frame"><video class="hero-player" controls playsinline preload="metadata" poster="{v}.jpg">
    <source src="{v}.mp4" type="video/mp4"><track kind="captions" src="{v}.vtt" srclang="de" label="Deutsch" default>Ihr Browser kann dieses Video nicht abspielen.</video>
    <button class="video-play" type="button" aria-label="Video abspielen" data-video-play>{ico('play')}</button></div>
    <figcaption><strong>Lars Böhme</strong>, Geschäftsführer der {E(ANZEIGENAME)}</figcaption></figure>
</div></section>

<section class="band" aria-labelledby="vorteile-h"><div class="wrap">
  <div class="head"><h2 id="vorteile-h">Drei Vorteile, wenn Sie mit uns arbeiten</h2></div>
  <div class="lp-vorteile">{vorteile}</div>
  <table class="lp-vergleich"><thead><tr><th scope="col">Was wir aus der Praxis kennen</th><th scope="col">So machen wir es</th></tr></thead><tbody>{vergleich}</tbody></table>
  <p class="lp-knopf">{knopf}</p>
</div></section>

<section class="band band-navy" aria-labelledby="gebiet-h"><div class="wrap lp-gebiet" data-karte>
  <div><h2 id="gebiet-h">Hier sind wir für Sie tätig</h2>
    <p>Von Kleve bis Düsseldorf, mit Schwerpunkt Duisburg. Wählen Sie Ihre Region oder Ihren Ort.</p>
    <div class="lp-wahl" role="group" aria-label="Region wählen">{wahl}</div>
    <div aria-live="polite">{regionen}</div>
    <p class="lp-knopf"><a class="btn btn-gold" href="#anfrage" data-karte-anfrage>{ico('doc')} <span>Angebot anfragen</span></a></p></div>
  {gebietskarte()}
</div></section>

<section class="band" aria-labelledby="ablauf-h"><div class="wrap">
  <div class="head"><h2 id="ablauf-h">So kommen wir zusammen</h2></div>
  <ol class="steps">{schritte}</ol>
  <p class="lp-knopf">{knopf}</p>
</div></section>

<section class="band band-alt" id="anfrage" aria-labelledby="anfrage-h"><div class="wrap contact">
  <div class="card"><h2 id="anfrage-h">Angebot anfragen</h2>{form}</div>{kontakt_aside(t)}
</div></section>'''
    return seite(f'/{LANDING_PFAD}', t, f'Lernen Sie uns kennen | {MARKE}',
                 'Lars Böhme stellt Apollo Facility Management in einer Minute vor. Danach können Sie direkt ein Angebot anfragen.',
                 inhalt, index=False, schlank=True).replace('</body>', f'<script src="../assets/landing.js?v={VERSION}" defer></script>\n</body>')


def ph(key, label):
    v = RECHTLICHES[key]
    return E(v) if v else f'<span class="ph">{label} – bitte aus dem Handelsregisterauszug ergänzen</span>'


def impressum():
    t = 1
    hinweis = ('<p class="notice notice-info">Entwurf: Die markierten Registerangaben werden aus dem Handelsregisterauszug übernommen und vor dem Livegang geprüft.</p>'
               if ENTWURF else '')
    register = ust = ''
    if ENTWURF or RECHTLICHES['registernummer']:
        register = f"""  <h2>Registereintrag</h2>
  <p>Registergericht: {ph('registergericht', 'Registergericht')}<br>Registernummer: {ph('registernummer', 'HRB-Nummer')}</p>
"""
    if ENTWURF or RECHTLICHES['ust_id']:
        ust = f"""  <h2>Umsatzsteuer-Identifikationsnummer</h2>
  <p>gemäß § 27a UStG: {ph('ust_id', 'USt-IdNr.')}</p>
"""
    inhalt = f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs" aria-label="Brotkrumen"><ol><li><a href="{link('', t)}">Startseite</a></li><li aria-current="page">Impressum</li></ol></nav>
  <h1>Impressum</h1></div></section>
<section class="band"><div class="wrap prose">{hinweis}
  <h2>Angaben gemäß § 5 DDG</h2>
  <p>{ph('firma', 'Firma mit Rechtsform')}<br>{STRASSE}<br>{PLZ} {ORT}<br>Deutschland</p>
  <p>Vertreten durch: {ph('vertreten_durch', 'Geschäftsführung')}</p>
  <h2>Kontakt</h2>
  <p>Telefon: <a href="tel:{TEL_LINK}">{TEL}</a><br>E-Mail: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
{register}{ust}  <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
  <p>{ph('verantwortlich', 'Name')}, Anschrift wie oben</p>
  <h2>Verbraucherstreitbeilegung</h2>
  <p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
  <h2>Haftung für Inhalte und Links</h2>
  <p>Wir erstellen die Inhalte dieser Website mit Sorgfalt, übernehmen aber keine Gewähr für Vollständigkeit und Aktualität. Für Inhalte verlinkter externer Seiten sind ausschließlich deren Betreiber verantwortlich.</p>
</div></section>'''
    return seite('/impressum/', t, f'Impressum | {MARKE}', f'Impressum von {MARKE}, {ORT}.', inhalt, index=False)


def datenschutz():
    t = 1
    hinweis = ('<p class="notice notice-info">Entwurf: Vor der Veröffentlichung von einer fachkundigen Stelle prüfen lassen und die markierten Angaben ergänzen.</p>'
               if ENTWURF else '')
    inhalt = f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs" aria-label="Brotkrumen"><ol><li><a href="{link('', t)}">Startseite</a></li><li aria-current="page">Datenschutz</li></ol></nav>
  <h1>Datenschutzerklärung</h1></div></section>
<section class="band"><div class="wrap prose">{hinweis}
  <h2>1. Verantwortlicher</h2>
  <p>{ph('firma', 'Firma mit Rechtsform')}<br>{STRASSE}, {PLZ} {ORT}<br>Telefon: {TEL}<br>E-Mail: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <h2>2. Überblick</h2>
  <p>Diese Website setzt keine Cookies, verwendet keine Analyse- oder Werbedienste und lädt keine Inhalte von fremden Servern. Schriften und Bilder werden von unserem eigenen Webspace ausgeliefert.</p>
  <h2>3. Hosting und Server-Logfiles</h2>
  <p>Die Website wird über GitHub Pages bereitgestellt, einen Dienst der GitHub, Inc., USA. Beim Aufruf verarbeitet der Hoster technisch notwendige Daten, insbesondere IP-Adresse, Datum und Uhrzeit, aufgerufene Seite und Browserinformationen, um die Seite auszuliefern und die Sicherheit des Dienstes zu gewährleisten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Dabei kann eine Übermittlung in die USA stattfinden. GitHub ist nach eigenen Angaben unter dem EU-US Data Privacy Framework zertifiziert.</p>
  <h2>4. Kontaktformular</h2>
  <p>Wenn Sie das Formular nutzen, verarbeiten wir Ihre Angaben (Name, Unternehmen, E-Mail, optional Telefon, Angaben zum Objekt und Ihre Nachricht), um Ihre Anfrage zu bearbeiten und ein Angebot zu erstellen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (vorvertragliche Maßnahmen).</p>
  <p>Für den Versand nutzen wir Google Workspace (Google Cloud EMEA Limited, Dublin, Irland) als Auftragsverarbeiter. Beim Absenden überträgt Ihr Browser Ihre Eingaben und technisch bedingt Ihre IP-Adresse an Server von Google. Ein von uns eingerichtetes Programm (Google Apps Script) schickt die Anfrage per E-Mail an {EMAIL} und trägt sie in eine Tabelle in unserem Google-Konto ein. Erst beim Absenden wird eine Verbindung zu Google aufgebaut, nicht schon beim Aufruf der Seite.</p>
  <p>Dabei können Daten auch in den USA verarbeitet werden. Die Google LLC ist nach eigenen Angaben unter dem EU-US Data Privacy Framework zertifiziert. Alternativ erreichen Sie uns ohne Formular per E-Mail oder Telefon.</p>
  <h2>5. Kontakt per E-Mail oder Telefon</h2>
  <p>Wenn Sie uns per E-Mail oder Telefon kontaktieren, verarbeiten wir Ihre Angaben zur Bearbeitung Ihres Anliegens (Art. 6 Abs. 1 lit. b bzw. f DSGVO). Unser E-Mail-Postfach wird betrieben von: {ph('mail_anbieter', 'E-Mail-Anbieter')}.</p>
  <h2>6. Speicherdauer</h2>
  <p>Anfragen löschen wir, sobald sie erledigt sind und keine gesetzlichen Aufbewahrungspflichten entgegenstehen. Kommt ein Vertrag zustande, gelten die handels- und steuerrechtlichen Aufbewahrungsfristen.</p>
  <h2>7. Ihre Rechte</h2>
  <p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit sowie Widerspruch gegen Verarbeitungen auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO. Eine Einwilligung können Sie jederzeit für die Zukunft widerrufen. Wenden Sie sich dazu an {EMAIL}.</p>
  <p>Sie können sich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel bei der Landesbeauftragten für Datenschutz und Informationsfreiheit Nordrhein-Westfalen.</p>
  <p>Stand: {STAND}</p>
</div></section>'''
    return seite('/datenschutz/', t, f'Datenschutz | {MARKE}', f'Datenschutzerklärung von {MARKE}.', inhalt, index=False)


def seite_404():
    # GitHub Pages liefert 404.html für jede Tiefe aus: daher absolute Pfade
    global VORSCHAU
    s = seite('/404.html', 0, f'Seite nicht gefunden | {MARKE}', 'Seite nicht gefunden.',
              f'''<section class="page-head"><div class="wrap"><h1>Diese Seite gibt es nicht</h1>
<p>Vielleicht hilft einer dieser Links weiter.</p>
<p class="actions-404"><a class="btn btn-gold" href="/">Zur Startseite</a><a class="btn btn-ghost" href="/leistungen/">Leistungen</a><a class="btn btn-ghost" href="/kontakt/">Kontakt</a></p></div></section>''',
              index=False)
    if not VORSCHAU:
        s = s.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/') \
             .replace('href="site.webmanifest"', 'href="/site.webmanifest"').replace('href="./"', 'href="/"') \
             .replace('href="kontakt/', 'href="/kontakt/').replace('href="leistungen/', 'href="/leistungen/') \
             .replace('href="impressum/', 'href="/impressum/').replace('href="ueber-uns/', 'href="/ueber-uns/').replace('href="standorte/', 'href="/standorte/').replace('href="branchen/', 'href="/branchen/').replace('href="einsatzgebiet/', 'href="/einsatzgebiet/').replace('href="datenschutz/', 'href="/datenschutz/') \
             .replace('href="./#', 'href="/#')
    return s


def og_bild():
    im = Image.open(os.path.join(HIER, 'assets', 'img', 'hero.jpg')).convert('RGB')
    w, h = im.size
    th = round(w * 630 / 1200)
    im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th)).resize((1200, 630), Image.LANCZOS)
    im.save(os.path.join(OUT, 'assets', 'og-image.jpg'), quality=82, optimize=True)


def schreibe(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write(text)


if __name__ == '__main__':
    import hashlib
    css = open(os.path.join(HIER, 'assets', 'style.css'), encoding='utf-8').read()
    js = open(os.path.join(HIER, 'assets', 'site.js'), encoding='utf-8').read()
    VERSION = hashlib.sha1((css + js).encode()).hexdigest()[:8]
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, 'assets', 'fonts'))
    bilder_vorbereiten()
    for f in ['favicon-32.png', 'apple-touch-icon.png', 'logo-192.png', 'logo-512.png']:
        shutil.copy(os.path.join(HIER, 'assets', f), os.path.join(OUT, 'assets', f))
    shutil.copy(os.path.join(HIER, 'assets', 'fonts', 'dmsans-var.woff2'), os.path.join(OUT, 'assets', 'fonts'))
    if HERO_VIDEO:
        os.makedirs(os.path.join(OUT, 'assets', 'video'), exist_ok=True)
        shutil.copy(os.path.join(HIER, 'assets', 'video', HERO_VIDEO_DATEI), os.path.join(OUT, 'assets', 'video'))
    schreibe('assets/style.css', css)
    schreibe('assets/site.js', js)
    og_bild()
    schreibe('index.html', startseite())
    schreibe('leistungen/index.html', leistungsseite())
    for l in LEISTUNGEN:
        schreibe(f'leistungen/{l["id"]}/index.html', leistung_einzeln(l))
    schreibe('ueber-uns/index.html', ueber_uns())
    schreibe('standorte/duisburg/index.html', standort_duisburg())
    schreibe('branchen/index.html', branchen_index())
    for b in BRANCHEN_SEITEN:
        schreibe(f'branchen/{b["id"]}/index.html', branche(b))
    schreibe('einsatzgebiet/niederrhein/index.html', niederrhein())
    schreibe('kontakt/index.html', kontaktseite())
    schreibe('impressum/index.html', impressum())
    schreibe('datenschutz/index.html', datenschutz())
    if LANDINGPAGE or VORSCHAU:
        os.makedirs(os.path.join(OUT, 'assets', 'video'), exist_ok=True)
        for endung in ('mp4', 'jpg', 'vtt'):
            shutil.copy(os.path.join(HIER, 'assets', 'video', f'{LANDING_VIDEO}.{endung}'), os.path.join(OUT, 'assets', 'video'))
        for f in ('landing.css', 'landing.js'):
            shutil.copy(os.path.join(HIER, 'assets', f), os.path.join(OUT, 'assets'))
        schreibe(LANDING_PFAD + 'index.html', landingseite())
    schreibe('404.html', seite_404())
    schreibe('site.webmanifest', json.dumps({'name': MARKE, 'short_name': 'Apollo FM', 'lang': 'de', 'start_url': '/', 'display': 'standalone',
                                             'background_color': '#FFFFFF', 'theme_color': '#0E1B33',
                                             'icons': [{'src': '/assets/logo-192.png', 'sizes': '192x192', 'type': 'image/png'},
                                                       {'src': '/assets/logo-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, ensure_ascii=False, indent=2))
    if ENTWURF:
        schreibe('robots.txt', 'User-agent: *\nDisallow: /\n')
    else:
        schreibe('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
        schreibe('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                 ''.join(f'  <url><loc>{URL}{u}</loc><lastmod>{date.today().isoformat()}</lastmod></url>\n' for u in ['/', '/leistungen/'] + [f'/leistungen/{l["id"]}/' for l in LEISTUNGEN] + ['/branchen/'] + [f'/branchen/{b["id"]}/' for b in BRANCHEN_SEITEN] + ['/standorte/duisburg/', '/einsatzgebiet/niederrhein/', '/ueber-uns/', '/kontakt/']) + '</urlset>\n')
    if not VORSCHAU:
        schreibe('CNAME', DOMAIN + '\n')
        schreibe('.nojekyll', '')
    print(f'Gebaut: {MODUS}, Entwurf={ENTWURF}, Formularversand={"aktiv" if ENDPOINT else "aus"} -> {os.path.normpath(OUT)}')
