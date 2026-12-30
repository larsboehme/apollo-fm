# Website Apollo Facility Management

Statische Website für apollo-fm.de, GitHub Pages (Branch main, Ordner /docs). Antworten auf Deutsch, kurz und direkt.
Dieses Repo ist öffentlich: keine internen Notizen hier ablegen.

## Aufbau

- `quelle/inhalte.py`: Stammdaten, Schalter (ENTWURF, HERO_VIDEO), RECHTLICHES, Leistungen, FAQ.
- `quelle/details.py`: Texte der Leistungs-, Branchen-, Duisburg- und Niederrhein-Seiten.
- `quelle/build.py`: `python3 quelle/build.py` baut docs/ (live), `python3 quelle/build.py vorschau` baut vorschau/.
- `quelle/pruefung.py`: Prüfung mit Playwright und Chrome, muss „KEINE PROBLEME“ melden.
- `quelle/logo.py`: Logo und Favicons. `druck/sticker/`: Sticker, neu erzeugen mit `python3 druck/sticker/sticker.py`.

docs/ nie von Hand ändern, immer in quelle/ ändern und neu bauen.

## Design

- Farben Navy (#14284B) und Weiß. Gold nur für „Angebot anfragen“-Buttons und das Label „Schwerpunkt“.
- Logo mit Serifen, Trennlinie im dunklen Logo navy, im weißen Logo weiß.
- Einstieg breit als Facility Management. Büro, Gastronomie, Arztpraxen erst weiter unten. „Arztpraxen“, nicht „MVZ“.
- Hero: Kontaktkarte rechts. Mit HERO_VIDEO = True stattdessen Video-Player (Datei in quelle/assets/video, HERO_VIDEO_DATEI).
- „Standort Duisburg“, nicht „Sitz“. Mindestauftrag ab 1.000 € netto monatlich.
- Keine erfundenen Referenzen, Kundenzahlen, Garantien, Versicherungs- oder Registerangaben.

Hosting, DNS und offene Punkte stehen im README.md.
