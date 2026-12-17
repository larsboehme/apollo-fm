"""Zusatzinhalte für die Unterseiten (Aufbau angelehnt an gebaeudeserviceboehme.de, Texte eigenständig formuliert)."""
from inhalte import MINDEST

# ---------- je Leistung: Überblick, Zielgruppen, Vorteile, FAQ, verwandte Leistungen ----------
DETAILS = {
    'unterhaltsreinigung': dict(
        h1='Unterhaltsreinigung für Büro, Gastronomie und Praxis',
        umfang=['Arbeitsplätze, Besprechungsräume und Empfang', 'Böden saugen, kehren und nass wischen', 'Sanitärräume reinigen und desinfizieren',
                'Teeküchen, Küchen und Sozialräume', 'Papierkörbe leeren, Abfall trennen und entsorgen', 'Verbrauchsmaterial kontrollieren und auffüllen',
                'Türklinken, Lichtschalter und Handläufe', 'Zusätzlich buchbar: Grundreinigung, Glas- und EDV-Reinigung'],
        fuer=['Büros, Verwaltungen und Agenturen', 'Arztpraxen und Therapiepraxen', 'Restaurants, Bistros und Hotelgastronomie', 'Kanzleien und Beratungsunternehmen', 'Ladenlokale und Ausstellungsflächen'],
        vorteile=[('Leistungsverzeichnis', 'Jede Fläche, jeder Rhythmus steht schriftlich fest. Sie können jederzeit nachvollziehen, was vereinbart ist.'),
                  ('Festes Team', 'Dieselben Reinigungskräfte im Objekt, eingearbeitet auf Ihre Räume und Wünsche.'),
                  ('Außerhalb Ihrer Zeiten', 'Früh morgens, abends oder am Wochenende, damit Ihr Betrieb ungestört bleibt.'),
                  ('Kontrolle vor Ort', 'Zu Beginn sehr engmaschig, danach wöchentlich oder 14-tägig durch uns selbst.')],
        faq=[('Wie oft sollte gereinigt werden?', 'Das richtet sich nach Nutzung und Besucherzahl. Ein typisches Büro braucht zwei bis fünf Termine wöchentlich, in Praxen und Gastronomie ist tägliche Reinigung üblich. Bei der Besichtigung schlagen wir einen passenden Rhythmus vor.'),
             ('Bringen Sie Geräte und Reinigungsmittel mit?', 'Ja. Geräte, Reinigungsmittel und Wischbezüge stellen wir. Für jeden Bereich verwenden wir einen frischen Wischbezug, damit kein Schmutz von einem Raum in den nächsten getragen wird.'),
             ('Ab welchem Volumen übernehmen Sie eine Unterhaltsreinigung?', f'Laufende gewerbliche Unterhaltsreinigung bieten wir ab {MINDEST} netto im Monat an. Das entspricht grob einer Reinigung an mehreren Tagen pro Woche.'),
             ('Wie wird der Preis berechnet?', 'Grundlage sind Fläche, Ausstattung, Leistungsumfang und Rhythmus. Daraus entsteht eine feste Monatspauschale, die im Angebot klar aufgeschlüsselt ist.')],
        verwandt=['glas-und-fensterreinigung', 'facility-management', 'winterdienst']),
    'glas-und-fensterreinigung': dict(
        h1='Glas- und Fensterreinigung für Gewerbeobjekte',
        umfang=['Fenster innen und außen', 'Rahmen, Falze und Fensterbänke', 'Glastüren und Eingangsanlagen', 'Glastrennwände in Büros und Praxen',
                'Schaufenster und Ladenfronten', 'Vordächer und Oberlichter, soweit erreichbar', 'Höher gelegene Flächen mit Teleskopsystem', 'Fester Turnus oder Einzeltermin'],
        fuer=['Büro- und Verwaltungsgebäude', 'Arztpraxen mit Empfangs- und Wartebereich', 'Gastronomie mit großen Fensterfronten', 'Ladenlokale und Showrooms', 'Wohn- und Geschäftshäuser'],
        vorteile=[('Planbar im Turnus', 'Quartalsweise, halbjährlich oder nach Ihrem Bedarf, als feste Position im Leistungsverzeichnis.'),
                  ('Gründlich bis in den Rahmen', 'Nicht nur die Scheibe: Rahmen und Falze gehören bei uns dazu.'),
                  ('Kombinierbar', 'Mit der Unterhaltsreinigung zusammen gibt es einen Ansprechpartner und eine Rechnung.'),
                  ('Ohne Störung', 'Termine stimmen wir so ab, dass Kunden und Mitarbeiter möglichst wenig mitbekommen.')],
        faq=[('In welchem Abstand sollten Fenster gereinigt werden?', 'Bei Büros und Praxen sind zwei bis vier Durchgänge im Jahr üblich. Schaufenster und Eingangstüren brauchen oft häufiger Pflege.'),
             ('Reinigen Sie auch bei schlechtem Wetter?', 'Leichter Regen ist kein Problem. Bei Starkregen, Frost oder Sturm verschieben wir den Termin und stimmen einen neuen mit Ihnen ab.'),
             ('Was kostet eine Fensterreinigung?', 'Das hängt von Anzahl, Größe und Erreichbarkeit der Flächen ab. Nach der Besichtigung erhalten Sie einen Festpreis pro Durchgang.'),
             ('Kann ich die Glasreinigung einzeln buchen?', 'Vorrangig bieten wir sie zusammen mit einer laufenden Unterhaltsreinigung an. Einzelaufträge sind nach Verfügbarkeit möglich.')],
        verwandt=['unterhaltsreinigung', 'bauendreinigung', 'facility-management']),
    'facility-management': dict(
        h1='Facility Management und Hausmeisterservice',
        umfang=['Regelmäßige Objektbegehungen mit Protokoll', 'Kleinreparaturen an Türen, Schlössern und Armaturen', 'Austausch von Leuchtmitteln', 'Sichtkontrolle von Heizung, Beleuchtung und Technik',
                'Spender, Halterungen und Ausstattung instand halten', 'Mülltonnendienst nach Abfuhrplan', 'Koordination und Begleitung von Fachfirmen', 'Meldung von Mängeln mit Fotodokumentation'],
        fuer=['Bürogebäude und Gewerbeimmobilien', 'Arztpraxen und Ärztehäuser', 'Gastronomiebetriebe', 'Hausverwaltungen und Eigentümer', 'Wohn- und Geschäftshäuser'],
        vorteile=[('Ein Ansprechpartner', 'Reinigung und Haustechnik in einer Hand: Sie müssen nicht mehrere Dienstleister steuern.'),
                  ('Mängel früh erkennen', 'Wer regelmäßig im Objekt ist, sieht Defekte, bevor sie teuer werden.'),
                  ('Monatspauschale', 'Ein fester Betrag für das vereinbarte Stundenkontingent, Material nach Aufwand.'),
                  ('Dokumentiert', 'Begehungen und Arbeiten werden festgehalten und sind für Sie nachvollziehbar.')],
        faq=[('Was gehört zum Hausmeisterservice?', 'Typisch sind Kontrollgänge, kleine Reparaturen, Leuchtmittelwechsel, Mülltonnendienst und die Koordination von Handwerkern. Den genauen Umfang legen wir im Leistungsverzeichnis fest.'),
             ('Übernehmen Sie auch größere Reparaturen?', 'Größere Arbeiten koordinieren wir mit geeigneten Fachbetrieben und begleiten sie vor Ort. Sie erhalten vorher ein Angebot zur Freigabe.'),
             ('Wie wird abgerechnet?', 'Meist über eine monatliche Pauschale für ein festes Zeitkontingent. Material und Ersatzteile rechnen wir nach Aufwand ab.'),
             ('Lässt sich das mit der Reinigung kombinieren?', 'Ja, das ist sogar der häufigste Fall. Fällt dem Reinigungsteam ein Defekt auf, kümmern wir uns direkt darum.')],
        verwandt=['unterhaltsreinigung', 'aussenanlagen', 'winterdienst']),
    'treppenhausreinigung': dict(
        h1='Treppenhausreinigung für Geschäfts- und Wohnhäuser',
        umfang=['Treppenstufen und Podeste kehren und nass wischen', 'Handläufe und Geländer abwischen', 'Lichtschalter, Klingel- und Briefkastenanlage', 'Eingangsbereich und Fußmatten',
                'Aufzugskabine innen', 'Kellergänge und Gemeinschaftsräume nach Vereinbarung', 'Treppenhausfenster im vereinbarten Turnus', 'Reinigungsnachweis im Objekt'],
        fuer=['Wohn- und Geschäftshäuser', 'Bürogebäude mit mehreren Mietern', 'Hausverwaltungen', 'Eigentümergemeinschaften', 'Ärztehäuser'],
        vorteile=[('Fester Wochentag', 'Mieter und Verwaltung wissen, wann gereinigt wird.'),
                  ('Nachvollziehbar', 'Jeder Einsatz ist auf dem Reinigungsnachweis im Objekt vermerkt.'),
                  ('Umlagefähig', 'Klar beschriebene Leistung, die sich sauber über die Betriebskosten abrechnen lässt.'),
                  ('Erweiterbar', 'Auf Wunsch mit Hausmeisterservice, Außenanlagen und Winterdienst kombiniert.')],
        faq=[('Wie oft wird das Treppenhaus gereinigt?', 'Üblich ist wöchentlich, bei viel Durchgangsverkehr auch zweimal pro Woche. Kleinere Häuser kommen mit 14-tägiger Reinigung aus.'),
             ('Sind die Kosten auf Mieter umlegbar?', 'Die Treppenhausreinigung gehört grundsätzlich zu den umlagefähigen Betriebskosten. Wir beschreiben die Leistung so, dass die Abrechnung nachvollziehbar ist.'),
             ('Was passiert, wenn ein Termin ausfällt?', 'Fällt ein Termin aus, holen wir ihn kurzfristig nach und vermerken das auf dem Nachweis.'),
             ('Reinigen Sie auch Kellerräume?', 'Ja, Kellergänge und Gemeinschaftsräume können wir in festem Turnus mit aufnehmen.')],
        verwandt=['facility-management', 'aussenanlagen', 'winterdienst']),
    'bauendreinigung': dict(
        h1='Bauendreinigung nach Umbau und Sanierung',
        umfang=['Baugrobreinigung während der Bauphase', 'Bauendreinigung vor Abnahme oder Übergabe', 'Entfernen von Baustaub auf allen Flächen', 'Farb-, Mörtel- und Kleberreste',
                'Schutzfolien und Aufkleber entfernen', 'Fenster, Rahmen und Fensterbänke', 'Sanitärobjekte, Fliesen und Armaturen', 'Böden je nach Belag gesaugt und gewischt'],
        fuer=['Bauträger und Generalunternehmer', 'Handwerksbetriebe', 'Unternehmen nach Umbau oder Umzug', 'Praxen und Gastronomie vor Eröffnung', 'Eigentümer nach Sanierung'],
        vorteile=[('Termintreu', 'Wir planen rückwärts vom Übergabetermin und halten ihn.'),
                  ('In Etappen möglich', 'Grob während der Bauphase, fein kurz vor der Abnahme.'),
                  ('Festpreis', 'Nach Besichtigung ein fester Preis für den vereinbarten Umfang.'),
                  ('Anschluss möglich', 'Nach der Eröffnung kann die laufende Unterhaltsreinigung nahtlos starten.')],
        faq=[('Wann sollte die Bauendreinigung stattfinden?', 'Wenn alle Gewerke abgeschlossen sind und keine staubintensiven Arbeiten mehr anstehen, idealerweise wenige Tage vor Übergabe oder Eröffnung.'),
             ('Was kostet eine Bauendreinigung?', 'Der Preis richtet sich nach Fläche, Verschmutzungsgrad und Anzahl der Fenster. Nach der Besichtigung erhalten Sie einen Festpreis.'),
             ('Entfernen Sie auch Bauschutt?', 'Kleinteilige Reste nehmen wir mit. Größere Mengen Bauschutt gehören in einen Container, den der Bauherr oder ein Entsorger stellt.'),
             ('Arbeiten Sie auch am Wochenende?', 'Wenn der Termin es erfordert, ja. Das stimmen wir bei der Planung ab.')],
        verwandt=['unterhaltsreinigung', 'glas-und-fensterreinigung', 'entruempelung']),
    'winterdienst': dict(
        h1='Winterdienst für Gewerbe und Wohnanlagen',
        umfang=['Gehwege vor dem Grundstück räumen', 'Zugänge und Eingangsbereiche', 'Zufahrten und Parkflächen nach Vereinbarung', 'Streuen bei Glätte',
                'Einsätze nach den Vorgaben der Stadt', 'Kontrolle bei Frost und Schneefall', 'Dokumentation jedes Einsatzes', 'Übernahme der Räum- und Streupflicht'],
        fuer=['Unternehmen mit Kunden- und Lieferverkehr', 'Arztpraxen mit Patientenzugang', 'Gastronomie mit Außenbereich', 'Hausverwaltungen und Eigentümer', 'Gewerbehöfe und Parkplätze'],
        vorteile=[('Haftung abgegeben', 'Die Räum- und Streupflicht geht vertraglich auf uns über.'),
                  ('Dokumentiert', 'Jeder Einsatz wird mit Datum und Uhrzeit festgehalten.'),
                  ('Planbare Kosten', 'Feste Monatspauschale von November bis März, egal wie oft es schneit.'),
                  ('Früh vor Ort', 'Geräumt ist, bevor Mitarbeiter, Patienten oder Gäste kommen.')],
        faq=[('Für welchen Zeitraum gilt der Winterdienst?', 'Vom 1. November bis 31. März. Abgerechnet wird als monatliche Pauschale in diesem Zeitraum.'),
             ('Übernehmen Sie die Verkehrssicherungspflicht?', 'Ja, die Räum- und Streupflicht übertragen Sie vertraglich auf uns. Wir dokumentieren jeden Einsatz.'),
             ('Wann wird geräumt?', 'Nach den Vorgaben Ihrer Stadt, in der Regel werktags ab 7 Uhr und am Wochenende ab 9 Uhr. Bei Bedarf auch früher.'),
             ('Was kostet der Winterdienst?', 'Das hängt von der Fläche und den Wegen ab. Nach einer Besichtigung erhalten Sie eine feste Monatspauschale.')],
        verwandt=['aussenanlagen', 'facility-management', 'unterhaltsreinigung']),
    'entruempelung': dict(
        h1='Entrümpelung von Gewerbe- und Nebenflächen',
        umfang=['Büro- und Praxisräume räumen', 'Lager, Keller und Nebenräume', 'Demontage von Möbeln und Einbauten', 'Trennung nach Wertstoffen',
                'Fachgerechte Entsorgung', 'Transport mit eigenem Fahrzeug', 'Besenreine Übergabe', 'Anschließende Reinigung auf Wunsch'],
        fuer=['Unternehmen bei Umzug oder Verkleinerung', 'Praxen bei Übergabe oder Umbau', 'Gastronomie bei Neueröffnung', 'Hausverwaltungen bei Mieterwechsel', 'Eigentümer von Gewerbeflächen'],
        vorteile=[('Festpreis', 'Sie kennen den Preis vorher, abgerechnet wird nicht nach Stunden.'),
                  ('Termingerecht', 'Wir räumen zu dem Termin, den Sie für die Übergabe brauchen.'),
                  ('Sauber übergeben', 'Besenrein, auf Wunsch mit Endreinigung durch dasselbe Team.'),
                  ('Fachgerecht entsorgt', 'Wir trennen und entsorgen über zugelassene Annahmestellen.')],
        faq=[('Wie schnell können Sie räumen?', 'In der Regel wenige Tage nach Ihrer Zusage. Große Flächen planen wir gemeinsam mit Ihnen.'),
             ('Was kostet eine Entrümpelung?', 'Das hängt von Menge, Zugänglichkeit und Entsorgungsart ab. Sie erhalten nach der Besichtigung einen Festpreis.'),
             ('Muss ich vor Ort sein?', 'Nur bei der Besichtigung und zur Schlüsselübergabe. Die Räumung selbst erledigen wir ohne Sie.'),
             ('Reinigen Sie nach der Räumung?', 'Auf Wunsch ja. Dann übergeben wir die Fläche nicht nur besenrein, sondern gereinigt.')],
        verwandt=['bauendreinigung', 'unterhaltsreinigung', 'facility-management']),
    'aussenanlagen': dict(
        h1='Pflege der Außenanlagen für Gewerbeobjekte',
        umfang=['Rasen mähen und Kanten schneiden', 'Hecken- und Strauchschnitt', 'Unkraut auf Wegen, Pflaster und Beeten', 'Laub entfernen im Herbst',
                'Parkplätze und Zufahrten sauber halten', 'Müllplätze und Containerstellflächen', 'Grünschnitt abfahren und entsorgen', 'Kombinierbar mit Winterdienst'],
        fuer=['Firmengelände und Bürogebäude', 'Arztpraxen und Ärztehäuser', 'Gastronomie mit Außenbereich', 'Gewerbehöfe und Parkplätze', 'Hausverwaltungen und Eigentümer'],
        vorteile=[('Fester Plan', 'Feste Abstände in der Vegetationszeit, ohne dass Sie nachfragen müssen.'),
                  ('Ganzjährig versorgt', 'Zusammen mit dem Winterdienst ist die Außenanlage das ganze Jahr betreut.'),
                  ('Erster Eindruck', 'Gepflegte Zugänge und Parkplätze wirken auf Kunden und Besucher.'),
                  ('Inklusive Entsorgung', 'Laub und Schnittgut fahren wir ab.')],
        faq=[('Wie oft kommen Sie in der Saison?', 'In der Vegetationszeit von März bis Oktober meist alle zwei Wochen, im Herbst zusätzlich für das Laub. Der Rhythmus richtet sich nach Ihrer Anlage.'),
             ('Ist die Entsorgung enthalten?', 'Ja, Grünschnitt und Laub entsorgen wir. Das ist im Angebot enthalten.'),
             ('Schneiden Sie auch große Hecken?', 'Ja, Hecken- und Strauchschnitt gehört dazu. Baumfällungen übernehmen wir nicht, die vermitteln wir an Fachbetriebe.'),
             ('Wie wird abgerechnet?', 'Als feste Pauschale für die Saison oder pro Monat, je nach Vereinbarung.')],
        verwandt=['winterdienst', 'facility-management', 'treppenhausreinigung']),
}

