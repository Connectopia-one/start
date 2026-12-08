"""
Techniek ✨ Spark, examenstijl reeks 2 (8 december 2026).

Kim vroeg om meer vragen in dezelfde stijl als reeks 1 (techniek_examenstijl.py):
het examen stelt nooit exact dezelfde vragen, wel gelijkaardige. Daarom dezelfde
onderwerpen als op het echte examen, maar met andere voorwerpen, schema's,
poorten, getallen, etiketten, scripts en teksten.

Tekeningen: techniek_tekeningen_2.py. Foto's en pictogrammen uit reeks 1 worden
hergebruikt (map techniek-spark-examenstijl).

Draaien: python3 inhoud/spark/bron/techniek_examenstijl_2.py
"""
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from geschiedenis_examenvormen import tabel, keuze, volgorde, koppel, sorteer, sleep, teken, casus, tel  # noqa: E402
import techniek_examenstijl as R1  # noqa: E402
from techniek_examenstijl import mk, mm, invul, Z, FOUT  # noqa: E402

UIT = os.path.join(HIER, "..", "techniek-examenstijl-2.json")
MAP2 = "/examenvormen/techniek-spark-examenstijl-2"
PUB2 = os.path.join(HIER, "..", "..", "..", "public", "examenvormen", "techniek-spark-examenstijl-2")


def beeld(naam, vraag):
    """Prent uit reeks 2, anders uit reeks 1 (met bronvermelding)."""
    if "casus" in vraag:
        for w in vraag["vragen"]:
            beeld(naam, w)
        return vraag
    if os.path.exists(os.path.join(PUB2, naam + ".svg")):
        vraag["afbeelding_url"] = f"{MAP2}/{naam}.svg"
        return vraag
    return R1.beeldbij(naam, vraag)


def klik(vraag, prent, zones, uitleg):
    return beeld(prent, {"type": "hotspot", "vraag": vraag, "zones": zones, "uitleg": uitleg})


TT = R1.TT
QK = R1.QK
bits = R1.bits
TT2 = ["A = 0, B = 0", "A = 0, B = 1", "A = 1, B = 0", "A = 1, B = 1"]
H = {}
R2 = "Examenstijl reeks 2 — "

# ===========================================================================
H[R2 + "Pictogrammen en veilig werken"] = [
    beeld("ghs-bijtend", mk(
        "Op een fles staat dit pictogram. Welk product zit er waarschijnlijk in?",
        "ontkalker voor de waterkoker",
        ["afwasmiddel met citroengeur", "zonnebloemolie", "kraantjeswater"],
        "Een ontkalker is een sterk zuur: het lost kalk op en tast ook huid en ogen aan. Daarom het pictogram bijtend (corrosief).",
    )),
    beeld("ghs-bijtend", tabel(
        "Je hebt ontstopper (bijtend) op je hand gemorst. Wat doe je?",
        [("Je spoelt je hand meteen lang met veel koud water.", True), ("Je veegt het af aan je kleren en werkt verder.", False),
         ("Je verwittigt de leerkracht of een volwassene.", True), ("Je smeert er zalf op zonder eerst te spoelen.", False)],
        "Bij een bijtende stof eerst minstens 15 minuten spoelen met water, daarna hulp vragen. Kleren met de stof erop doe je uit.",
    )),
    beeld("ghs-negen-A-tot-I", mk(
        "Welk pictogram staat op een spuitbus haarlak? De bus staat onder druk en het drijfgas brandt.",
        "A en G: ontvlambaar en gassen onder druk",
        ["B en C: bijtend en giftig", "H: explosief", "D: gevaarlijk voor het milieu"],
        "Een spuitbus bevat gas onder druk (gasfles) en het drijfgas is brandbaar (vlam). Daarom nooit in de zon of in een vuur leggen.",
    )),
    beeld("ghs-negen-A-tot-I", koppel(
        "Welk pictogram hoort bij welke stof?",
        [["H", "vuurwerk"], ["C", "rattengif"], ["E", "afwasmiddel dat de ogen irriteert"], ["D", "olie die vissen doodt"], ["F", "stof die op lange termijn kanker kan veroorzaken"]],
        ["brandalcohol", "zuurstoffles die brand bevordert"],
        "Ontploffende bom: explosief. Doodshoofd: giftig. Uitroepteken: irriterend of schadelijk. Dode vis en boom: milieu. Silhouet met ster: gevaar voor de gezondheid op lange termijn.",
    )),
    beeld("ghs-negen-A-tot-I", mk(
        FOUT,
        "Een rode ruit betekent dat je het product gerust in de gootsteen mag gieten.",
        ["De GHS-pictogrammen zijn een rode ruit met een zwarte tekening op een witte achtergrond.",
         "Een product kan meerdere gevarenpictogrammen hebben.",
         "GHS-pictogrammen zijn over de hele wereld dezelfde, zodat iedereen ze begrijpt."],
        "Producten met een gevarenpictogram breng je naar het containerpark (klein gevaarlijk afval), nooit in de gootsteen.",
    )),
    beeld("pbm-A-tot-I", mk(
        "Je gaat in de technieklas met de decoupeerzaag een plank zagen. Welke persoonlijke beschermingsmiddelen draag je zeker?",
        "een veiligheidsbril en gehoorbescherming",
        ["een veiligheidsharnas", "een reddingsvest", "een mondmasker tegen gassen en een helm"],
        "Bij zagen vliegen splinters en stof rond (bril) en maakt de machine veel lawaai (oorkappen). Lange haren bind je samen.",
    )),
    beeld("pbm-A-tot-I", tabel(
        "Wat is juist over gebodsborden (blauwe cirkels)?",
        [("Een blauwe cirkel betekent: dit moet je doen.", True), ("Een blauwe cirkel met een bril betekent: veiligheidsbril verplicht.", True),
         ("Een blauwe cirkel is een waarschuwing voor gevaar.", False), ("Je mag een gebodsbord negeren als je maar even werkt.", False)],
        "Blauw rond = gebod (verplicht). Geel driehoekig = waarschuwing. Rood rond met streep = verbod. Groen = redding of nooduitgang.",
    )),
    sorteer(
        "Is het een gebod, een verbod of een waarschuwing?",
        ["Gebod", "Verbod", "Waarschuwing"],
        [["blauwe cirkel met handschoenen", "Gebod"], ["gele driehoek met bliksemschicht", "Waarschuwing"],
         ["rode cirkel met een doorstreepte sigaret", "Verbod"], ["blauwe cirkel met oorkappen", "Gebod"],
         ["gele driehoek met een vlam", "Waarschuwing"], ["rode cirkel met een doorstreepte gsm", "Verbod"]],
        "De vorm en de kleur zeggen al wat het bord wil: blauw rond moet, rood rond mag niet, geel driehoekig let op.",
    ),
    beeld("elektriciteit-A-tot-D", mk(
        "Een strijkijzer heeft een kunststof behuizing en het symbool C (vierkant in een vierkant). Wat betekent dat?",
        "Het toestel heeft dubbele isolatie en heeft geen aarding nodig.",
        ["Het toestel mag niet in een stopcontact.", "Het toestel moet altijd geaard worden.", "Het toestel werkt op batterijen."],
        "Bij dubbele isolatie kan de buitenkant nooit onder spanning komen, ook niet als binnenin een draad loskomt. Daarom heeft de stekker geen aardingspen nodig.",
    )),
    beeld("verpakking-A-tot-H", koppel(
        "Wat betekent het pictogram op de verpakking?",
        [["A", "de producent betaalt mee voor de inzameling en recyclage (groene punt)"], ["B", "de verpakking is recycleerbaar"],
         ["F", "de verpakking mag in de microgolfoven"], ["G", "het product mag in de diepvries"]],
        ["het product is biologisch"],
        "Let op: de groene punt betekent niet dat de verpakking recycleerbaar is, maar dat de producent bijdraagt aan het inzamelsysteem.",
    )),
    beeld("verpakking-A-tot-H", mk(
        "Op een bakje staat het pictogram met een glas en een vork (E). Wat betekent dat?",
        "Het bakje is geschikt om voedsel in te bewaren (voedselveilig).",
        ["Het bakje is van glas.", "Het bakje moet bij het glas.", "Je mag er niet uit drinken."],
        "Het glas-en-vorksymbool betekent: geschikt voor contact met voedingsmiddelen. Het materiaal geeft geen schadelijke stoffen af aan het eten.",
    )),
    keuze(
        "Een product met het pictogram 'gevaarlijk voor het milieu' breng je naar het [[*containerpark|restafval|pmd]]. Een lege fles bleekwater breng je naar het [[*containerpark|glas|papier en karton]], want er blijven restjes in zitten.",
        "Verpakkingen met gevaarlijke resten zijn klein gevaarlijk afval (KGA). Die horen niet in het gewone afval of de pmd-zak.",
    ),
]

