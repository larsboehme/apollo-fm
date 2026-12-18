# apollo-fm.de

Website von **Apollo Facility Management** (Apollo Facility Management GmbH i. G.), Duisburg.
Statische Seite ohne Framework, gehostet über GitHub Pages.

> **Status: ENTWURF – nicht veröffentlichen.** GitHub Pages ist noch nicht aktiviert, DNS ist noch nicht eingerichtet.
> Die Seite trägt `noindex`, `robots.txt` sperrt alles, das Formular sendet nicht, Impressum und Datenschutz enthalten markierte Platzhalter.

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
| `/impressum/`, `/datenschutz/` | Entwurf mit Platzhaltern, `noindex` |
| `/404.html` | Fehlerseite |

## Kontaktformular – Versandweg

- Prüfung im Browser (`assets/site.js`): Pflichtfelder, E-Mail-Format, Telefonformat, Einwilligung; Fehlermeldungen direkt am Feld, Fehlerübersicht, Fokus auf erstes fehlerhaftes Feld.
- Versand im Live-Betrieb per `fetch` (JSON) an **FormSubmit**: `https://formsubmit.co/ajax/info@apollo-fm.de` → E-Mail an `info@apollo-fm.de`.
  - Beim allerersten Absenden schickt FormSubmit eine Aktivierungsmail an info@apollo-fm.de. Erst nach Klick auf den Link werden Anfragen zugestellt.
  - Spam-Schutz: verstecktes Feld `_honey`.
  - Schlägt der Versand fehl, zeigt die Seite einen Hinweis mit vorausgefülltem E-Mail-Link und der Telefonnummer.
- Im Entwurf (`ENTWURF = True`) wird nichts gesendet; nach erfolgreicher Prüfung erscheint ein Entwurfshinweis.

## Hosting-Konfiguration (erst beim Livegang ausführen)

### 1. GitHub Pages
Repository → Settings → Pages:
- Source: **Deploy from a branch**, Branch **main**, Ordner **/docs**
- Custom domain: **apollo-fm.de** (steht bereits in `docs/CNAME`)
- Nach erfolgreicher DNS-Prüfung: **Enforce HTTPS** aktivieren

Zusätzlich empfohlen: Profil-Settings → Pages → **Add a verified domain** `apollo-fm.de` (TXT-Eintrag `_github-pages-challenge-larsboehme`), damit niemand anderes die Domain mit einem eigenen Repo belegen kann.

### 2. DNS bei IONOS (Domain apollo-fm.de)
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

### 3. E-Mail (Google Workspace, falls so entschieden)
MX- und TXT-Einträge kommen aus der Google-Admin-Konsole (Domain-Bestätigung, MX `smtp.google.com`, SPF `v=spf1 include:_spf.google.com ~all`, DKIM aus der Admin-Konsole, DMARC z. B. `v=DMARC1; p=none; rua=mailto:info@apollo-fm.de`). Die Website-Einträge oben stören die Mail-Einträge nicht.

## Livegang-Checkliste

1. Gründung: Schreibweise der Firma mit Gesellschaftsvertrag abgleichen (`RECHTLICHES['firma']` in `quelle/inhalte.py`).
2. In `RECHTLICHES` eintragen: Geschäftsführung, Registergericht, HRB (nach Eintragung „i. G.“ entfernen), USt-IdNr., Verantwortlicher nach § 18 MStV, Mail-Anbieter.
3. Datenschutzerklärung fachkundig prüfen lassen (Hosting GitHub/USA, FormSubmit, Mail-Anbieter).
4. Postfach info@apollo-fm.de einrichten und testen.
5. `ENTWURF = False` setzen, `python3 build.py` und `python3 pruefung.py` ausführen, committen.
6. GitHub Pages aktivieren, DNS bei IONOS setzen, HTTPS erzwingen.
7. Formular einmal absenden, FormSubmit-Aktivierungslink bestätigen, Testanfrage prüfen.
8. Google Search Console: Domain bestätigen, `https://apollo-fm.de/sitemap.xml` einreichen.

## Bilder

Alle Fotos wurden auf Logos und Beschriftungen des Gebäudeservice Böhme geprüft; Motive mit Böhme-Branding wurden zugeschnitten oder nicht verwendet. Ausgeliefert werden WebP (640/1200 px) mit JPEG-Fallback.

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
2. Google-Unternehmensprofil für Apollo anlegen (Kategorie „Gebäudereinigungsdienst“, Einzugsgebiet Niederrhein/Ruhrgebiet/Düsseldorf, Website apollo-fm.de). **Achtung:** Adresse und Telefonnummer 0203 79908304 werden auch von Hausverwaltung/Gebäudeservice Böhme genutzt. Google kann Profile mit gleicher Adresse und Nummer zusammenlegen oder ablehnen – für Apollo möglichst eine eigene Telefonnummer verwenden.
3. Bing Webmaster Tools (Import aus Search Console)
4. Einträge in Branchenverzeichnisse (Gelbe Seiten, Das Örtliche, 11880, IHK-Firmenverzeichnis) mit identischer Schreibweise von Name, Adresse, Telefon
5. Erste Google-Bewertungen von echten Apollo-Kunden einholen