ABLAUF_LEISTUNG = [
    ('Anfrage', 'per Telefon oder über das Formular auf dieser Seite.'),
    ('Kostenlose Besichtigung', 'vor Ort legen wir gemeinsam fest, welche Flächen wann dran sind.'),
    ('Festpreisangebot', 'mit Leistungsverzeichnis, ohne versteckte Positionen.'),
    ('Start', 'mit festem Team, festem Ansprechpartner und Kontrolle vor Ort.'),
]

# ---------- Startseite ----------
WARUM = [
    ('check', 'Verlässlich', 'Feste Termine, feste Teams und ein Ergebnis, das jede Woche gleich gut ist.'),
    ('user', 'Direkter Kontakt', 'Sie sprechen mit jemandem, der Ihr Objekt kennt und Entscheidungen treffen kann.'),
    ('euro', 'Fester Monatspreis', 'Nach der Besichtigung ein klares Angebot mit Leistungsverzeichnis und Pauschale.'),
    ('building', 'Alles aus einer Hand', 'Reinigung, Glas, Haustechnik, Außenanlagen und Winterdienst über einen Partner.'),
    ('eye', 'Kontrolle vor Ort', 'Wir prüfen selbst, zu Beginn sehr engmaschig, danach wöchentlich oder 14-tägig.'),
    ('pin', 'Aus Duisburg', 'Sitz in Duisburg, im Einsatz am Niederrhein, im Ruhrgebiet und in Düsseldorf.'),
]