# ===========================================================================
H[R2 + "Energie, stroomkringen en schakelingen"] = [
    sleep(
        "Een fietsdynamo draait tegen het wiel. Hij zet [[bewegingsenergie]] om in [[elektrische energie]]. Het fietslampje zet die om in [[stralingsenergie]] (licht). Het lampje wordt ook een beetje warm: dat is niet-nuttige [[warmte]].",
        ["chemische energie", "kernenergie", "potentiële energie"],
        "Dynamo: beweging wordt elektriciteit. Lamp: elektriciteit wordt licht (nuttig) en warmte (verlies).",
    ),
    koppel(
        "Welke energieomzetting hoort bij welk toestel?",
        [["zonnepaneel", "stralingsenergie wordt elektrische energie"], ["broodrooster", "elektrische energie wordt warmte"],
         ["batterij in een zaklamp", "chemische energie wordt elektrische energie"], ["elektrische step", "elektrische energie wordt bewegingsenergie"],
         ["luidspreker", "elektrische energie wordt geluidsenergie"]],
        ["warmte wordt chemische energie"],
        "Kijk wat het toestel moet doen: dat is de nuttige energie die eruit komt.",
    ),
    tabel(
        "Een ledlamp geeft voor dezelfde hoeveelheid licht veel minder warmte dan een gloeilamp. Wat is juist?",
        [("Een ledlamp heeft een hoger rendement dan een gloeilamp.", True), ("Bij een ledlamp gaat minder energie verloren als warmte.", True),
         ("Een gloeilamp zet het meeste van de elektrische energie om in licht.", False), ("Een ledlamp verbruikt meer energie voor hetzelfde licht.", False)],
        "Rendement = hoeveel van de energie nuttig wordt. Een gloeilamp maakt vooral warmte (ongeveer 95 %), een ledlamp veel meer licht.",
    ),
    beeld("grafiek-energieverbruik", casus(
        "Bekijk de grafiek. Een gezin verbruikt per jaar 20 000 kWh energie (aardgas en elektriciteit samen).",
        [
            mk("Waaraan gebruikt dit gezin de meeste energie?", "verwarming", ["toestellen", "warm water", "verlichting"],
               "De hoogste staaf: verwarming, 52 %. Meer dan de helft van de energie gaat naar het verwarmen van de woning."),
            invul("Hoeveel kWh gaat naar warm water? Typ enkel het getal.", ["3600", "3 600"],
                  "18 % van 20 000 kWh = 0,18 · 20 000 = 3600 kWh."),
            tabel("Wat kun je afleiden uit de grafiek?",
                  [("Verlichting is maar een klein deel van het verbruik.", "Kun je afleiden"),
                   ("Verwarming en warm water samen zijn 70 % van het verbruik.", "Kun je afleiden"),
                   ("Dit gezin heeft ledlampen.", "Kun je niet afleiden"),
                   ("Het gezin verbruikt in de winter meer dan in de zomer.", "Kun je niet afleiden")],
                  "52 + 18 = 70 %. Welke lampen het gezin heeft of hoe het verbruik verandert per seizoen, staat niet in de grafiek.",
                  kolommen=["Kun je afleiden", "Kun je niet afleiden"]),
            mk("Met welke maatregel bespaart dit gezin volgens de grafiek het meest?",
               "het dak en de muren beter isoleren", ["alle lampen vervangen door ledlampen", "minder koken", "de gsm 's nachts niet opladen"],
               "Wie het grootste deel van het verbruik verkleint, bespaart het meest. Isolatie werkt op de verwarming (52 %)."),
        ],
    )),
    beeld("schema-serie-drie-lampen", tabel(
        "Drie gelijke lampjes staan in serie op een batterij van 9 V. Wat is juist?",
        [("Door elk lampje gaat even veel stroom.", True), ("Over elk lampje staat 3 V.", True),
         ("Draai je L2 los, dan blijven L1 en L3 branden.", False), ("Schakelaar S zet alle drie de lampjes tegelijk aan en uit.", True)],
        "In serie: één weg voor de stroom, dus overal dezelfde stroomsterkte. De spanning verdeelt zich: 9 V : 3 = 3 V per lampje. Valt één lampje weg, dan is de kring open.",
    )),
    beeld("schema-serie-drie-lampen", mk(
        "Je zet een vierde gelijk lampje in serie in deze kring. Wat gebeurt er met de andere lampjes?",
        "Ze branden zwakker.",
        ["Ze branden feller.", "Ze branden even fel.", "Ze gaan alle drie uit."],
        "De 9 V moet nu over vier lampjes verdeeld worden en de stroom wordt kleiner. Daarom branden alle lampjes zwakker.",
    )),
    klik(
        "Je wil enkel de stroom door lamp L3 meten. Klik op een plaats waar je de ampèremeter zet.",
        "schema-parallel-drie-lampen-KLMN",
        [Z(565, 35, 50, 50, 760, 380, 0), Z(655, 260, 50, 50, 760, 380, 0)],
        "N ligt in de tak van L3. Ook in M gaat alleen de stroom van L3, want de takken van L1 en L2 zijn daar al afgesplitst. In K meet je de totale stroom, in L de stroom van L2.",
    ),
    klik(
        "Klik op de plaats waar je de totale stroom van de drie lampjes samen meet.",
        "schema-parallel-drie-lampen-KLMN",
        [Z(165, 35, 50, 50, 760, 380, 0)],
        "K ligt tussen de batterij en de eerste splitsing: daar gaat de stroom van alle lampjes samen door.",
    ),
    beeld("schema-twee-schakelaars", tabel(
        "Bekijk het schema. Welke lampjes branden?",
        [("S1 open, S2 open", "Geen lampje"), ("S1 gesloten, S2 open", "Enkel L1"), ("S1 gesloten, S2 gesloten", "L1 en L2"), ("S1 open, S2 gesloten", "Geen lampje")],
        "S1 staat in de hoofdleiding: is S1 open, dan brandt niets. S2 staat enkel in de tak van L2: die schakelt alleen L2.",
        kolommen=["Geen lampje", "Enkel L1", "Enkel L2", "L1 en L2"],
    )),
    beeld("voltmeter-drie-schemas", mk(
        "Je wil de spanning over het lampje meten. In welk schema staat de voltmeter goed?",
        "B: de voltmeter staat parallel met het lampje.",
        ["A: de voltmeter staat in serie in de bovenste draad.", "C: de voltmeter staat in serie in de onderste draad.", "In alle drie de schema's."],
        "Een voltmeter meet het spanningsverschil tussen twee punten en zet je dus parallel over het onderdeel. Een ampèremeter zet je in serie.",
    )),
    beeld("multimeter-volt", mk(
        "Lees de multimeter af. Wat meet hij?",
        "een spanning van 4,48 V",
        ["een stroomsterkte van 4,48 A", "een weerstand van 4,48 Ω", "een spanning van 448 V"],
        "De draaiknop staat op V= (gelijkspanning) en op het scherm staat 4.48 met V erbij. Dat past bij een batterij van 4,5 V.",
    )),
    beeld("schema-componenten-PQRSTU", koppel(
        "Welk onderdeel staat bij welke letter?",
        [["P", "batterij"], ["Q", "schakelaar"], ["R", "weerstand"], ["S", "LED"], ["T", "zoemer"], ["U", "ampèremeter"]],
        ["voltmeter", "lampje"],
        "Lange en korte streep: batterij. Onderbroken lijn met een scharnier: schakelaar. Rechthoekje: weerstand. Driehoek met streep en pijltjes: LED. Halve cirkel: zoemer. A in een cirkel: ampèremeter.",
    )),
    beeld("schema-componenten-PQRSTU", mk(
        "Waarom staat er een weerstand R in serie met de LED?",
        "Om de stroom te beperken, zodat de LED niet stukgaat.",
        ["Om de LED feller te laten branden.", "Om de batterij op te laden.", "Om de zoemer luider te maken."],
        "Een LED verdraagt maar een kleine stroom. De weerstand remt de stroom af. Een LED laat bovendien maar in één richting stroom door.",
    )),
    koppel(
        "Wat gebeurt er in deze situatie?",
        [["Je steekt een waterkoker, een strijkijzer en een verwarming in één verdeelstekker.", "overbelasting: de automatische zekering springt af"],
         ["Twee blote draden van een kapot snoer raken elkaar.", "kortsluiting: de automatische zekering springt af"],
         ["Je raakt een kapot toestel aan en er loopt stroom via je lichaam naar de grond.", "lekstroom: de verliesstroomschakelaar springt af"]],
        ["de batterij wordt opgeladen"],
        "Bij overbelasting en kortsluiting wordt de stroom te groot: de automatische zekering beschermt de leidingen. Bij lekstroom beschermt de verliesstroomschakelaar jou.",
    ),
    mk(
        "Wat doe je eerst als de automatische zekering van de keuken is afgesprongen?",
        "Je haalt een paar toestellen uit het stopcontact en zet de zekering daarna weer op.",
        ["Je zet de zekering meteen terug op en laat alles ingeplugd.", "Je vervangt de zekering door een dikkere draad.", "Je belt de brandweer."],
        "De zekering sprong af omdat de stroom te groot was. Eerst de oorzaak wegnemen, anders springt ze meteen opnieuw. Springt ze steeds af, dan roep je een elektricien.",
    ),
    teken(
        "Teken het schema: een batterij, een lampje en een zoemer in serie, met één schakelaar. Zet er een voltmeter bij die de spanning over het lampje meet.",
        "Batterij, schakelaar, lampje en zoemer staan na elkaar in één kring. De voltmeter staat parallel over het lampje: één draad vóór en één draad na het lampje.",
    ),
]

