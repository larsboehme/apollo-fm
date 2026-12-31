# apollo-fm.de

Website von **Apollo Facility Management** (Apollo Facility Management GmbH), Duisburg.
Statische Seite ohne Framework, gehostet über GitHub Pages.

> **Status: live-fähig** (`ENTWURF = False`). `docs/` ist die fertige Website. Registernummer und USt-IdNr. fehlen noch und werden im Impressum weggelassen, bis sie in `RECHTLICHES` stehen.

## Aufbau

```
docs/      fertige Website (Quelle für GitHub Pages: Branch main, Ordner /docs)
quelle/    Generator und Rohdateien
  inhalte.py   alle Texte, Kontaktdaten, Rechtsangaben, Schalter ENTWURF
  build.py     erzeugt docs/ (oder vorschau/ mit "python3 build.py vorschau")
  pruefung.py  automatische Prüfung (Links, Meta, Mobil, Tastatur, Formular)
  logo.py      erzeugt Logo-SVGs und Icons
  assets/      style.css, site.js, Schrift (DM Sans, selbst gehostet), Bilder
```

Änderungen immer in `quelle/` vornehmen und danach neu bauen:

```bash
pip install pillow fonttools brotli
cd quelle && python3 build.py && python3 pruefung.py   # pruefung.py braucht playwright + Chrome
```

## Seiten

| Pfad | Inhalt |
|---|---|
| `/` | Hero, Leistungen (Schwerpunkt Unterhaltsreinigung + 7 weitere), Branchen, Vorteile, 3 Schritte, Qualifizierung ab 1.000 € netto/Monat, FAQ, Kontaktformular |
| `/leistungen/` | alle 8 Leistungen im Detail |
| `/leistungen/<leistung>/` | 8 Leistungsseiten (Überblick, Zielgruppen, Vorteile, Ablauf, Formular, FAQ) |
| `/branchen/` + `/branchen/bueroreinigung/`, `/praxisreinigung/`, `/gastronomiereinigung/` | Branchenseiten |
| `/standorte/duisburg/` | Standort Duisburg mit Stadtbezirken |
| `/einsatzgebiet/niederrhein/` | Einsatzgebiet Niederrhein (Kreis Wesel, Kreis Kleve, Krefeld) |
| `/ueber-uns/` | Über uns |
| `/kontakt/` | Anfrageformular, Direktkontakt |
| `/impressum/`, `/datenschutz/` | Rechtstexte, `noindex` |
| `/404.html` | Fehlerseite |
| `/kennenlernen/` | Seite für Direktlinks mit Video. Nicht verlinkt, nicht in der Sitemap, `noindex`. Schalter: `LANDINGPAGE`. |

## Kontaktformular – Versandweg

- Prüfung im Browser (`assets/site.js`): Pflichtfelder, E-Mail-Format, Telefonformat, Einwilligung; Fehlermeldungen direkt am Feld, Fehlerübersicht, Fokus auf erstes fehlerhaftes Feld.
- Versand im Live-Betrieb per `fetch` an ein eigenes **Google Apps Script** (Web-App im Google-Konto info@apollo-fm.de, Adresse in `FORM_ENDPOINT`). Es prüft die Angaben, trägt sie in eine Google-Tabelle ein und schickt eine E-Mail an `info@apollo-fm.de` mit einem Knopf zum Antworten an den Kunden (Absender ist noreply@, „Antworten“ geht nicht an den Kunden).
  - Der Code des Scripts liegt nicht in diesem Repo.
  - Gesendet wird als `text/plain`, weil Apps Script keine CORS-Voranfragen beantwortet. Die Content-Security-Policy erlaubt dafür `script.google.com` und `script.googleusercontent.com`.
  - Nach Änderungen am Script: Bereitstellungen verwalten → Bearbeiten → Neue Version. So bleibt die Adresse gleich.
  - Bei kurzen Aussetzern sendet die Seite dieselbe Anfrage bis zu zweimal erneut, das Script stellt sie nur einmal zu.
  - Schlägt der Versand fehl, zeigt die Seite einen Hinweis mit vorausgefülltem E-Mail-Link und der Telefonnummer.