ZIELGRUPPEN = [
    ('building', 'Büro und Verwaltung', 'Unterhaltsreinigung, Glasreinigung und Hausmeisterservice für Büros, Kanzleien und Verwaltungen, außerhalb Ihrer Arbeitszeiten.'),
    ('utensils', 'Gastronomie', 'Tägliche Reinigung von Gastraum, Theke und Sanitär im Takt Ihrer Öffnungszeiten, Bodenpflege auch maschinell.'),
    ('stethoscope', 'Arztpraxen', 'Reinigung von Empfang, Warte- und Behandlungsbereichen mit klarer Trennung der Bereiche und frischem Wischbezug für jeden Raum.'),
    ('hardhat', 'Bauträger und Verwaltungen', 'Bauendreinigung zur Übergabe sowie Treppenhaus, Außenanlagen und Winterdienst für Geschäfts- und Wohnhäuser.'),
]

PAKETE = [
    ('Büro komplett', 'Unterhaltsreinigung im festen Rhythmus, Glasreinigung im Quartal und im Winter der Räum- und Streudienst vor der Tür.'),
    ('Praxis', 'Tägliche Reinigung nach Praxisschluss, abgestimmt auf Ihren Hygieneplan, dazu Fenster und Glastrennwände im Turnus.'),
    ('Gastronomie', 'Reinigung nach Schließung oder vor Öffnung, maschinelle Bodenpflege und auf Wunsch Pflege des Außenbereichs.'),
    ('Neueröffnung', 'Bauendreinigung vor der Eröffnung und danach nahtlos die laufende Unterhaltsreinigung mit demselben Team.'),
]