# ===========================================================================
H[R2 + "Logische poorten, sensoren en IPO"] = [
    beeld("poorten-A-EN-B-EN-C", tabel(
        "Vul de waarheidstabel in voor deze schakeling: (A EN B) EN C.",
        [(r, "Q = 1" if all(bits(r)) else "Q = 0") for r in TT],
        "Twee EN-poorten na elkaar: Q is enkel 1 als A, B en C alle drie 1 zijn. In alle andere gevallen is Q = 0.",
        kolommen=QK,
    )),
    beeld("poorten-A-OF-B-EN-NIET-C", tabel(
        "Vul de waarheidstabel in voor deze schakeling: (A OF B) EN (NIET C).",
        [(r, "Q = 1" if (bits(r)[0] or bits(r)[1]) and not bits(r)[2] else "Q = 0") for r in TT],
        "De NIET-poort keert C om. Q is dus 1 als minstens één van A en B 1 is én C = 0.",
        kolommen=QK,
    )),
    beeld("poorten-NIET-A-EN-B", tabel(
        "Vul de waarheidstabel in voor deze schakeling: NIET (A EN B).",
        [("A = 0, B = 0", "Q = 1"), ("A = 0, B = 1", "Q = 1"), ("A = 1, B = 0", "Q = 1"), ("A = 1, B = 1", "Q = 0")],
        "Eerst de EN-poort (0 0 0 1), daarna keert de NIET-poort alles om: 1 1 1 0.",
        kolommen=QK,
    )),
    beeld("poorten-A-EN-B-EN-C", casus(
        "Een wasmachine (Q) start enkel als de deur dicht is (A), er water is (B) en iemand op de startknop drukt (C). Dicht, water en gedrukt = 1.",
        [
            mk("Welke schakeling past bij deze wasmachine?", "(A EN B) EN C", ["(A OF B) OF C", "(A OF B) EN C", "NIET (A EN B EN C)"],
               "Alle drie de voorwaarden moeten tegelijk voldaan zijn: dat is een EN-schakeling."),
            mk("De deur is dicht en er is water, maar niemand drukt op de knop. Wat is Q?", "Q = 0: de wasmachine start niet",
               ["Q = 1: de wasmachine start"], "C = 0, dus de laatste EN-poort geeft 0."),
            mk("Waarom is dit een veilige schakeling?", "De machine kan niet starten als de deur open is.",
               ["De machine start sneller.", "De machine verbruikt minder water.", "De machine start ook zonder water."],
               "Met A in de EN-schakeling kan het water er nooit uitlopen en kan niemand in de draaiende trommel grijpen."),
        ],
    )),
    beeld("poorten-A-OF-B-EN-NIET-C", casus(
        "Een ventilator in de badkamer (Q) gaat aan als het licht aan is (A) of als het vochtig is (B), maar niet als het raam open staat (C). Aan, vochtig en open = 1.",
        [
            mk("Het licht is uit, het is vochtig en het raam is dicht. Draait de ventilator?", "ja, Q = 1",
               ["nee, Q = 0"], "A = 0, B = 1, C = 0. A OF B = 1, NIET C = 1, dus Q = 1 EN 1 = 1."),
            mk("Het licht is aan en het raam staat open. Draait de ventilator?", "nee, Q = 0",
               ["ja, Q = 1"], "C = 1, dus NIET C = 0. Een EN-poort met een 0 geeft altijd 0."),
        ],
    )),
    mk(
        "Gegeven deze waarheidstabel: 0 0 → 0, 0 1 → 1, 1 0 → 1, 1 1 → 1. Welke poort is het?",
        "een OF-poort",
        ["een EN-poort", "een NIET-poort", "NIET (A EN B)"],
        "De uitgang is 1 zodra minstens één ingang 1 is: dat is een OF-poort.",
    ),
    mk(
        "Een trapverlichting gaat aan met een knop beneden OF een knop boven. Welke poort hoort daarbij?",
        "een OF-poort",
        ["een EN-poort", "een NIET-poort", "geen poort, enkel een lamp"],
        "Eén van beide knoppen is genoeg: dat is OF. Bij EN zou je beide knoppen tegelijk moeten indrukken.",
    ),
    sorteer(
        "Is het invoer, verwerking of uitvoer bij een slimme thermostaat?",
        ["Invoer", "Verwerking", "Uitvoer"],
        [["temperatuursensor", "Invoer"], ["aanraakscherm waarop je 20 °C instelt", "Invoer"], ["chip die vergelijkt: is het kouder dan 20 °C?", "Verwerking"],
         ["signaal naar de cv-ketel om te starten", "Uitvoer"], ["scherm dat de temperatuur toont", "Uitvoer"]],
        "Let op: een aanraakscherm is invoer als je erop drukt en uitvoer als het iets toont.",
    ),
    koppel(
        "Welke sensor gebruik je?",
        [["Een deur gaat vanzelf open als er iemand voor staat.", "bewegingssensor"], ["Een plantenbak geeft water als de grond droog is.", "vochtsensor"],
         ["De verwarming springt aan als het kouder is dan 19 °C.", "temperatuursensor"], ["Een straatlamp gaat aan als het donker wordt.", "lichtsensor"],
         ["Een babyfoon verwittigt als de baby huilt.", "geluidssensor (microfoon)"]],
        ["drukknop"],
        "Een sensor zet iets uit de omgeving (licht, warmte, vocht, beweging, geluid) om in een signaal dat verwerkt kan worden.",
    ),
    beeld("flowchart-straatlamp-fout", mk(
        "Dit stroomdiagram moet een straatlamp aansturen, maar de lamp brandt overdag en is 's nachts uit. Wat is de fout?",
        "'lamp AAN' en 'lamp UIT' zijn omgewisseld: bij 'ja' (donker) moet de lamp AAN.",
        ["De lichtsensor moet een temperatuursensor zijn.", "De vraag moet zijn: 'is het warm?'", "Er ontbreekt een eindpunt, daarom werkt het niet."],
        "Bij 'is het donker? ja' hoort 'lamp AAN'. De lus terug naar 'lees de lichtsensor' is wel goed: de lamp moet blijven controleren.",
    )),
    beeld("flowchart-straatlamp-fout", koppel(
        "Welk deel van het IPO-model is het in dit stroomdiagram?",
        [["lees de lichtsensor", "invoer"], ["is het donker?", "verwerking"], ["lamp AAN of lamp UIT", "uitvoer"]],
        ["opslag"],
        "De sensor brengt informatie binnen, de ruit (keuze) verwerkt, de lamp voert iets uit.",
    )),
    mm(
        "Welke toestellen zijn uitvoer (output) bij een computer?",
        ["printer", "beeldscherm", "luidspreker"],
        ["muis", "webcam", "toetsenbord"],
        "Uitvoer geeft informatie naar buiten: afdrukken, tonen, geluid maken. Muis, webcam en toetsenbord brengen informatie binnen.",
    ),
]

