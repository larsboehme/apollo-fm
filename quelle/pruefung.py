"""Automatische Prüfung der gebauten Seite (docs/) mit lokalem Webserver und Chromium.

  python3 pruefung.py [ordner]   -> Bericht auf der Konsole, Screenshots in /tmp/apollo-shots
Prüft: Links/Assets, Konsolenfehler, Meta-Daten, Überschriften, Alt-Texte, horizontales Scrollen,
mobile Navigation per Tastatur, Formularvalidierung, Seitengewicht.
"""
import asyncio, os, sys, re, threading, functools, http.server, socketserver
from urllib.parse import urljoin, urlparse
from playwright.async_api import async_playwright
from inhalte import LANDING_PFAD

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'docs'))
PORT = 8799
BASE = f'http://localhost:{PORT}'
SHOTS = '/tmp/apollo-shots'
os.makedirs(SHOTS, exist_ok=True)
probleme, infos = [], []


def server():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    h = functools.partial(H, directory=ROOT)
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    socketserver.ThreadingTCPServer.daemon_threads = True
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), h)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


async def main():
    httpd = server()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx = await b.new_context(viewport={'width': 1366, 'height': 900})
        # Formularversand abfangen: die Prüfung darf nie echte Anfragen verschicken
        versand, antwort = [], {'body': '{"success":true}'}
        async def formular_attrappe(route):
            versand.append(route.request)
            if antwort.pop('ausfall', None): return await route.abort()
            await route.fulfill(status=200, content_type='application/json', body=antwort['body'],
                                headers={'Access-Control-Allow-Origin': '*'})
        await ctx.route('https://script.google.com/**', formular_attrappe)
        seiten, gesehen, offen = {}, set(), ['/']
        landing = f'/{LANDING_PFAD}'
        hat_landing = os.path.isfile(os.path.join(ROOT, LANDING_PFAD, 'index.html'))
        if hat_landing: offen.append(landing)
        fehler_konsole = []
        # ---- Crawl ----
        while offen:
            pfad = offen.pop()
            if pfad in gesehen:
                continue
            gesehen.add(pfad)
            pg = await ctx.new_page()
            pg.on('console', lambda m, p=pfad: fehler_konsole.append((p, m.text)) if m.type == 'error' else None)
            pg.on('pageerror', lambda e, p=pfad: fehler_konsole.append((p, str(e))))
            gewicht = {'n': 0, 'bytes': 0}
            async def resp(r, g=gewicht):
                try:
                    if r.status >= 400:
                        probleme.append(f'{pfad}: HTTP {r.status} für {r.url}')
                    body = await r.body()
                    g['n'] += 1; g['bytes'] += len(body)
                except Exception:
                    pass
            pg.on('response', lambda r: asyncio.ensure_future(resp(r)))
            res = await pg.goto(BASE + pfad, wait_until='networkidle')
            if not res or res.status != 200:
                probleme.append(f'{pfad}: Seite liefert {res.status if res else "keine Antwort"}')
                await pg.close(); continue
            # alle Bilder laden (lazy), dann Gewicht messen
            await pg.evaluate('document.querySelectorAll("img[loading=lazy]").forEach(i=>i.loading="eager")')
            await pg.wait_for_timeout(600)
            d = await pg.evaluate('''() => ({
                title: document.title,
                desc: document.querySelector('meta[name=description]')?.content || '',
                canon: document.querySelector('link[rel=canonical]')?.href || '',
                robots: document.querySelector('meta[name=robots]')?.content || '',
                h1: document.querySelectorAll('h1').length,
                imgsOhneAlt: [...document.querySelectorAll('img')].filter(i => !i.hasAttribute('alt')).map(i => i.src),
                imgsKaputt: [...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0).map(i => i.currentSrc || i.src),
                links: [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')),
                ids: [...document.querySelectorAll('[id]')].map(e => e.id),
                dupIds: (() => { const s = {}, d = []; document.querySelectorAll('[id]').forEach(e => { if (s[e.id]) d.push(e.id); s[e.id] = 1 }); return d })(),
                ogImage: document.querySelector('meta[property="og:image"]')?.content || '',
                lang: document.documentElement.lang,
                headings: [...document.querySelectorAll('h1,h2,h3')].map(h => +h.tagName[1]),
                labels: [...document.querySelectorAll('input:not([type=hidden]):not(.hp),select,textarea')].filter(e => !document.querySelector('label[for="' + e.id + '"]')).map(e => e.name),
                fontOk: document.fonts.check('16px "DM Sans"'),
            })''')
            seiten[pfad] = d
            infos.append(f'{pfad}: {gewicht["n"]} Anfragen, {gewicht["bytes"] / 1024:.0f} KB (alle Bilder geladen), Titel {len(d["title"])} Z., Beschreibung {len(d["desc"])} Z., robots={d["robots"]}')
            if d['h1'] != 1: probleme.append(f'{pfad}: {d["h1"]} h1-Überschriften')
            if not d['title'] or len(d['title']) > 65: probleme.append(f'{pfad}: Titellänge {len(d["title"])}')
            if not (50 <= len(d['desc']) <= 170): probleme.append(f'{pfad}: Beschreibungslänge {len(d["desc"])}')
            if d['imgsOhneAlt']: probleme.append(f'{pfad}: Bilder ohne alt: {d["imgsOhneAlt"]}')
            if d['imgsKaputt']: probleme.append(f'{pfad}: Bilder laden nicht: {d["imgsKaputt"]}')
            if d['dupIds']: probleme.append(f'{pfad}: doppelte IDs {d["dupIds"]}')
            if d['labels']: probleme.append(f'{pfad}: Felder ohne Label {d["labels"]}')
            if not d['fontOk']: probleme.append(f'{pfad}: Schrift DM Sans nicht geladen')
            if d['lang'] != 'de': probleme.append(f'{pfad}: lang-Attribut fehlt')
            hs = d['headings']
            for a, b2 in zip(hs, hs[1:]):
                if b2 > a + 1: probleme.append(f'{pfad}: Überschriftensprung h{a} → h{b2}'); break
            for href in d['links']:
                if href.startswith(('tel:', 'mailto:')):
                    continue
                ziel = urljoin(BASE + pfad, href)
                u = urlparse(ziel)
                if u.netloc != urlparse(BASE).netloc:
                    infos.append(f'{pfad}: externer Link {href}')
                    continue
                if u.fragment:
                    zielseite = u.path
                    if zielseite == pfad or (zielseite == pfad.rstrip('/') + '/'):
                        if u.fragment not in d['ids']: probleme.append(f'{pfad}: Anker #{u.fragment} fehlt')
                    else:
                        # später prüfen
                        offen.append(u.path); seiten.setdefault('_anker', []).append((pfad, u.path, u.fragment))
                        continue
                if u.path not in gesehen:
                    offen.append(u.path)
            await pg.close()
        for von, zu, anker in seiten.pop('_anker', []):
            if zu in seiten and anker not in seiten[zu]['ids']:
                probleme.append(f'{von}: Link auf {zu}#{anker}, Anker fehlt')
        # ---- Seite für Direktlinks: nirgends verlinkt, nicht in Sitemap/robots.txt, noindex ----
        if hat_landing:
            for von, d in seiten.items():
                if von != landing and any(LANDING_PFAD in l for l in d['links']): probleme.append(f'{von}: verlinkt auf {landing}')
            for f in ('sitemap.xml', 'robots.txt'):
                fp = os.path.join(ROOT, f)
                if os.path.isfile(fp) and LANDING_PFAD in open(fp, encoding='utf-8').read(): probleme.append(f'{f}: nennt {landing}')
            if 'noindex' not in seiten[landing]['robots']: probleme.append(f'{landing}: noindex fehlt')
        for p_, t in fehler_konsole:
            probleme.append(f'{p_}: Konsolenfehler: {t}')
        infos.append('Geprüfte Seiten: ' + ', '.join(sorted(seiten)))

        # ---- 404 ----
        pg = await ctx.new_page()
        r = await pg.goto(BASE + '/404.html')
        infos.append(f'/404.html: {r.status}')
        await pg.close()

        # ---- Horizontales Scrollen bei 360 px ----
        m = await b.new_context(viewport={'width': 360, 'height': 780}, device_scale_factor=2, is_mobile=True, has_touch=True)
        for pfad in sorted(seiten):
            pg = await m.new_page()
            await pg.goto(BASE + pfad, wait_until='networkidle')
            sw = await pg.evaluate('document.documentElement.scrollWidth')
            if sw > 361: probleme.append(f'{pfad}: horizontales Scrollen bei 360 px (Breite {sw})')
            klein = await pg.evaluate('''() => [...document.querySelectorAll('a,button,input,select,summary')].filter(e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && (r.height < 40) && !e.closest('.foot-grid,.prose,.crumbs,.consent,.hint,.notice,p') }).map(e => (e.textContent || e.name || e.tagName).trim().slice(0, 30))''')
            if klein: infos.append(f'{pfad}: Tippziele unter 40 px (mobil): {klein[:6]}')
            await pg.close()

        # ---- Mobile Navigation per Tastatur ----
        pg = await m.new_page()
        await pg.goto(BASE + '/', wait_until='networkidle')
        await pg.focus('.nav-toggle')
        await pg.keyboard.press('Enter')
        await pg.wait_for_timeout(250)
        st = await pg.evaluate('({exp: document.querySelector(".nav-toggle").getAttribute("aria-expanded"), vis: getComputedStyle(document.getElementById("hauptnavigation")).visibility, fokus: document.activeElement.textContent.trim()})')
        if st['exp'] != 'true' or st['vis'] != 'visible': probleme.append(f'Mobile Navigation öffnet nicht per Tastatur: {st}')
        await pg.screenshot(path=f'{SHOTS}/mobil-menue.png')
        await pg.keyboard.press('Escape')
        await pg.wait_for_timeout(250)
        st2 = await pg.evaluate('({exp: document.querySelector(".nav-toggle").getAttribute("aria-expanded"), fokus: document.activeElement.className})')
        if st2['exp'] != 'false' or 'nav-toggle' not in st2['fokus']: probleme.append(f'Escape schließt Menü nicht sauber: {st2}')
        infos.append(f'Mobile Navigation: öffnet per Enter (Fokus auf „{st["fokus"]}“), Escape schließt und setzt Fokus zurück')
        await pg.close()

        # ---- Tastatur: erster Tab = Skip-Link ----
        pg = await ctx.new_page()
        await pg.goto(BASE + '/', wait_until='networkidle')
        await pg.keyboard.press('Tab')
        cls = await pg.evaluate('document.activeElement.className')
        if cls != 'skip': probleme.append(f'Erster Tab trifft nicht den Skip-Link ({cls})')
        await pg.keyboard.press('Enter')
        await pg.wait_for_timeout(200)
        await pg.keyboard.press('Tab')
        neu = await pg.evaluate('document.activeElement.closest("main") !== null')
        if not neu: probleme.append('Skip-Link führt nicht in den Hauptinhalt')
        # ---- Formular ----
        await pg.goto(BASE + '/kontakt/', wait_until='networkidle')
        await pg.click('form button[type=submit]')
        await pg.wait_for_timeout(200)
        r = await pg.evaluate('''() => ({summary: document.querySelector('[data-state=summary]').textContent, hidden: document.querySelector('[data-state=summary]').hidden,
              invalid: [...document.querySelectorAll('[aria-invalid=true]')].map(e => e.name), fokus: document.activeElement.name})''')
        if r['hidden'] or len(r['invalid']) < 6: probleme.append(f'Formularvalidierung leer: {r}')
        infos.append(f'Formular leer abgeschickt: „{r["summary"]}“, ungültig: {r["invalid"]}, Fokus auf: {r["fokus"]}')
        await pg.screenshot(path=f'{SHOTS}/formular-fehler.png', full_page=False, clip={'x': 0, 'y': 250, 'width': 1366, 'height': 900})
        await pg.fill('#k-email', 'kein-mail')
        await pg.fill('#k-name', 'Test Person'); await pg.fill('#k-firma', 'Muster GmbH')
        await pg.select_option('#k-objektart', index=1); await pg.fill('#k-ort', '47051 Duisburg')
        await pg.select_option('#k-leistung', index=1); await pg.fill('#k-nachricht', 'Büro mit 12 Arbeitsplätzen, 3x pro Woche')
        await pg.check('#k-ds'); await pg.fill('#k-telefon', 'abc')
        await pg.click('form button[type=submit]'); await pg.wait_for_timeout(150)
        r = await pg.evaluate('[...document.querySelectorAll("[aria-invalid=true]")].map(e => e.name + ": " + document.getElementById(e.id + "-err").textContent)')
        infos.append(f'Formular mit falscher E-Mail/Telefon: {r}')
        if len(r) != 2: probleme.append(f'Formatprüfung unerwartet: {r}')
        await pg.fill('#k-email', 'test@example.com'); await pg.fill('#k-telefon', '0203 123456')
        if await pg.evaluate('document.querySelector("form[data-form]").dataset.endpoint !== ""'):
            antwort['body'] = '{"success":false,"grund":"limit"}'
            await pg.click('form button[type=submit]'); await pg.wait_for_timeout(600)
            r = await pg.evaluate('({err: !document.querySelector("[data-state=err]").hidden, ok: !document.querySelector("[data-state=ok]").hidden, name: document.querySelector("#k-name").value, mail: document.querySelector("[data-mailto]").href})')
            if not r['err'] or r['ok'] or not r['name'] or 'Muster' not in r['mail']: probleme.append(f'Fehlgeschlagener Versand: keine ehrliche Fehlermeldung ({r})')
            antwort['body'] = '{"success":true}'; antwort['ausfall'] = True   # danach: ein Aussetzer, die Wiederholung muss ankommen
            if any(v.method != 'POST' or not v.headers.get('content-type', '').startswith('text/plain') for v in versand): probleme.append('Formular: Anfrage muss als POST mit text/plain gehen, sonst scheitert CORS bei Apps Script')
        await pg.click('form button[type=submit]'); await pg.wait_for_timeout(2600)
        if not await pg.evaluate('[...document.querySelectorAll("[data-state=info],[data-state=ok]")].some(e => !e.hidden)'): probleme.append('Gültiges Formular: keine Rückmeldung')
        if versand and (len(versand) != 3 or versand[1].post_data != versand[2].post_data): probleme.append(f'Formular: Wiederholung nach Aussetzer fehlt oder ist nicht identisch ({len(versand)} Anfragen)')
        r = await pg.evaluate('({info: document.querySelector("[data-state=info]")?.hidden === false, ok: !document.querySelector("[data-state=ok]").hidden})')
        infos.append(f'Formular gültig abgeschickt (Versand abgefangen): Entwurfshinweis sichtbar={r["info"]}, Erfolgsmeldung={r["ok"]}')
        await pg.close()

        # ---- Screenshots ----
        for name, vp, pfad in [('start-desktop', (1366, 900), '/'), ('start-mobil', (390, 844), '/'), ('leistungen-desktop', (1366, 900), '/leistungen/'),
                               ('kontakt-mobil', (390, 844), '/kontakt/'), ('impressum', (1366, 900), '/impressum/'), ('start-tablet', (820, 1180), '/')]:
            c = await b.new_context(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=1)
            pg = await c.new_page()
            await pg.goto(BASE + pfad, wait_until='networkidle')
            await pg.evaluate('document.querySelectorAll("img[loading=lazy]").forEach(i=>i.loading="eager")')
            await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{SHOTS}/{name}.png', full_page=True)
            await c.close()
        await b.close()
    httpd.shutdown()
    print('== PROBLEME ==' if probleme else '== KEINE PROBLEME ==')
    for x in probleme: print(' -', x)
    print('== INFO ==')
    for x in infos: print(' -', x)


asyncio.run(main())