# ---------- Über uns ----------
UEBER_UNS = dict(
    lead='Apollo Facility Management ist ein Dienstleister für Gebäudereinigung und Objektbetreuung mit Sitz in Duisburg, spezialisiert auf Büros, Gastronomie und Arztpraxen.',
    wer=['Wir reinigen und betreuen Gewerbeobjekte am Niederrhein, im Ruhrgebiet und in Düsseldorf. Im Mittelpunkt steht die laufende Unterhaltsreinigung, ergänzt um Glasreinigung, Haustechnik, Außenanlagen, Winterdienst und Sonderreinigungen.',
         'Hinter Apollo steht Erfahrung aus der Immobilienverwaltung und aus dem eigenen Reinigungsbetrieb. Wir kennen also beide Seiten: was Auftraggeber erwarten und was es braucht, damit ein Team diese Erwartungen jede Woche erfüllt.'],
    werte=[('Verlässlichkeit', 'Was vereinbart ist, wird erledigt, zum vereinbarten Zeitpunkt und ohne Nachfragen.'),
           ('Sorgfalt', 'Wir arbeiten nach schriftlichen Plänen und prüfen die Ergebnisse selbst vor Ort.'),
           ('Klarheit', 'Feste Preise, nachvollziehbare Leistungsverzeichnisse und ein direkter Draht zu uns.'),
           ('Vertrauen', 'Ihre Schlüssel, Räume und Daten behandeln wir mit der Sorgfalt, die Sie erwarten.')],
    arbeit=['Am Anfang steht immer ein Termin vor Ort, kostenlos und unverbindlich. Wir hören zu, sehen uns die Räume an und schlagen einen Plan vor, der zu Ihrem Betrieb passt.',
            'Danach erhalten Sie ein Leistungsverzeichnis mit festem Monatspreis. Nach Ihrer Zusage wird ein festes Team eingearbeitet, und wir kontrollieren die Arbeit von Anfang an selbst.'],
    region='Unser Sitz ist in Duisburg-Meiderich. Von hier aus sind wir schnell am Niederrhein, im westlichen Ruhrgebiet und in Düsseldorf.',
)