# ===========================================================================
H[R2 + "Werktekening, aanzichten en functiedriehoek"] = [
    beeld("werktekening-onderzetter", invul(
        "Hoe breed is de onderzetter in het echt, in centimeter? Typ enkel het getal.",
        ["10"],
        "Op de werktekening staat 100, en maten op een werktekening zijn in mm: 100 mm = 10 cm. De schaal verandert de maat die erbij staat niet.",
    )),
    beeld("werktekening-onderzetter", keuze(
        "De tekening staat op schaal 1:2. De onderzetter is op papier dus [[*50 mm|100 mm|200 mm]] breed. De lijn met lange en korte streepjes door het midden van het gat is een [[*hartlijn (symmetrieas)|maatlijn|zichtbare rand]]. Het teken Ø betekent [[*diameter|straal|omtrek]].",
        "Schaal 1:2: twee keer kleiner, dus 100 : 2 = 50 mm. Een streep-stippellijn duidt het midden of de as aan. Ø 40 betekent een diameter van 40 mm.",
    )),
    beeld("werktekening-onderzetter", invul(
        "Bereken de omtrek van de vierkante onderzetter in millimeter. Typ enkel het getal.",
        ["400"],
        "Omtrek vierkant: P = 4 · z = 4 · 100 = 400 mm.",
    )),
    beeld("werktekening-onderzetter", invul(
        "Bereken de omtrek van het ronde gat in millimeter, met π = 3,14. Typ het getal met een komma.",
        ["125,6", "125.6", "125,60"],
        "P = π · d = 3,14 · 40 = 125,6 mm. (Of 2 · π · r = 2 · 3,14 · 20.)",
    )),
    invul(
        "Een rechthoekige fotokader is 30 cm lang en 20 cm breed. Je wil er een lijst rond kleven. Hoeveel cm lijst heb je nodig? Typ enkel het getal.",
        ["100"],
        "Omtrek rechthoek = 2 · (l + b) = 2 · (30 + 20) = 100 cm.",
    ),
    beeld("aanzichten-figuur-3-keuze", mk(
        "Welke tekening is het linkerzijaanzicht (LZA) van het voorwerp?",
        "D",
        ["A", "B", "C"],
        "Bij het LZA kijk je van links naar het voorwerp. Achteraan is het drie blokjes hoog, vooraan twee. In de Europese projectie staat het LZA rechts van het VA, met de voorkant rechts.",
    )),
    beeld("aanzichten-figuur-3-keuze", koppel(
        "Welke tekening is welk aanzicht?",
        [["A", "bovenaanzicht (BA)"], ["C", "vooraanzicht (VA)"], ["D", "linkerzijaanzicht (LZA)"]],
        ["rechterzijaanzicht"],
        "VA: van voren, links 2 hoog, midden 1, rechts 3. BA: van boven zie je 3 bij 2 vakjes. B is het VA in spiegelbeeld: dat is geen aanzicht dat je hier tekent.",
    )),
    beeld("aanzichten-figuur-4-keuze", mk(
        "Welke tekening is het bovenaanzicht (BA) van het voorwerp?",
        "C",
        ["A", "B", "D"],
        "Van boven zie je een rechthoek van 2 bij 3 blokjes. De lijnen binnenin tonen waar de hoogte verandert.",
    )),
    teken(
        "Bekijk de tekening van het voorwerp. Teken het vooraanzicht (VA), het bovenaanzicht (BA) en het linkerzijaanzicht (LZA) op het rooster. Zet ze in de juiste plaats: BA onder het VA, LZA rechts van het VA.",
        "Verbetertekening: oefenplatform.connectopia.one/examenvormen/techniek-spark-examenstijl-2/aanzichten-figuur-4-oplossing.svg",
    ) | {"afbeelding_url": f"{MAP2}/aanzichten-figuur-4-voorwerp.svg"},
    beeld("ontvouwingen-ABCD", mk(
        "Welke uitslag (ontvouwing) kun je NIET plooien tot een kubus?",
        "C",
        ["A", "B", "D"],
        "Bij C komen bij het plooien twee vlakjes op dezelfde plaats en blijft één kant open. A (kruis), B (trap) en D zijn wel uitslagen van een kubus.",
    )),
    tabel(
        "Vul de functiedriehoek van een plantenbak voor op het balkon in. Waar hoort elke uitspraak?",
        [("planten laten groeien op het balkon", "Functie"), ("watervast hout of kunststof", "Materiaal"),
         ("een bak met gaatjes in de bodem", "Vorm"), ("zagen, schroeven en buitenbeits aanbrengen", "Bewerking")],
        "Functie: waarvoor dient het? Materiaal: waaruit? Vorm: hoe ziet het eruit? Bewerking: welke technieken gebruik je om het te maken?",
        kolommen=["Functie", "Materiaal", "Vorm", "Bewerking"],
    ),
    mk(
        "Een fietshelm moet je hoofd beschermen bij een val. Daarom is de binnenkant van piepschuim dat de klap opvangt. Wat bepaalt hier wat?",
        "De functie bepaalt het materiaal.",
        ["Het materiaal bepaalt de functie.", "De kleur bepaalt de vorm.", "De prijs bepaalt de functie."],
        "Wat het voorwerp moet doen (beschermen) bepaalt welk materiaal je kiest (schokdempend piepschuim) en welke vorm (rond, het hoofd volgend).",
    ),
    koppel(
        "Welke modelvoorstelling gebruik je?",
        [["Je wil snel je idee voor een vogelhuisje aan je groep tonen.", "schets"], ["De schrijnwerker moet het vogelhuisje precies op maat zagen.", "werktekening"],
         ["Je wil het huisje uit één stuk karton snijden en plooien.", "uitslag (ontvouwing)"], ["Je wil het huisje in 3D tonen met alle hoogtelijnen verticaal.", "isometrisch perspectief"]],
        ["foto"],
        "Elke voorstelling heeft een doel: idee uitleggen (schets), maken (werktekening met maten in mm), uitsnijden (uitslag), ruimtelijk tonen (isometrie).",
    ),
]

