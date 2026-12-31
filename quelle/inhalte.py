"""Inhalte und Stammdaten für apollo-fm.de.

ENTWURF = True  -> Seite ist nicht für die Öffentlichkeit gedacht:
                   noindex überall, robots.txt sperrt alles, gelbes Entwurfsband,
                   Formular sendet nicht, Impressum zeigt Platzhalter.
ENTWURF = False -> Seite ist live. Pflicht sind firma, vertreten_durch, verantwortlich und mail_anbieter
                   (build.py bricht sonst ab). Fehlen Register oder USt-IdNr., entfällt der Abschnitt im Impressum.
"""

ENTWURF = False

# True = Video-Player rechts im Hero, False = Kontaktkarte. Erst wieder einschalten, wenn das echte Video da ist.
HERO_VIDEO = False
HERO_VIDEO_DATEI = 'hero-platzhalter.mp4'   # Platzhalter: langsame Kamerafahrt über das Duisburg-Foto

MARKE = 'Apollo Facility Management'
DOMAIN = 'apollo-fm.de'
URL = 'https://apollo-fm.de'
EMAIL = 'info@apollo-fm.de'
TEL = '0203 79908304'
TEL_LINK = '+4920379908304'
STRASSE = 'Auf dem Damm 112'
PLZ = '47137'
ORT = 'Duisburg'
GEBIET = 'am Niederrhein, im Ruhrgebiet und in Düsseldorf'   # wird als „… reinigt Büros {GEBIET}“ verwendet
GEBIET_KURZ = 'Niederrhein · Ruhrgebiet · Düsseldorf'
ORTE = ['Duisburg', 'Moers', 'Wesel', 'Dinslaken', 'Kamp-Lintfort', 'Rheinberg', 'Xanten', 'Kleve', 'Kevelaer', 'Geldern', 'Goch', 'Emmerich am Rhein', 'Krefeld', 'Viersen', 'Neuss', 'Düsseldorf', 'Ratingen', 'Oberhausen', 'Mülheim an der Ruhr', 'Essen', 'Bottrop', 'Gelsenkirchen']
MINDEST = '1.000 €'
FORM_ENDPOINT = 'https://script.google.com/macros/s/AKfycbytQL2gDYXvWQ22jObr5duMjEYfa9a2aq5gVqccQo1bOALI0ckeIWbp2SOrmmPHgUehQA/exec'   # Web-App-Adresse des Google Apps Script (https://script.google.com/macros/s/…/exec), Versandweg im Live-Betrieb

# None = noch offen, wird auf der Seite weggelassen.
RECHTLICHES = {
    'firma': 'Apollo Facility Management GmbH',
    'vertreten_durch': 'Lars Böhme (Geschäftsführer)',
    'registergericht': 'Amtsgericht Kleve',     # erscheint erst zusammen mit der Registernummer
    'registernummer': None,      # HRB ...
    'ust_id': None,              # USt-IdNr. nach Erteilung
    'verantwortlich': 'Lars Böhme',  # Verantwortlich i. S. d. § 18 Abs. 2 MStV
    'mail_anbieter': 'Google Workspace (Google Cloud EMEA Limited, Dublin, Irland)',
}

