# Übergabe: Website Apollo Facility Management GmbH

Diese Datei fasst den Stand und alle Entscheidungen zusammen, damit die Arbeit in einem neuen Claude-Account nahtlos weitergeht. Antworten an Lars: Deutsch, kurz, direkt, locker.

## Projekt

- Website für die Apollo Facility Management GmbH (Domain apollo-fm.de, registriert bei IONOS).
- Vorbild war gebaeudeserviceboehme.de (Gebäudeservice Böhme): gleiche Struktur, aber alle Texte neu formuliert, keine Referenzen, eigenes Design.
- Repo: github.com/larsboehme/apollo-fm. Statisch, für GitHub Pages (Quelle: Branch main, Ordner /docs).

## Aufbau

- `quelle/inhalte.py`: Stammdaten, Schalter, Leistungen, FAQ. Hier stehen ENTWURF, HERO_VIDEO, RECHTLICHES.
- `quelle/details.py`: Texte der Leistungs-, Branchen-, Duisburg- und Niederrhein-Seiten.
- `quelle/build.py`: Generator. `python3 quelle/build.py` → docs/ (live, saubere URLs). `python3 quelle/build.py vorschau` → vorschau/ (Links mit index.html, zum Ansehen ohne Server).
- `quelle/assets/`: style.css, site.js, Bilder (WebP + JPEG), Schrift DM Sans (selbst gehostet), Video-Platzhalter.
- `quelle/logo.py`: Logo als Pfade (Gelasio 600 „Apollo“ + Trennlinie + Montserrat 600 „FACILITY / MANAGEMENT“), Favicons.
- `quelle/pruefung.py`: QA mit Playwright + Chrome (Titel, Beschreibungen, Überschriften, Alt-Texte, Formular, mobile Navigation, 360px). Muss „KEINE PROBLEME“ melden.
- `druck/sticker/`: Sticker weiß und navy (SVG/PNG/PDF), neu erzeugen mit `python3 druck/sticker/sticker.py`.

## Design-Entscheidungen (von Lars so gewollt)

- Farben: Navy (#14284B) und Weiß. Gold nur für „Angebot anfragen“-Buttons und das Label „Schwerpunkt“, sonst nirgends.
- Logo Variante C (Serifen). Trennlinie im dunklen Logo navy, in der weißen Variante weiß.
- Einstieg breit als Facility Management („Facility Management für Ihre Gewerbeimmobilie“). Büro, Gastronomie, Arztpraxen erst weiter unten als Schwerpunkte. Nur „Arztpraxen“, nicht „MVZ“.
- Einsatzgebiet: Duisburg, Niederrhein, Ruhrgebiet, Düsseldorf. Einziger Standort: Duisburg. Ortslisten Kreis Wesel, Kleve, Viersen, Krefeld/Neuss in details.py.
- Hero: Video als Player im Vordergrund rechts (nicht im Hintergrund), Bildunterschrift „Lars Böhme – Geschäftsführer der Apollo Facility Management GmbH“. Aktuell Platzhalter-Video; Lars liefert das echte Video nach (Datei in quelle/assets/video ersetzen, HERO_VIDEO_DATEI anpassen). „rückgängig“ = HERO_VIDEO = False → Kontaktkarte statt Video.
- Mindestauftrag: ab 1.000 € netto monatlich. Keine erfundenen Referenzen, Garantien oder Versicherungsangaben.

## Stammdaten

- Apollo Facility Management GmbH, Auf dem Damm 112, 47137 Duisburg
- info@apollo-fm.de, 0203 79908304 (Nummer wird auch von den Böhme-Firmen genutzt; eigene Nummer für Google-Unternehmensprofil empfohlen)
- Geschäftsführer und Verantwortlicher: Lars Böhme
- Registergericht: Amtsgericht Kleve. HRB-Nummer und USt-IdNr. fehlen noch – nicht erfinden.
- Offen: Satzungssitz prüfen (Kleve als Registergericht passt nicht zu Duisburg).

## Stand

- ENTWURF = True: noindex, Entwurfsbalken, Formular sendet nicht, Impressum mit Platzhaltern. build.py bricht ab, wenn ENTWURF=False und Pflichtangaben fehlen.
- GitHub Pages ist NICHT aktiviert, DNS ist NICHT geändert. Das erst nach abschließender Prüfung und ausdrücklichem OK von Lars.

## Bis zum Livegang

1. HRB-Nummer, USt-IdNr., Mail-Anbieter (Google Workspace) in RECHTLICHES eintragen.
2. Datenschutzerklärung prüfen (GitHub Pages, FormSubmit).
3. Echtes Video einsetzen, Hinweis „Platzhalter-Video“ verschwindet mit ENTWURF=False.
4. ENTWURF = False, bauen, pruefung.py.
5. GitHub Pages: main /docs, Custom Domain apollo-fm.de, Enforce HTTPS.
6. IONOS DNS: A 185.199.108.153 / .109 / .110 / .111, AAAA 2606:50c0:8000::153 bis 8003::153, CNAME www → larsboehme.github.io. Domain bei GitHub verifizieren (TXT).
7. FormSubmit einmalig über die Bestätigungsmail an info@apollo-fm.de aktivieren.
8. Search Console, Google-Unternehmensprofil, Sitemap einreichen.

Details zu Hosting, DNS und E-Mail (MX/SPF/DKIM/DMARC) stehen im README.md.