# ===========================================================================
H[R2 + "Materialen, krachten en overbrengingen"] = [
    sorteer(
        "Ferrometaal of non-ferrometaal?",
        ["Ferrometaal", "Non-ferrometaal"],
        [["gietijzeren pan", "Ferrometaal"], ["koperen buis", "Non-ferrometaal"], ["stalen nagel", "Ferrometaal"],
         ["aluminium blikje", "Non-ferrometaal"], ["zinken dakgoot", "Non-ferrometaal"], ["roestvrijstalen lepel", "Ferrometaal"]],
        "Ferrometalen bevatten ijzer: ijzer, gietijzer en staal (ook roestvrij staal). Koper, aluminium, zink, lood en tin zijn non-ferro.",
    ),
    mk(
        "In het containerpark scheiden ze blikjes. Stalen blikjes en aluminium blikjes komen op dezelfde band. Hoe halen ze de stalen blikjes eruit?",
        "met een grote magneet die de stalen blikjes aantrekt",
        ["met water: staal drijft", "met een lampje: staal geleidt", "met de hand, op kleur"],
        "Staal is een ferrometaal: een magneet trekt het aan. Aluminium niet. Beide metalen geleiden wel stroom.",
    ),
    tabel(
        "Een roestvrijstalen lepel wordt niet altijd aangetrokken door een magneet. Wat is juist?",
        [("Roestvrij staal bevat ijzer en is dus een ferrometaal.", True), ("Ferro komt van het Latijnse woord ferrum, ijzer.", True),
         ("Alle metalen worden aangetrokken door een magneet.", False), ("Koper is een ferrometaal omdat het een metaal is.", False)],
        "Ferro of non-ferro hangt af van het ijzer in het metaal. Sommige soorten roestvrij staal zijn (bijna) niet magnetisch, maar ze blijven ferro omdat ze ijzer bevatten.",
    ),
    mk(
        "Je maakt een houten tuinbank die heel het jaar buiten staat. Welke lijm en welke afwerking kies je?",
        "watervaste houtlijm (D3 of D4) en een lak of beits voor buiten",
        ["gewone houtlijm (D2) en waterverf", "papierlijm en schuurpapier", "secondelijm en geen afwerking"],
        "Buiten moet alles tegen regen kunnen: watervaste houtlijm en een beschermende laag (beits, lak, olie). Schuren alleen beschermt niet.",
    ),
    koppel(
        "Welke lijm kies je?",
        [["twee stukken hout voor een kast binnen", "gewone houtlijm (D2)"], ["een houten bloembak voor buiten", "watervaste houtlijm (D3)"],
         ["een tekening op karton", "papierlijm of lijmstift"], ["een rubberen zool op een schoen", "contactlijm"]],
        ["behangplaksel"],
        "Kies lijm volgens het materiaal en de plaats: binnen of buiten, vocht of niet, hout, papier of rubber.",
    ),
    beeld("tandwielen-12-36", casus(
        "Het kleine tandwiel (12 tanden) is de drijver. Het grote tandwiel (36 tanden) is de volger.",
        [
            keuze("Het grote tandwiel draait [[*trager|sneller|even snel]] dan het kleine, maar met [[*meer|minder|even veel]] kracht. Het draait in de [[*andere|zelfde]] richting.",
                  "Klein drijft groot aan: vertraging. Je wint kracht, je verliest snelheid. Twee tandwielen die in elkaar grijpen draaien in tegengestelde richting."),
            invul("Het kleine tandwiel draait 90 toeren per minuut. Hoeveel toeren per minuut draait het grote? Typ enkel het getal.", ["30"],
                  "36 : 12 = 3. Het grote tandwiel draait drie keer trager: 90 : 3 = 30 toeren per minuut."),
            mk("Je wisselt om: het grote tandwiel wordt de drijver. Wat gebeurt er?",
               "Het kleine tandwiel draait drie keer sneller, maar met minder kracht.",
               ["Het kleine tandwiel draait drie keer trager.", "Er verandert niets.", "Beide draaien in dezelfde richting."],
               "Groot drijft klein aan: versnelling. Zo werkt het bij een fiets in de hoogste versnelling: groot tandwiel vooraan, klein achteraan."),
        ],
    )),
    beeld("fietsketting-tandwielen", mk(
        "Je fietst een steile helling op. Welke versnelling kies je?",
        "klein tandwiel vooraan en groot tandwiel achteraan",
        ["groot tandwiel vooraan en klein tandwiel achteraan", "het maakt niet uit", "zo groot mogelijk vooraan en achteraan"],
        "Klein drijft groot aan: het achterwiel draait trager, maar je hebt meer kracht. Zo trap je makkelijker bergop.",
    )),
    beeld("riemoverbrenging-AB", mk(
        "Bij welke riemoverbrenging draaien de twee wielen in dezelfde richting?",
        "A: de open riem",
        ["B: de gekruiste riem", "bij allebei", "bij geen van beide"],
        "Een open riem: zelfde draairichting. Een gekruiste riem keert de draairichting om. Tandwielen die in elkaar grijpen keren ook om.",
    )),
    beeld("hefboom-wip", mk(
        "Je wil de zak van 40 kg optillen met zo weinig mogelijk kracht. Waar duw je op de plank?",
        "zo ver mogelijk van het steunpunt",
        ["zo dicht mogelijk bij het steunpunt", "precies boven het steunpunt", "dat maakt niet uit"],
        "Hoe langer de arm waarop je duwt, hoe minder kracht je nodig hebt. Daarom heeft een koevoet een lange steel.",
    )),
    koppel(
        "Welke kracht werkt er vooral?",
        [["de ketting van een schommel", "trekkracht"], ["de poten van een tafel", "drukkracht"], ["een springplank als je erop staat", "buigkracht"],
         ["een handdoek die je uitwringt", "torsie (wringen)"], ["een schaar die papier knipt", "afschuiving"]],
        ["magnetische kracht"],
        "Trekken: uitrekken. Drukken: samendrukken. Buigen: doorbuigen in het midden. Torsie: wringen. Afschuiving: twee krachten die langs elkaar heen werken.",
    ),
    beeld("mobilhome-trekt-auto", tabel(
        "Een mobilhome trekt een auto aan een stang. Wat is juist?",
        [("Bij het optrekken wordt de stang uitgerekt: trekkracht.", True), ("Bij het remmen duwt de auto tegen de stang: drukkracht.", True),
         ("Een ketting is even goed als een stang, ook bij het remmen.", False), ("Hoe zwaarder de auto, hoe groter de kracht op de stang.", True)],
        "Een ketting kan enkel trekken. Bij het remmen zou de auto tegen de mobilhome botsen. Een zwaardere last vraagt een grotere kracht.",
    )),
    beeld("schuifmaat", invul(
        "Met de schuifmaat meet je de diameter van een rond stokje: 8 mm. Hoe groot is de straal in mm? Typ enkel het getal.",
        ["4"],
        "De straal is de helft van de diameter: 8 : 2 = 4 mm.",
    )),
    mk(
        FOUT,
        "Kunststof is altijd het duurzaamste materiaal.",
        ["Hout is een hernieuwbare grondstof.", "Metalen kun je vaak opnieuw smelten en recycleren.", "Kunststoffen worden meestal gemaakt van aardolie."],
        "Kunststof gaat lang mee, maar wordt gemaakt uit aardolie en breekt in de natuur moeilijk af. Duurzaamheid hangt af van grondstof, levensduur en recyclage.",
    ),
]