- `pruefung.py` fängt den Versand ab und verschickt nichts.
- Im Entwurf (`ENTWURF = True`) wird nichts gesendet; nach erfolgreicher Prüfung erscheint ein Entwurfshinweis.

## Hosting-Konfiguration

### 1. GitHub Pages
Repository → Settings → Pages:
- Source: **Deploy from a branch**, Branch **main**, Ordner **/docs**
- Custom domain: **apollo-fm.de** (steht bereits in `docs/CNAME`)
- Nach erfolgreicher DNS-Prüfung: **Enforce HTTPS** aktivieren

Zusätzlich empfohlen: Profil-Settings → Pages → **Add a verified domain** `apollo-fm.de` (TXT-Eintrag `_github-pages-challenge-larsboehme`), damit niemand anderes die Domain mit einem eigenen Repo belegen kann.

### 2. DNS bei IONOS (Domain apollo-fm.de)
Reihenfolge: erst Custom domain bei GitHub eintragen, dann DNS ändern. MX-, TXT- und DKIM-Einträge (E-Mail) nicht anfassen.

Vorhandene A/AAAA-Einträge für `@` und `www` (z. B. IONOS-Parkseite) vorher löschen.

| Typ | Host | Wert |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | larsboehme.github.io |

`www.apollo-fm.de` wird von GitHub automatisch auf `apollo-fm.de` umgeleitet.

## Noch offen

1. GitHub Pages aktivieren, DNS setzen, HTTPS erzwingen.
2. Nach jeder Änderung am Formularversand: einmal echt absenden und Mail und Tabelle prüfen.
3. In `RECHTLICHES`: `registernummer` eintragen, sobald sie vorliegt. `ust_id` nach Erteilung.
4. Impressum und Datenschutzerklärung fachkundig prüfen lassen.
5. Google Search Console: Domain bestätigen, `https://apollo-fm.de/sitemap.xml` einreichen.

## Bilder

Ausgeliefert werden WebP (640/1200 px) mit JPEG-Fallback.

## SEO

Auf der Seite umgesetzt:
- Eigener Titel (max. ca. 60 Zeichen) und eigene Beschreibung (max. ca. 160 Zeichen) je Seite, mit Keywords wie „Gebäudereinigung Duisburg“, „Niederrhein“, „Büroreinigung“, „Praxisreinigung“, „Gastronomiereinigung“
- Eine H1 je Seite, saubere Überschriftenfolge, sprechende URLs, Canonical je Seite
- Strukturierte Daten (JSON-LD): LocalBusiness mit Adresse, Telefon und Einsatzgebiet (Startseite), Service je Leistungs-/Branchenseite, FAQPage, BreadcrumbList, WebSite
- Open-Graph-Bild passend zur Seite, `geo.region`/`geo.placename`
- Interne Verlinkung: Leistungen ↔ Branchen ↔ Duisburg ↔ Niederrhein, Footer mit allen Kernseiten
- Bilder als WebP mit Größenangaben, Lazy Loading, eigene Schrift ohne Fremdserver, kein Tracking
- `sitemap.xml` mit allen indexierbaren Seiten (wird erst im Live-Modus erzeugt), `robots.txt`

Nach dem Livegang (außerhalb des Codes, aber für Rankings entscheidend):
1. Google Search Console: Domain bestätigen, Sitemap einreichen, Seiten zur Indexierung anfragen
2. Google-Unternehmensprofil für Apollo anlegen (Kategorie „Gebäudereinigungsdienst“, Einzugsgebiet Niederrhein/Ruhrgebiet/Düsseldorf, Website apollo-fm.de).
3. Bing Webmaster Tools (Import aus Search Console)
4. Einträge in Branchenverzeichnisse (Gelbe Seiten, Das Örtliche, 11880, IHK-Firmenverzeichnis) mit identischer Schreibweise von Name, Adresse, Telefon
5. Erste Google-Bewertungen von echten Apollo-Kunden einholen