LEISTUNGEN = [
    dict(id='unterhaltsreinigung', titel='Unterhaltsreinigung', icon='sparkles', bild='unterhaltsreinigung',
         alt='Reinigungskraft wischt einen Schreibtisch in einem hellen Großraumbüro ab',
         kurz='Die laufende Reinigung Ihrer Büro-, Praxis- oder Gastronomieflächen nach festem Plan, außerhalb Ihrer Öffnungszeiten.',
         meta='Schwerpunkt · täglich bis wöchentlich',
         text=['Unterhaltsreinigung ist unser Kerngeschäft. Wir übernehmen die regelmäßige Reinigung von Büros, Verwaltungen, Arztpraxen und Gastronomiebetrieben am Niederrhein, im Ruhrgebiet und in Düsseldorf, von einmal pro Woche bis täglich.',
               'Wir arbeiten mit eigenem Objektschlüssel in den Randzeiten, sodass Ihre Mitarbeiter, Patienten oder Gäste davon nichts mitbekommen. Was in welchem Rhythmus erledigt wird, steht im Leistungsverzeichnis, das wir nach der Besichtigung gemeinsam mit Ihnen festlegen. Daraus ergibt sich eine feste Monatspauschale.'],
         punkte=['Arbeitsplätze, Besprechungsräume, Empfang', 'Böden saugen und feucht wischen', 'Sanitärräume reinigen und desinfizieren', 'Küchen, Teeküchen und Sozialräume', 'Abfall entsorgen, Verbrauchsmaterial auffüllen', 'Feste Teams, die Ihr Objekt kennen']),
    dict(id='glas-und-fensterreinigung', titel='Glas- und Fensterreinigung', icon='window', bild='glas-und-fensterreinigung',
         alt='Fensterreiniger zieht eine Glasfassade mit dem Abzieher ab',
         kurz='Fenster samt Rahmen, Glastüren, Trennwände und Schaufenster, im festen Turnus.',
         meta='quartalsweise oder halbjährlich',
         text=['Saubere Glasflächen prägen den Eindruck, den Kunden und Patienten von Ihren Räumen haben. Wir reinigen Fenster mit Rahmen und Falzen, Glastüren, Glastrennwände und Schaufenster.',
               'Die Glasreinigung lässt sich gut mit der Unterhaltsreinigung kombinieren, zum Beispiel quartalsweise. Sie steht dann als eigene Position im Leistungsverzeichnis.'],
         punkte=['Fenster innen und außen mit Rahmen', 'Glastüren und Glastrennwände', 'Schaufenster und Eingangsbereiche', 'Fester Turnus nach Vereinbarung']),
    dict(id='facility-management', titel='Facility Management', icon='wrench', bild='facility-management',
         alt='Haustechniker stellt den Türschließer an einem Hauseingang ein',
         kurz='Objektbetreuung und Hausmeisterleistungen: Kontrollgänge, Kleinreparaturen, Koordination von Fachfirmen.',
         meta='als monatliche Pauschale',
         text=['Neben der Reinigung kümmern wir uns auf Wunsch um den laufenden Betrieb Ihres Objekts: regelmäßige Kontrollgänge, kleinere Reparaturen und die Koordination von Fachfirmen, wenn mehr zu tun ist.',
               'Fällt uns bei der Reinigung ein Defekt auf, etwa an Spendern, Armaturen oder Leuchten, melden wir ihn und beheben ihn im vereinbarten Rahmen direkt.'],
         punkte=['Objektbegehungen nach Plan', 'Kleinreparaturen an Türen, Armaturen, Spendern, Leuchten', 'Mülltonnendienst', 'Koordination von Handwerkern']),
    dict(id='treppenhausreinigung', titel='Treppenhausreinigung', icon='stairs', bild='treppenhausreinigung',
         alt='Treppenhausflur wird mit dem Wischmopp gereinigt',
         kurz='Treppenhäuser, Eingänge und Flure in Geschäfts- und Wohngebäuden, im Wochenrhythmus.',
         meta='wöchentlich oder 14-tägig',
         text=['Für Geschäftshäuser, gemischt genutzte Gebäude und Wohnanlagen reinigen wir Treppen, Podeste, Eingangsbereiche und Flure regelmäßig.',
               'Jeder Einsatz ist nachvollziehbar, auf Wunsch mit Reinigungsnachweis im Objekt.'],
         punkte=['Treppen und Podeste kehren und wischen', 'Handläufe, Geländer, Lichtschalter', 'Eingang und Briefkastenanlage', 'Reinigungsnachweis im Objekt']),
    dict(id='bauendreinigung', titel='Bauendreinigung', icon='hardhat', bild='bauendreinigung',
         alt='Mitarbeiter reinigt nach einer Renovierung einen Fensterrahmen, daneben ein Industriesauger',
         kurz='Nach Umbau, Sanierung oder Neubau machen wir Ihre Flächen bezugsfertig.',
         meta='Einzelauftrag',
         text=['Nach Umbau oder Renovierung liegt feiner Staub auf allen Flächen, dazu kommen Farb- und Kleberreste. Wir reinigen Gewerbeflächen und Praxen so, dass Sie direkt einziehen oder öffnen können.',
               'Bei Bedarf arbeiten wir in Etappen: Grobreinigung während der Bauphase, Feinreinigung vor Abnahme oder Eröffnung.'],
         punkte=['Baugrob- und Baufeinreinigung', 'Farb-, Mörtel- und Kleberreste', 'Fenster, Rahmen, Fensterbänke', 'Termin vor Abnahme oder Eröffnung']),
    dict(id='winterdienst', titel='Winterdienst', icon='snow', bild='winterdienst',
         alt='Mitarbeiter räumt Schnee auf einem Gehweg vor einem Gebäude',
         kurz='Räumen und Streuen von November bis März, mit Übernahme der Räum- und Streupflicht.',
         meta='1. November bis 31. März',
         text=['Wir räumen und streuen Gehwege, Zugänge, Zufahrten und Parkplätze nach den Vorgaben Ihrer Stadt und dokumentieren jeden Einsatz.',
               'Abgerechnet wird als monatliche Pauschale von November bis März, unabhängig davon, wie oft es schneit.'],
         punkte=['Gehwege, Zugänge, Zufahrten', 'Streuen bei Glätte', 'Übernahme der Räum- und Streupflicht', 'Einsatzdokumentation']),
    dict(id='aussenanlagen', titel='Pflege der Außenanlagen', icon='leaf', bild='gartenpflege',
         alt='Gepflegte Rasenfläche vor einem modernen Bürogebäude',
         kurz='Rasen, Hecken, Beete, Wege und Parkplätze, damit der erste Eindruck stimmt.',
         meta='in der Vegetationszeit',
         text=['Gepflegte Außenanlagen sind das Erste, was Besucher von Ihrem Standort sehen. Wir übernehmen Rasen, Hecken, Beete, Pflasterflächen und Parkplätze in festen Abständen.',
               'Zusammen mit dem Winterdienst ist Ihre Außenanlage das ganze Jahr versorgt.'],
         punkte=['Rasen mähen, Kanten schneiden', 'Hecken- und Strauchschnitt', 'Unkraut auf Wegen und Beeten', 'Laub und Grünschnitt entsorgen']),
    dict(id='entruempelung', titel='Entrümpelung', icon='box', bild='entruempelung',
         alt='Zwei Mitarbeiter tragen einen Schrank aus einem Haus zum Transporter',
         kurz='Büro-, Lager- und Kellerflächen räumen, besenrein und mit fachgerechter Entsorgung.',
         meta='Einzelauftrag zum Festpreis',
         text=['Ob Umzug, Auszug eines Mieters oder volle Lager- und Kellerräume: Wir räumen Gewerbeflächen ganz oder teilweise.',
               'Nach einer Besichtigung erhalten Sie einen Festpreis. Wir übergeben die Flächen besenrein, auf Wunsch mit anschließender Reinigung.'],
         punkte=['Büro- und Lagerflächen', 'Keller und Nebenräume', 'Demontage von Möbeln', 'Fachgerechte Entsorgung']),
]