# ---------- Standort Duisburg ----------
DUISBURG = dict(
    lead='Unser Sitz in Duisburg-Meiderich. Von hier betreuen wir Objekte in allen Duisburger Stadtbezirken und darüber hinaus.',
    text=['Duisburg ist Logistik- und Industriestandort, Hafenstadt und Dienstleistungszentrum zugleich. Entsprechend vielfältig sind die Objekte: Büros am Innenhafen, Praxen in den Stadtteilen, Gastronomie in der Innenstadt und Gewerbeflächen im Norden und Westen.',
          'Aus Meiderich erreichen wir jeden Stadtbezirk in kurzer Zeit. Das bedeutet für Sie verlässliche Einsatzzeiten und schnelle Reaktion, wenn einmal etwas Besonderes anfällt.'],
    bezirke=['Innenstadt mit Altstadt, Dellviertel, Neudorf und Duissern', 'Meiderich, Beeck und Ruhrort', 'Hamborn mit Marxloh, Neumühl und Röttgersbach', 'Walsum und Vierlinden',
             'Homberg, Baerl und Rheinhausen', 'Duisburg-Süd mit Buchholz, Huckingen, Großenbaum und Wedau'],
    umland=['Düsseldorf', 'Essen', 'Oberhausen', 'Mülheim an der Ruhr', 'Bottrop', 'Gelsenkirchen', 'Moers', 'Kamp-Lintfort', 'Wesel', 'Kevelaer', 'Emmerich'],
    warum=['Kostenlose Besichtigung und Festpreisangebot', 'Fester Ansprechpartner und festes Team', 'Reinigung außerhalb Ihrer Öffnungszeiten', 'Reinigung, Haustechnik und Außenanlagen aus einer Hand', 'Regelmäßige Kontrolle vor Ort'],
    faq=[('Wo sitzen Sie in Duisburg?', 'Unsere Adresse ist Auf dem Damm 112, 47137 Duisburg. Telefonisch erreichen Sie uns unter 0203 79908304.'),
         ('Für welche Objekte sind Sie in Duisburg tätig?', 'Vor allem Büros und Verwaltungen, Arztpraxen und Gastronomiebetriebe, außerdem Geschäfts- und Wohnhäuser für Verwalter und Eigentümer.'),
         ('Sind Sie auch außerhalb von Duisburg tätig?', 'Ja. Wir betreuen Objekte am gesamten Niederrhein, im westlichen Ruhrgebiet und in Düsseldorf.')],
)