# ===========================================================================
EB = (900, 640)
H[R2 + "Voeding, etiket en verpakking"] = [
    klik("Klik op de ingrediëntenlijst.", "etiket-drinkyoghurt", [Z(40, 118, 420, 128, *EB)],
         "De ingrediëntenlijst begint met 'Ingrediënten:'. Het ingrediënt met het grootste aandeel staat eerst."),
    klik("Klik op de gebruiksaanwijzing.", "etiket-drinkyoghurt", [Z(40, 282, 430, 50, *EB)],
         "'Gebruik: goed schudden voor gebruik' vertelt hoe je het product gebruikt."),
    klik("Klik op de houdbaarheidsdatum.", "etiket-drinkyoghurt", [Z(500, 322, 360, 60, *EB)],
         "Op dit etiket staat 'Te gebruiken tot: zie dop'. De datum zelf staat op de dop."),
    klik("Klik op de bewaarvoorschriften.", "etiket-drinkyoghurt", [Z(40, 362, 430, 50, *EB)],
         "Bewaren in de koelkast tussen 2 °C en 6 °C en na opening binnen 3 dagen opdrinken."),
    beeld("etiket-drinkyoghurt", mm(
        "Welke allergenen staan op dit etiket?",
        ["melk", "noten"],
        ["aardbeien", "suiker", "pectine"],
        "Allergenen staan in de ingrediëntenlijst in een opvallende letter, hier in HOOFDLETTERS: MELK en NOTEN ('kan sporen bevatten van').",
    )),
    beeld("etiket-drinkyoghurt", mk(
        "Waarom staat er 'te gebruiken tot' en niet 'ten minste houdbaar tot'?",
        "Drinkyoghurt bederft snel. Na die datum kan het gevaarlijk zijn om ervan te drinken.",
        ["Drinkyoghurt kan nooit bederven.", "Dat is enkel voor producten uit het buitenland.", "Na die datum smaakt het alleen wat minder."],
        "'Te gebruiken tot' staat op snel bederfelijke producten (melk, vlees, vis). 'Ten minste houdbaar tot' betekent dat het daarna nog veilig kan zijn, maar minder lekker.",
    )),
    beeld("etiket-drinkyoghurt", invul(
        "Hoeveel gram suiker zit er in de hele fles van 500 mL? Typ enkel het getal.",
        ["59", "59,0"],
        "Per 100 mL 11,8 g suikers. 500 mL is 5 keer zoveel: 5 · 11,8 = 59 g suiker, ongeveer 15 suikerklontjes.",
    )),
    beeld("etiket-drinkyoghurt", mk(
        "Welk micro-organisme zorgt ervoor dat melk yoghurt wordt?",
        "melkzuurbacteriën",
        ["gisten", "schimmels", "virussen"],
        "Melkzuurbacteriën zetten de melksuiker om in melkzuur. Daardoor wordt de melk dik en zuur. Dat is fermentatie, een vorm van biotechnologie.",
    )),
    keuze(
        "Bij het maken van zuurkool zetten [[*melkzuurbacteriën|gisten|schimmels]] de suikers uit de kool om in melkzuur. Je sluit de pot snel af, zodat er geen [[*zuurstof|stikstof|koolstofdioxide]] bij kan. Het melkzuur zorgt ervoor dat de zuurkool [[*langer houdbaar|zoeter|sneller bedorven]] is.",
        "Melkzuurbacteriën werken zonder zuurstof. Zuurstof zou schimmels en rotting kansen geven. Het zure milieu remt ziekteverwekkers af.",
    ),
    koppel(
        "Welk micro-organisme gebruik je?",
        [["brood laten rijzen", "gist"], ["yoghurt maken", "melkzuurbacteriën"], ["zuurkool maken", "melkzuurbacteriën"], ["blauwe kaas maken", "schimmel"]],
        ["virus"],
        "Gist maakt CO2 waardoor deeg rijst. Melkzuurbacteriën maken melkzuur. Bij blauwe kaas zorgt een schimmel voor de blauwe adertjes.",
    ),
    koppel(
        "Wat doet het FAVV?",
        [["Een inspecteur controleert de keuken van een restaurant.", "hygiëne controleren"], ["Een partij kip met salmonella wordt uit de winkel gehaald.", "producten terugroepen"],
         ["Er wordt nagekeken of de allergenen correct op het etiket staan.", "etiketten controleren"]],
        ["prijzen van voeding bepalen"],
        "Het FAVV (Federaal Agentschap voor de Veiligheid van de Voedselketen) bewaakt de veiligheid van ons voedsel van boer tot bord. Het bepaalt geen prijzen.",
    ),
    beeld("etiket-drinkyoghurt", mk(
        "Wat betekent het nummer 'BE 1234 EG' onderaan het etiket?",
        "Het is het erkenningsnummer van het bedrijf dat de yoghurt maakte: zo kan het FAVV het product opvolgen.",
        ["Het is de prijs.", "Het is het aantal calorieën.", "Het is de houdbaarheidsdatum."],
        "Bedrijven die dierlijke producten verwerken hebben een erkenning. Met dat nummer weet je waar het product vandaan komt (traceerbaarheid).",
    )),
    beeld("etiket-drinkyoghurt", keuze(
        "De fles is van [[*PET|glas|karton]] en hoort na gebruik in de [[*pmd-zak|glasbak|restafvalzak]]. Het teken ℮ naast 500 mL betekent dat de inhoud [[*volgens Europese regels gemeten is|biologisch is|in Europa gemaakt is]].",
        "PET en PP (de dop) zijn kunststoffen die je in de pmd-zak doet. Het ℮-teken is een Europees teken voor de gemiddelde inhoud.",
    )),
    beeld("brooddoos", casus(
        "Lena neemt elke schooldag boterhammen mee. Ze twijfelt tussen een plastic brooddoos (4 euro, gaat 3 jaar mee) en elke dag een nieuwe plastic broodzak.",
        [
            invul("Een schooljaar heeft ongeveer 180 schooldagen. Hoeveel broodzakken gebruikt Lena in 3 schooljaren? Typ enkel het getal.", ["540"],
                  "180 · 3 = 540 broodzakken, tegenover 1 brooddoos."),
            mk("Welke verpakking is het duurzaamst?", "de brooddoos, want je gebruikt ze heel vaak opnieuw",
               ["de broodzak, want die is dunner", "allebei even duurzaam", "de broodzak, want hij is gratis"],
               "Herbruikbaar wint van wegwerp: minder grondstoffen, minder afval. De brooddoos is ook ter plaatse af te wassen."),
        ],
    )),
    keuze(
        "Water meenemen: het duurzaamst is [[*een herbruikbare drinkfles|elke dag een nieuw plastic flesje]]. Koekjes: het duurzaamst is [[*één grote doos|elk koekje apart verpakt]]. Boodschappen: het duurzaamst is [[*een stevige herbruikbare tas|elke keer een nieuwe plastic zak]].",
        "Minder verpakking en hergebruik zijn duurzamer dan wegwerp en veel kleine verpakkingen.",
    ),
]