BRANCHEN = [
    dict(icon='building', titel='Büro und Verwaltung',
         text='Arbeitsplätze, Besprechungsräume, Küchen und Sanitär. Gereinigt wird abends oder früh morgens, damit Ihr Team morgens in saubere Räume kommt.',
         punkte=['Reinigung außerhalb der Bürozeiten', 'Schreibtische nach Absprache', 'Glas- und EDV-Reinigung als Zusatz']),
    dict(icon='utensils', titel='Gastronomie',
         text='Gasträume, Theke, Sanitär und Nebenräume, im Takt Ihrer Öffnungszeiten. Vor dem ersten Gast ist alles fertig.',
         punkte=['Einsätze nach Schließung oder vor Öffnung', 'Bodenpflege je nach Belag, auch maschinell', 'Sanitärbereiche mit Gästeanspruch']),
    dict(icon='stethoscope', titel='Arztpraxen',
         text='Behandlungs- und Wartebereiche, Empfang und Sanitär, mit sauberer Trennung der Bereiche und nachvollziehbarem Ablauf.',
         punkte=['Frischer Wischbezug für jeden Bereich', 'Reinigung nach Praxisschluss oder am Wochenende', 'Abgestimmt auf Ihren Hygieneplan']),
]

VORTEILE = [
    ('euro', 'Fester Monatspreis', 'Nach der Besichtigung bekommen Sie ein Leistungsverzeichnis und eine feste Pauschale. Keine Stundenzettel, keine Nachberechnung für vereinbarte Leistungen.'),
    ('user', 'Ein fester Ansprechpartner', 'Sie haben eine Person, die Ihr Objekt kennt und erreichbar ist, wenn etwas ist. Keine Hotline.'),
    ('eye', 'Kontrolle vor Ort', 'Am Anfang prüfen wir die Arbeit sehr engmaschig, im laufenden Betrieb wöchentlich oder 14-tägig. Auffälligkeiten klären wir intern, bevor sie Ihnen auffallen.'),
    ('droplet', 'Saubere Arbeitsweise', 'Für jeden Bereich ein frischer Wischbezug, statt denselben Mopp immer wieder ins Schmutzwasser zu tauchen. Das merkt man an Böden und Sanitär.'),
]