# ===========================================================================
H[R2 + "Scratch, algoritmen en STEM"] = [
    beeld("scratch-bewegen-ABCD", mk(
        "Met welk script staat de sprite op het einde op x: 200 y: 0?",
        "A",
        ["B", "C", "D"],
        "A: vier keer x + 50 = 200, y blijft 0. B gaat naar boven (y: 200), C naar links (x: -200), D schuin naar x: 100 y: 100.",
    )),
    beeld("scratch-bewegen-ABCD", koppel(
        "Waar staat de sprite op het einde van elk script?",
        [["B", "x: 0 y: 200"], ["C", "x: -200 y: 0"], ["D", "x: 100 y: 100"]],
        ["x: 200 y: 200"],
        "Tel per herhaling op. D herhaalt 2 keer: x + 50 + 50 = 100 en y + 50 + 50 = 100.",
    )),
    beeld("scratch-script-grootte-puntjes", invul(
        "De sprite moet eerst groter worden en daarna terug even groot als bij het begin. Welk getal moet er op de puntjes staan? Typ enkel het getal.",
        ["-25"],
        "Eerst 100 + 4 · 25 = 200 %. Om terug op 100 % te komen, moet je 4 keer 25 % kleiner maken: verander grootte met -25.",
    )),
    beeld("scratch-script-grootte-puntjes", mk(
        "Hoe groot is de sprite net na de eerste herhaling (voor 'wacht 1 sec.')?",
        "200 %",
        ["125 %", "100 %", "400 %"],
        "Start: maak grootte 100 %. Dan 4 keer +25: 100 + 100 = 200 %.",
    )),
    klik(
        "De sprite voert uit: ga naar x: 0 y: 0, verander x met 80, verander y met -120. Klik op de plaats waar de sprite op het einde staat.",
        "scratch-speelveld-VWXYZ",
        [Z(462, 432, 36, 36, 720, 540, 4)],
        "x = 0 + 80 = 80 (rechts), y = 0 − 120 = −120 (onder). Dat is punt Y.",
    ),
    beeld("scratch-speelveld-VWXYZ", koppel(
        "Welke coördinaten horen bij welk punt?",
        [["V", "x: 200 y: 0"], ["W", "x: 0 y: 120"], ["X", "x: -160 y: -40"], ["Z", "x: -40 y: 160"]],
        ["x: 120 y: 0"],
        "Eerst x (links negatief, rechts positief), dan y (onder negatief, boven positief).",
    )),
    beeld("scratch-speelveld-VWXYZ", mk(
        "De sprite staat op punt W. Met welk blok gaat hij naar punt V?",
        "ga naar x: 200 y: 0",
        ["ga naar x: 0 y: 200", "verander x met 200", "verander y met 120"],
        "V ligt op x: 200 y: 0. Met 'verander x met 200' blijft y op 120, dan kom je niet in V.",
    )),
    mk(
        "Je maakt een Scratch-spel waarin een bal over het scherm stuitert. Je tekent de bal als een eenvoudige cirkel en laat de wind en de luchtweerstand weg. Welk principe gebruik je?",
        "abstractie",
        ["decompositie", "debuggen", "patroonherkenning"],
        "Abstractie: je laat details weg die voor je probleem niet belangrijk zijn en houdt enkel over wat nodig is.",
    ),
    tabel(
        "Is het een voorbeeld van abstractie?",
        [("Een metrokaart toont enkel de lijnen en haltes, niet de straten en huizen.", "Abstractie"),
         ("Je splitst je spel op in: beweging, botsingen en punten.", "Geen abstractie"),
         ("In een recept staat 'kook pasta', zonder uit te leggen hoe je water kookt.", "Abstractie"),
         ("Je zoekt waarom je figuur blijft hangen en verbetert het script.", "Geen abstractie")],
        "Opsplitsen is decompositie, fouten zoeken is debuggen. Bij abstractie laat je bewust details weg.",
        kolommen=["Abstractie", "Geen abstractie"],
    ),
    volgorde(
        "Zet de blokken in de juiste volgorde zodat de sprite een gelijkzijdige driehoek tekent.",
        ["wanneer op groene vlag wordt geklikt", "pen neer", "herhaal 3 keer", "neem 100 stappen", "draai 120 graden"],
        "Een driehoek heeft 3 zijden. Na elke zijde draai je 360° : 3 = 120°. 'Pen neer' komt vóór je begint te bewegen.",
    ),
    koppel(
        "Bij welke letter van STEM hoort het?",
        [["Je ontwerpt en bouwt een brug uit ijslollystokjes.", "E (engineering)"], ["Je onderzoekt waarom ijzer roest.", "S (science)"],
         ["Je berekent hoeveel gewicht de brug kan dragen.", "M (mathematics)"], ["Je gebruikt een 3D-printer om een onderdeel te maken.", "T (technology)"]],
        [],
        "Engineering = ontwerpen en maken. Science = verklaren en onderzoeken. Mathematics = rekenen en meten. Technology = technische hulpmiddelen en systemen gebruiken.",
    ),
    casus(
        "Lees de tekst.\n\nWaterput op school (tekst geschreven voor deze oefening, verzonnen cijfers). Een school wil minder kraantjeswater gebruiken. De leerlingen meten een jaar lang hoeveel water de school verbruikt: 400 000 liter. 45 % daarvan gaat naar het doorspoelen van toiletten, 30 % naar de keuken en 25 % naar het schoonmaken. Ze stellen voor om regenwater van het dak op te vangen in een regenput. Een sensor meet hoe vol de put is. Is de put bijna leeg, dan schakelt een klep over op kraantjeswater.",
        [
            invul("Hoeveel liter water gaat naar het doorspoelen van de toiletten? Typ enkel het getal.", ["180000", "180 000", "180.000"],
                  "45 % van 400 000 = 0,45 · 400 000 = 180 000 liter."),
            tabel("Wat kun je afleiden uit de tekst?",
                  [("Het grootste deel van het water gaat naar de toiletten.", "Kun je afleiden"),
                   ("De keuken verbruikt meer dan het schoonmaken.", "Kun je afleiden"),
                   ("Volgend jaar regent het genoeg om de put te vullen.", "Kun je niet afleiden"),
                   ("De school betaalt 2 euro per 1000 liter.", "Kun je niet afleiden")],
                  "Enkel wat in de tekst staat, kun je afleiden. Over regen of prijzen zegt de tekst niets.",
                  kolommen=["Kun je afleiden", "Kun je niet afleiden"]),
            koppel("Welk deel van het IPO-model is het bij de regenput?",
                   [["de sensor die meet hoe vol de put is", "invoer"], ["de chip die beslist: bijna leeg?", "verwerking"], ["de klep die overschakelt", "uitvoer"]],
                   [], "Sensor meet, chip beslist, klep (actuator) voert uit."),
            sorteer("Bij welke STEM-discipline hoort het?", ["Science", "Technology", "Engineering", "Mathematics"],
                    [["de waterkringloop en regen begrijpen", "Science"], ["het verbruik in procent uitrekenen", "Mathematics"],
                     ["de regenput met klep ontwerpen en plaatsen", "Engineering"], ["een sensor en een elektrische klep gebruiken", "Technology"]],
                    "Bij een STEM-project werken alle disciplines samen aan één probleem."),
        ],
    ),
]


def ruim_op():
    nodig = {"aanzichten-figuur-4-oplossing.svg", "aanzichten-figuur-4-voorwerp.svg"}
    for v in H.values():
        for w in v:
            for x in (w["vragen"] if "casus" in w else [w]):
                if x.get("afbeelding_url", "").startswith(MAP2):
                    nodig.add(os.path.basename(x["afbeelding_url"]))
    for f in os.listdir(PUB2):
        if f not in nodig:
            os.remove(os.path.join(PUB2, f))
            print("weg:", f)


def main():
    ruim_op()
    hoofdstukken = [{"titel": t, "niveau": "spark", "vragen": v} for t, v in H.items()]
    with open(UIT, "w", encoding="utf-8") as f:
        json.dump({"hoofdstukken": hoofdstukken}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for t, v in H.items():
        print(f"{tel(v):3d}  {t}")
    print(f"{sum(tel(v) for v in H.values())} vragen -> {os.path.normpath(UIT)}")


if __name__ == "__main__":
    main()