SCHRITTE = [
    ('search', 'Besichtigung', 'Sie schicken uns eine kurze Anfrage oder rufen an. Wir kommen kostenlos vorbei und nehmen Flächen, Wünsche und Zeitfenster auf.'),
    ('doc', 'Festpreisangebot', 'Sie erhalten ein Leistungsverzeichnis mit allen Positionen und eine feste monatliche Pauschale. Sie sehen genau, was wann gemacht wird.'),
    ('check', 'Start mit Kontrolle', 'Das Team wird im Objekt eingearbeitet. In den ersten Wochen kontrollieren wir besonders häufig, danach in festen Abständen.'),
]

FAQ = [
    ('Ab welchem Auftragsvolumen arbeiten Sie?',
     f'Für die laufende gewerbliche Unterhaltsreinigung nehmen wir Aufträge ab {MINDEST} netto im Monat an. So können wir jedem Objekt die Betreuung und Kontrolle geben, die es braucht. Ergänzende Leistungen wie Glasreinigung oder Winterdienst bieten wir vor allem zusätzlich zur Unterhaltsreinigung an.'),
    ('In welchem Gebiet sind Sie tätig?',
     f'Unser Standort ist in Duisburg. Wir betreuen Objekte am gesamten Niederrhein, im westlichen Ruhrgebiet und in Düsseldorf, zum Beispiel in {", ".join(ORTE[:-1])} und {ORTE[-1]}. Eine vollständige Übersicht finden Sie auf den Seiten Standort Duisburg und Einsatzgebiet Niederrhein.'),
    ('Was kostet die Reinigung?',
     'Das hängt von Fläche, Ausstattung, Rhythmus und Leistungsumfang ab. Nach der kostenlosen Besichtigung bekommen Sie ein Leistungsverzeichnis mit fester Monatspauschale, damit Sie genau wissen, was Sie bezahlen.'),
    ('Wann wird gereinigt?',
     'In der Regel außerhalb Ihrer Geschäftszeiten, also abends, nachts, früh morgens oder am Wochenende. Dafür übernehmen wir einen Objektschlüssel. Reinigung während des laufenden Betriebs bieten wir nur bei größeren Objekten an.'),
    ('Wie stellen Sie die Qualität sicher?',
     'Jedes Objekt hat ein schriftliches Leistungsverzeichnis und ein festes Team. Wir prüfen die Arbeit selbst vor Ort, zu Beginn sehr häufig, danach wöchentlich oder 14-tägig, und klären Auffälligkeiten direkt mit dem Team.'),
    ('Ist das Verbrauchsmaterial enthalten?',
     'Das legen wir im Angebot fest. Auf Wunsch stellen wir Papierhandtücher, Toilettenpapier, Seife und Müllbeutel und füllen sie bei jedem Einsatz auf.'),
    ('Können wir mehrere Leistungen kombinieren?',
     'Ja. Sie können die Unterhaltsreinigung mit Glasreinigung, Winterdienst oder Hausmeisterleistungen kombinieren. Sie haben dann einen Ansprechpartner und eine Rechnung.'),
]

# Seite für Direktlinks (Werbung, Anschreiben): nicht verlinkt, nicht in der Sitemap, noindex.
# LANDINGPAGE = False -> nur in der Vorschau gebaut, True -> auch in docs/ (live).
LANDINGPAGE = True
LANDING_PFAD = 'kennenlernen/'
LANDING_VIDEO = 'lars-boehme'   # .mp4, .jpg (Standbild) und .vtt (Untertitel) in assets/video
LANDING_VORTEILE = [
    ('Ein fester Ansprechpartner', 'Eine Person kennt Ihr Objekt und ist für Sie erreichbar, wenn etwas ist. Keine Hotline, kein Weiterreichen.'),
    ('Regelmäßige Objektkontrollen', 'Mit dem Thema Reinigung haben Sie nichts mehr zu tun. Mängel sollen uns auffallen, bevor sie Ihnen auffallen, und gehen intern direkt an das Team.'),
    ('Kein Sparen an Mopp und Lappen', 'Jeder Bereich bekommt einen frischen Wischbezug und eigene Tücher. Sanitär und Schreibtisch bleiben strikt getrennt.'),
]
# (Was wir aus der Praxis kennen, So machen wir es)
LANDING_VERGLEICH = [
    ('Ein Mopp für die komplette Etage', 'Ein frischer Wischbezug für jeden Bereich'),
    ('Der Lappen aus der Toilette wischt danach den Schreibtisch', 'Getrennte Tücher für Sanitär und Arbeitsplatz'),
    ('Mängel fallen zuerst dem Kunden auf', 'Regelmäßige Objektkontrollen, Kritik geht intern direkt ans Team'),
    ('Wechselnde Ansprechpartner, niemand kennt das Objekt', 'Ein fester Ansprechpartner, der Ihr Objekt kennt'),
    ('Stundenzettel und Nachberechnungen', 'Feste Monatspauschale, vorher schriftlich vereinbart'),
]
# Karte: Einsatzgebiet (Orte), keine Objekte. Orte: Name, Breite, Länge, CSS-Klasse. flaeche: Umriss, schematisch.
LANDING_REGIONEN = [
    dict(id='ruhrgebiet', name='Duisburg und Ruhrgebiet', text='Duisburg ist unser Standort und unser Schwerpunkt. Von hier aus sind wir in allen Stadtbezirken und im westlichen Ruhrgebiet für Sie da.',
         flaeche=[(51.50, 6.66), (51.575, 6.90), (51.565, 7.14), (51.41, 7.14), (51.365, 6.96), (51.375, 6.655)],
         orte=[('Duisburg', 51.418, 6.79, 'lp-duisburg'), ('Oberhausen', 51.482, 6.86, ''), ('Mülheim an der Ruhr', 51.388, 6.93, 'lp-klein'), ('Essen', 51.452, 7.05, 'lp-gross'), ('Bottrop', 51.525, 6.93, ''), ('Gelsenkirchen', 51.55, 7.05, 'lp-klein')]),
    dict(id='niederrhein', name='Niederrhein', text='Von Kleve bis Krefeld sind wir am gesamten Niederrhein für Ihr Gewerbeobjekt da. Die Anfahrt ist in der Pauschale enthalten.',
         flaeche=[(51.83, 6.06), (51.87, 6.24), (51.76, 6.58), (51.68, 6.76), (51.575, 6.90), (51.50, 6.66), (51.375, 6.655), (51.29, 6.62), (51.21, 6.32), (51.50, 6.18), (51.66, 6.06)],
         orte=[('Kleve', 51.785, 6.17, 'lp-gross'), ('Emmerich am Rhein', 51.832, 6.30, 'lp-klein'), ('Goch', 51.68, 6.17, ''), ('Xanten', 51.65, 6.40, ''), ('Wesel', 51.665, 6.67, 'lp-gross'), ('Kevelaer', 51.585, 6.26, ''),
               ('Geldern', 51.517, 6.33, ''), ('Rheinberg', 51.55, 6.55, ''), ('Dinslaken', 51.578, 6.78, ''), ('Kamp-Lintfort', 51.497, 6.50, 'lp-klein'), ('Moers', 51.448, 6.58, ''), ('Krefeld', 51.335, 6.54, 'lp-gross'), ('Viersen', 51.255, 6.41, '')]),
    dict(id='duesseldorf', name='Düsseldorf', text='In der Landeshauptstadt und den Nachbarstädten Neuss und Ratingen übernehmen wir die Reinigung Ihrer Gewerbeflächen nach festem Plan.',
         flaeche=[(51.375, 6.655), (51.365, 6.96), (51.28, 6.96), (51.16, 6.88), (51.15, 6.60), (51.29, 6.62)],
         orte=[('Düsseldorf', 51.235, 6.78, 'lp-gross'), ('Neuss', 51.185, 6.69, ''), ('Ratingen', 51.305, 6.85, '')]),
]
