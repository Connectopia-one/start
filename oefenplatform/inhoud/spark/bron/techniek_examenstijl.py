"""
Techniek ✨ Spark: zeven nieuwe hoofdstukken in de stijl van het echte examen.

Een leerling legde in december 2026 het examen techniek 1A van de
Examencommissie af en onthield de vragen (lijst in de projectmap, kloofanalyse
techniek). Bijna alles staat letterlijk in de vakfiche techniek 1A 2027. Het
platform had al 34 hoofdstukken techniek, maar vooral kennisvragen zonder
beelden. Deze hoofdstukken oefenen wat op het examen echt gevraagd wordt:
pictogrammen herkennen, schema's lezen, waarheidstabellen invullen, aanzichten
kiezen en tekenen, een etiket lezen, Scratch-scripts vergelijken en een tekst
met percentages interpreteren.

Importeer met Bulk-import op /beheer/vakken bij Techniek (nieuwe hoofdstukken).
Tekeningen: techniek_tekeningen.py, foto's en pictogrammen: techniek_beelden.py.

Draaien: python3 inhoud/spark/bron/techniek_examenstijl.py
"""
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from geschiedenis_examenvormen import tabel, keuze, volgorde, koppel, sorteer, sleep, open_, teken, casus, tel  # noqa: E402

UIT = os.path.join(HIER, "..", "techniek-examenstijl.json")
MAP = "/examenvormen/techniek-spark-examenstijl"
PUB = os.path.join(HIER, "..", "..", "..", "public", "examenvormen", "techniek-spark-examenstijl")
FOUT = "Drie uitspraken zijn juist, één is fout. Welke uitspraak is FOUT?"


def mk(vraag, juist, fout, uitleg):
    return {"type": "meerkeuze", "vraag": vraag, "opties": [juist] + fout, "antwoord": 0, "uitleg": uitleg}


def mm(vraag, juist, fout, uitleg):
    """Meerkeuze met meerdere juiste antwoorden."""
    return {"type": "meerkeuze", "vraag": vraag + " (meerdere antwoorden mogelijk)", "opties": juist + fout,
            "antwoord": list(range(len(juist))), "uitleg": uitleg}


def invul(vraag, antwoorden, uitleg):
    return {"type": "invultekst", "vraag": vraag, "antwoord": antwoorden, "uitleg": uitleg}


def klik(vraag, beeld, zones, uitleg):
    return beeldbij(beeld, {"type": "hotspot", "vraag": vraag, "zones": zones, "uitleg": uitleg})


BRON = {
    "ghs": "Pictogram: VN (GHS), publiek domein, Wikimedia Commons",
    "tandwielen-schuin": "Foto: Arthur Clarke, publiek domein, Wikimedia Commons",
    "windturbine": "Foto: Joshua Winchell, U.S. Fish and Wildlife Service, publiek domein, Wikimedia Commons",
    "magneet-ijzervijlsel": "Foto: Bcrowell, CC BY-SA 2.0, Wikimedia Commons",
    "zonnepanelen-dak": "Foto: Gray Watson, CC BY-SA 3.0, Wikimedia Commons",
    "pbm-A-tot-I": "Pictogrammen: ISO 7010, publiek domein, Wikimedia Commons",
    "elektriciteit-A-tot-D": "Pictogrammen: ISO 7010 en IEC 60417, publiek domein, Wikimedia Commons",
    "verpakking-A-tot-H": "Pictogrammen: publiek domein, Wikimedia Commons; kunststofcodes: Tomia, CC BY 2.5",
    "elektrische-auto-laadpaal": "Foto: Andrew Woodvine, CC BY-SA 2.0, Wikimedia Commons",
    "mobilhome-trekt-auto": "Foto: Eduard47, CC BY-SA 4.0, Wikimedia Commons",
    "kapstok-hout": "Foto: Vihljun, CC BY-SA 4.0, Wikimedia Commons",
    "brooddoos": "Foto: Bukk, CC0, Wikimedia Commons",
    "broodzak-plastic": "Foto: Donald Trung Quoc Don, CC BY-SA 4.0, Wikimedia Commons",
    "zuurkool-in-pot": "Foto: Bdubay, CC BY-SA 3.0, Wikimedia Commons",
    "verliesstroomschakelaar": "Foto: Jimbob82, publiek domein, Wikimedia Commons",
    "multimeter-digitaal": "Foto: Ranjithkumar Murugesan, CC0, Wikimedia Commons",
    "schuifmaat": "Foto: Jeremyida002, CC BY-SA 4.0, Wikimedia Commons",
    "fietsketting-tandwielen": "Foto: Alextredz, CC BY-SA 4.0, Wikimedia Commons",
    "beits-of-lak-op-hout": "Foto: Mforns, CC BY-SA 4.0, Wikimedia Commons",
    "heggenschaar-elektrisch": "Foto: Mark Hunter, CC BY 2.0, Wikimedia Commons",
    "kerstverlichting-lichtsnoer": "Foto: Barkathnisa Ashaqilahi, CC0, Wikimedia Commons",
}


def beeldbij(naam, vraag):
    if "casus" in vraag:
        for w in vraag["vragen"]:
            beeldbij(naam, w)
        return vraag
    ext = ".svg" if os.path.exists(os.path.join(PUB, naam + ".svg")) else ".webp"
    if not os.path.exists(os.path.join(PUB, naam + ext)):
        raise SystemExit(f"Beeld ontbreekt: {naam}")
    vraag["afbeelding_url"] = f"{MAP}/{naam}{ext}"
    sleutel = "ghs" if naam.startswith("ghs") else naam
    if sleutel in BRON:
        vraag["uitleg"] = (vraag.get("uitleg") or "") + f" ({BRON[sleutel]}.)"
    return vraag


def Z(x, y, b, h, W, H, m=6):
    """Zone in procent rond een rechthoek in pixels van een prent W x H."""
    return [round((x - m) / W * 100, 1), round((y - m) / H * 100, 1), round((b + 2 * m) / W * 100, 1), round((h + 2 * m) / H * 100, 1)]


H = {}

# ===========================================================================
H["Examenstijl — Pictogrammen en veilig werken"] = [
    beeldbij("ghs-bijtend", mk(
        "Wat betekent dit pictogram?",
        "bijtend of corrosief: de stof veroorzaakt brandwonden op huid en ogen en tast metalen aan",
        ["ontvlambaar: de stof vat snel vuur", "giftig: kleine hoeveelheden kunnen dodelijk zijn", "gevaarlijk voor het milieu"],
        "Je ziet twee buisjes waaruit druppels vallen op een hand en op een plaatje metaal. Die worden aangetast: dat is bijtend of corrosief. Voorbeelden: ontstopper, ontkalker, batterijzuur.",
    )),
    beeldbij("ghs-bijtend", mm(
        "Op een fles ontstopper staat dit pictogram. Hoe werk je er veilig mee?",
        ["Je draagt veiligheidshandschoenen.", "Je draagt een veiligheidsbril.", "Morst er iets, dan kuis je het meteen op."],
        ["Je giet de rest in de gootsteen met veel heet water erbij om het af te spoelen.", "Je doet de ontstopper in een lege drinkfles, zodat je hem makkelijk kunt doseren."],
        "Een bijtende stof tast huid en ogen aan: handschoenen en bril. Restjes breng je naar het containerpark (klein gevaarlijk afval). Nooit in een drinkfles: iemand kan ze voor drinken aanzien.",
    )),
    beeldbij("ghs-negen-A-tot-I", koppel(
        "Welk pictogram hoort bij welke betekenis?",
        [["A", "ontvlambaar"], ["B", "bijtend of corrosief"], ["C", "giftig"], ["D", "gevaarlijk voor het aquatisch milieu"],
         ["E", "irriterend, schadelijk"], ["F", "gevaarlijk voor de gezondheid (op lange termijn)"], ["G", "gassen onder druk"],
         ["H", "explosief"], ["I", "oxiderend"]],
        [],
        "A vlam, B buisjes en een aangetaste hand, C doodshoofd, D dode boom en vis, E uitroepteken, F silhouet met ster op de borst, G gasfles, H ontploffende bom, I vlam boven een cirkel: de stof helpt iets anders branden.",
    )),
    beeldbij("ghs-negen-A-tot-I", mk(
        "Welk pictogram verwacht je op een zak kunstmest met ammoniumnitraat, met de waarschuwing 'kan brand bevorderen'?",
        "I: oxiderend",
        ["A: ontvlambaar", "H: explosief", "G: gassen onder druk"],
        "Een oxiderende stof brandt zelf niet, maar geeft zuurstof af waardoor andere stoffen heviger branden. Daarom een vlam boven een cirkel (O van oxygenium).",
    )),
    beeldbij("ghs-negen-A-tot-I", sorteer(
        "Welk pictogram verwacht je op het product?",
        ["A", "B", "C", "D", "G"],
        [["spuitbus slagroom of drukfles met propaangas", "G"], ["aanstekergas, terpentine, brandalcohol", "A"],
         ["ontkalker en ontstopper", "B"], ["rattengif", "C"], ["middel dat schadelijk is voor vissen in de vijver", "D"]],
        "Gas in een drukvat: gasfles. Brandbare vloeistoffen: vlam. Ontkalker en ontstopper zijn bijtend. Rattengif is giftig. Schadelijk voor waterleven: dode boom en vis.",
    )),
    beeldbij("ghs-gezondheid", mk(
        "Wat betekent dit pictogram?",
        "ernstig gevaar voor de gezondheid, bijvoorbeeld kankerverwekkend of schadelijk voor de longen",
        ["de stof is ontvlambaar", "de stof is gevaarlijk voor de ozonlaag", "je moet een mondmasker dragen"],
        "Het silhouet met de ster op de borst waarschuwt voor schade op lange termijn. Het is een gevarenpictogram (rode ruit), geen gebodsbord.",
    )),
    tabel(
        "Het pictogram is een rode ruit of een blauwe cirkel. Wat is juist?",
        [("Een rode ruit met een zwarte tekening waarschuwt voor een gevaarlijke stof.", True),
         ("Een blauwe cirkel met een witte tekening zegt welk beschermingsmiddel je moet dragen.", True),
         ("Een blauwe cirkel met een oor erin betekent: gehoorbescherming verplicht.", True),
         ("Een rode ruit betekent altijd dat de stof ontvlambaar is.", False),
         ("Een blauwe cirkel met een bril betekent: veiligheidsbril verboden.", False)],
        "Gevarenpictogrammen (GHS) zijn rode ruiten. Pictogrammen voor persoonlijke beschermingsmiddelen zijn blauwe cirkels: ze zijn een gebod, geen verbod.",
    ),
    beeldbij("pbm-A-tot-I", koppel(
        "Welk gebodspictogram hoort bij welk persoonlijk beschermingsmiddel?",
        [["A", "gehoorbescherming verplicht"], ["B", "veiligheidsbril verplicht"], ["C", "veiligheidsschoenen verplicht"],
         ["D", "veiligheidshandschoenen verplicht"], ["E", "beschermende kledij verplicht"], ["F", "volledige gelaatsbescherming verplicht"],
         ["G", "veiligheidshelm verplicht"], ["H", "masker verplicht"], ["I", "ademhalingsbescherming verplicht"]],
        [],
        "Een blauwe cirkel met een witte tekening is een gebod: je moet dit beschermingsmiddel dragen. Let op het verschil tussen H (een stofmasker over mond en neus) en I (een volgelaatsmasker met filter).",
    )),
    beeldbij("pbm-A-tot-I", mm(
        "Je schuurt een oude deur met de schuurmachine. Er komt veel stof vrij en de machine maakt veel lawaai. Welke pictogrammen hang je bij de werkplek?",
        ["A", "B", "H"],
        ["C", "G"],
        "Lawaai: gehoorbescherming (A). Rondvliegend stof: veiligheidsbril (B) en stofmasker (H). Een helm of veiligheidsschoenen zijn hier niet nodig.",
    )),
    koppel(
        "Welk persoonlijk beschermingsmiddel (PBM) hoort bij elke situatie?",
        [["Je zaagt hout met de decoupeerzaag.", "veiligheidsbril"], ["Je slijpt een metalen buis met een luide machine.", "gehoorbescherming"],
         ["Je schuurt een plank en er komt veel stof vrij.", "stofmasker"], ["Je werkt op een bouwwerf onder een kraan.", "veiligheidshelm"],
         ["Je draagt zware stenen.", "veiligheidsschoenen"]],
        ["zwemvest"],
        "Rondvliegende splinters: bril. Lawaai: oorkappen of oordopjes. Fijn stof: mondmasker. Vallende voorwerpen: helm. Zware lasten op je voeten: schoenen met stalen neus.",
    ),
    sorteer(
        "Is dit een goede of een slechte werkwijze?",
        ["Goed", "Slecht"],
        [["Je trekt de stekker uit voor je het zaagblad vervangt.", "Goed"], ["Je bedient de boormachine met natte handen.", "Slecht"],
         ["Je laat de multimeter aanstaan als je klaar bent met meten.", "Slecht"], ["Je bindt je lange haar samen aan de boormachine.", "Goed"],
         ["Je meet met de multimeter op 10 A een stroom die je niet kent, eerst op het grootste bereik.", "Goed"],
         ["Je draagt een ring en een armband aan de draaiende machine.", "Slecht"]],
        "Veilig werken: stekker uit bij onderhoud, droge handen, meetinstrumenten uit na gebruik, het meetbereik respecteren, geen juwelen of los haar bij draaiende machines.",
    ),
    mk(
        "Je leest de veiligheidsinstructiekaart van de figuurzaag. Bij het risico 'snijwonden' staat: 'Gebruik een duwhout op het einde van het werkstuk.' Waarom?",
        "Zo blijven je vingers ver van het zaagblad als het werkstuk bijna doorgezaagd is.",
        ["Zo zaag je sneller.", "Zo wordt het zaagblad minder warm.", "Zo komt er minder stof vrij."],
        "Op het einde van een werkstuk zijn je vingers het dichtst bij het blad. Een duwhout houdt ze op afstand.",
    ),
    keuze(
        "Op een pot vernis staat de rode ruit met de vlam. De stof is [[*ontvlambaar|bijtend|giftig]]. Je werkt daarom [[*ver van vuur en vonken|in de zon|bij de verwarming]] en je brengt de lege pot naar [[*het containerpark (KGA)|de pmd-zak|het restafval]].",
        "Vernis en verf met oplosmiddel zijn brandbaar. Resten en lege potten zijn klein gevaarlijk afval (KGA).",
    ),
    mk(
        "Welk pictogram past NIET bij een informatieverwerkend systeem zoals een gsm of een spelconsole?",
        "een rode ruit met een vlam",
        ["het symbool voor wifi", "het symbool voor bluetooth", "een PEGI-pictogram met een leeftijd, bijvoorbeeld 12"],
        "Wifi, bluetooth, batterijstatus, USB en PEGI-leeftijden horen bij informatieverwerkende systemen. De vlam is een gevarenpictogram voor stoffen.",
    ),
    tabel(
        "Op een computerspel staat een PEGI-pictogram '16' en een pictogram met een vuist (geweld). Wat is juist?",
        [("Het spel is geschikt vanaf 16 jaar.", True), ("In het spel komt geweld voor.", True),
         ("PEGI zegt hoe moeilijk het spel is.", False), ("Een kind van 12 kan dit spel zonder bezwaar spelen.", False)],
        "PEGI geeft een leeftijd en inhoudspictogrammen (geweld, angst, grof taalgebruik, drugs, discriminatie, seks, gokken). Het gaat over de inhoud, niet over de moeilijkheid.",
    ),
]

# ===========================================================================
H["Examenstijl — Energie, stroomkringen en schakelingen"] = [
    beeldbij("elektrische-auto-laadpaal", sleep(
        "Een elektrische auto rijdt op een accu. In de accu zit [[chemische energie]]. Die wordt omgezet in [[elektrische energie]] en de motor zet die om in [[bewegingsenergie]]. De motor en de accu worden ook warm: die [[warmte]] is niet-nuttige energie.",
        ["stralingsenergie", "potentiële energie", "kernenergie"],
        "Accu: chemische energie, opgeslagen als je oplaadt. Motor: elektrische energie wordt bewegingsenergie (nuttig). Warmte is verlies (niet-nuttig).",
    )),
    mk(
        "Bij een elektrische auto wordt de accu een beetje opgeladen als hij remt. Welke energieomzetting gebeurt er dan?",
        "bewegingsenergie wordt elektrische energie (en opnieuw chemische energie in de accu)",
        ["elektrische energie wordt bewegingsenergie", "warmte wordt stralingsenergie", "chemische energie wordt lichtenergie"],
        "Bij het remmen werkt de motor als een dynamo of generator: de beweging wordt elektriciteit, die opnieuw in de accu gaat.",
    ),
    tabel(
        "Wat is de nuttige en wat de niet-nuttige energie?",
        [("gloeilamp: licht", "Nuttig"), ("gloeilamp: warmte", "Niet-nuttig"), ("waterkoker: warmte", "Nuttig"),
         ("boormachine: geluid", "Niet-nuttig"), ("ventilator: bewegingsenergie", "Nuttig"), ("laptop: warmte van de processor", "Niet-nuttig")],
        "Nuttig is wat het toestel moet doen. Bij een waterkoker is warmte net het doel, bij een lamp is warmte verlies.",
        kolommen=["Nuttig", "Niet-nuttig"],
    ),
    beeldbij("windturbine", keuze(
        "Een windturbine zet [[*bewegingsenergie|chemische energie|stralingsenergie]] van de wind om in [[*elektrische energie|warmte|potentiële energie]]. Wind is een [[*hernieuwbare|fossiele]] energiebron.",
        "De wind draait de wieken, een generator maakt er elektriciteit van. Wind raakt nooit op en stoot bij gebruik geen CO2 uit.",
    )),
    beeldbij("zonnepanelen-dak", sorteer(
        "Is de energiebron hernieuwbaar of fossiel?",
        ["Hernieuwbaar", "Fossiel"],
        [["zonlicht op zonnepanelen", "Hernieuwbaar"], ["aardgas voor de cv-ketel", "Fossiel"], ["steenkool in een centrale", "Fossiel"],
         ["stromend water in een waterkrachtcentrale", "Hernieuwbaar"], ["diesel voor een vrachtwagen", "Fossiel"], ["aardwarmte", "Hernieuwbaar"]],
        "Fossiele brandstoffen ontstonden in miljoenen jaren uit planten en dieren en raken op. Bij verbranding komt CO2 vrij, een broeikasgas dat bijdraagt aan de klimaatverandering.",
    )),
    beeldbij("symbolen-A-tot-H", koppel(
        "Welk symbool hoort bij welke component?",
        [["A", "lampje"], ["B", "batterij"], ["C", "schakelaar (open)"], ["D", "ampèremeter"], ["E", "voltmeter"], ["F", "weerstand"], ["G", "LED"], ["H", "zoemer"]],
        ["wisselspanningsbron"],
        "Kruisje in een cirkel: lamp. Lange en korte streep: batterij. A in een cirkel meet stroomsterkte, V meet spanning. Rechthoekje: weerstand. Driehoek met pijltjes: LED. Halve cirkel: zoemer.",
    )),
    beeldbij("elektriciteit-A-tot-D", koppel(
        "Wat betekent elk pictogram of symbool?",
        [["A", "gevaar voor elektrische spanning"], ["B", "gevaar door het laden van accu's"], ["C", "dubbele isolatie"], ["D", "aarding"]],
        ["verboden te roken"],
        "Gele driehoeken zijn waarschuwingen. Het vierkant in een vierkant staat op toestellen met dubbele isolatie: die hebben geen aarding nodig. D is het symbool voor aarding.",
    )),
    beeldbij("kerstverlichting-lichtsnoer", mk(
        "In een lichtsnoer voor de kerstboom gaat één lampje stuk. De andere lampjes blijven branden. Hoe zijn de lampjes geschakeld?",
        "in parallel",
        ["in serie", "zonder schakeling", "met één lampje als schakelaar"],
        "Bij een parallelschakeling heeft elk lampje een eigen weg voor de stroom. Bij een serieschakeling zou het hele snoer uitvallen.",
    )),
    beeldbij("ampere-drie-schemas", mk(
        "Je wil de stroomsterkte door het lampje meten. In welk schema staat de ampèremeter goed?",
        "A: de ampèremeter staat in serie met het lampje.",
        ["B: de ampèremeter staat parallel met het lampje.", "C: de ampèremeter staat parallel met de batterij.", "Het maakt niet uit, alle drie zijn goed."],
        "Een ampèremeter zet je altijd in serie, zodat dezelfde stroom erdoor gaat. Een voltmeter zet je parallel. Een ampèremeter parallel met de batterij maakt kortsluiting.",
    )),
    klik(
        "Je wil enkel de stroom door lamp L2 meten. Klik op een plaats waar je de ampèremeter in de stroomkring zet.",
        "schema-parallel-meetpunten",
        [Z(445, 55, 50, 50, 700, 380, 0), Z(595, 250, 50, 50, 700, 380, 0)],
        "Q en R liggen allebei in de tak van L2: daar gaat alleen de stroom van L2 door. In P meet je de stroom van beide lampen samen, in S die van L1.",
    ),
    klik(
        "Klik op de plaats waar je de totale stroom meet die uit de batterij komt.",
        "schema-parallel-meetpunten",
        [Z(185, 55, 50, 50, 700, 380, 0)],
        "P ligt tussen de batterij en het eerste knooppunt: daar gaat de stroom van L1 en L2 samen door.",
    ),
    beeldbij("multimeter-ampere", mk(
        "Lees de multimeter af. Hoe groot is de stroomsterkte?",
        "0,25 A",
        ["25 A", "0,25 V", "2,5 A"],
        "De draaiknop staat op A (stroomsterkte, gelijkstroom) en op het scherm staat 0.25: 0,25 ampère, dat is 250 mA.",
    )),
    beeldbij("schema-serie-twee-lampen", mk(
        "Je draait lamp L1 los. Wat gebeurt er?",
        "L2 gaat ook uit, want de stroomkring is open.",
        ["L2 blijft branden.", "L2 brandt feller.", "De batterij maakt kortsluiting."],
        "In een serieschakeling is er maar één weg voor de stroom. Is één lamp weg, dan is de kring open.",
    )),
    beeldbij("schema-parallel-twee-lampen", mk(
        "Je draait lamp L1 los. Wat gebeurt er met L2?",
        "L2 blijft branden, want de stroom kan nog door de tak van L2.",
        ["L2 gaat ook uit.", "L2 gaat knipperen.", "Ook schakelaar S springt open."],
        "Bij een parallelschakeling heeft elke lamp een eigen tak. Daarom hangen de lampjes van een kerstboom of de lampen in huis parallel.",
    )),
    beeldbij("schema-gemengd-drie-lampen", tabel(
        "Bekijk de gemengde schakeling. Wat is juist?",
        [("L2 en L3 staan parallel.", True), ("L1 staat in serie met de groep L2 en L3.", True),
         ("Draai je L2 los, dan branden L1 en L3 nog.", True), ("Draai je L1 los, dan branden L2 en L3 nog.", False)],
        "Alle stroom gaat door L1 en splitst daarna over L2 en L3. Valt L1 weg, dan is de hele kring open.",
    )),
    beeldbij("heggenschaar-elektrisch", mk(
        "Een elektrische heggenschaar (zie foto) heeft twee schakelaars S1 en S2, één voor elke hand. Waarom staan ze in serie? Bekijk ook het schema bij de volgende vraag.",
        "De schaar werkt enkel als je met beide handen een schakelaar indrukt, zodat je handen niet bij de messen kunnen.",
        ["Zo gaat de schaar sneller.", "Zo werkt de schaar al als je één schakelaar indrukt.", "Zo verbruikt de schaar minder energie."],
        "In serie moeten beide schakelaars gesloten zijn. Dat is een veiligheidsvoorziening: twee handen aan de knoppen, geen hand bij het mes.",
    )),
    beeldbij("schema-heggenschaar", tabel(
        "Bekijk het schema van de heggenschaar. Draait de motor M?",
        [("S1 open, S2 open", "Draait niet"), ("S1 gesloten, S2 open", "Draait niet"), ("S1 open, S2 gesloten", "Draait niet"), ("S1 gesloten, S2 gesloten", "Draait")],
        "Twee schakelaars in serie werken als een EN-poort: de motor draait enkel als S1 EN S2 gesloten zijn.",
        kolommen=["Draait", "Draait niet"],
    )),
    beeldbij("verliesstroomschakelaar", mk(
        "Dit toestel zit in de zekeringkast. Het schakelt de stroom uit zodra er stroom weglekt, bijvoorbeeld via een persoon naar de aarde. Hoe heet het?",
        "verliesstroomschakelaar",
        ["automatische zekering", "kroonsteentje", "multimeter"],
        "De verliesstroomschakelaar vergelijkt de stroom die vertrekt met de stroom die terugkomt. Is er een verschil (lekstroom), dan schakelt hij uit en beschermt hij tegen elektrocutie. Hij heeft een testknop (T).",
    )),
    koppel(
        "Welke veiligheidsvoorziening beschermt tegen welk gevaar?",
        [["Je sluit te veel toestellen aan op één stopcontact (overbelasting).", "automatische zekering"],
         ["Er lekt stroom via een kapot toestel naar je lichaam.", "verliesstroomschakelaar"],
         ["De metalen behuizing van een wasmachine komt onder spanning.", "aarding"],
         ["Een toestel heeft een kunststof behuizing en heeft geen aarding nodig.", "dubbele isolatie"]],
        ["kroonsteentje"],
        "Bij overbelasting of kortsluiting is de stroom te groot: de automatische zekering schakelt uit. De verliesstroomschakelaar reageert op lekstroom en beschermt tegen elektrocutie. De aarding leidt stroom van een metalen behuizing weg.",
    ),
    invul(
        "Bij overbelasting wordt de stroom in de leidingen te groot en worden de draden te warm. Welke beveiliging in de zekeringkast schakelt de stroom dan uit? Vul aan: de automatische ___.",
        ["zekering", "zekeringen"],
        "De automatische zekering springt af als de stroom te groot wordt, zodat de draden niet oververhitten en er geen brand ontstaat.",
    ),
    teken(
        "Teken het schema: een batterij, een schakelaar en twee lampjes in parallel, zodat de schakelaar beide lampjes tegelijk aan- en uitzet. Zet er een ampèremeter bij die de totale stroom meet.",
        "De batterij, de schakelaar en de ampèremeter staan in serie in de hoofdleiding. Daarna splitst de draad in twee takken met in elke tak één lampje. De takken komen samen en lopen terug naar de batterij.",
    ),
]

# ===========================================================================
TT = ["A = 0, B = 0, C = 0", "A = 0, B = 0, C = 1", "A = 0, B = 1, C = 0", "A = 0, B = 1, C = 1",
      "A = 1, B = 0, C = 0", "A = 1, B = 0, C = 1", "A = 1, B = 1, C = 0", "A = 1, B = 1, C = 1"]
QK = ["Q = 0", "Q = 1"]


def bits(r):
    return [int(c) for c in r if c in "01"]


H["Examenstijl — Logische poorten, sensoren en IPO"] = [
    beeldbij("drie-poorten-XYZ", koppel(
        "Welke logische poort is X, Y en Z?",
        [["X (&)", "EN-poort"], ["Y (≥1)", "OF-poort"], ["Z (1 met bolletje)", "NIET-poort"]],
        ["schakelaar"],
        "& betekent: alle ingangen moeten 1 zijn (EN). ≥1 betekent: minstens één ingang 1 (OF). Het bolletje aan de uitgang keert het signaal om (NIET).",
    )),
    tabel(
        "Vul de waarheidstabel van een EN-poort in.",
        [("A = 0, B = 0", "Q = 0"), ("A = 0, B = 1", "Q = 0"), ("A = 1, B = 0", "Q = 0"), ("A = 1, B = 1", "Q = 1")],
        "Een EN-poort geeft enkel 1 als alle ingangen 1 zijn.",
        kolommen=QK,
    ),
    tabel(
        "Vul de waarheidstabel van een OF-poort in.",
        [("A = 0, B = 0", "Q = 0"), ("A = 0, B = 1", "Q = 1"), ("A = 1, B = 0", "Q = 1"), ("A = 1, B = 1", "Q = 1")],
        "Een OF-poort geeft 1 zodra minstens één ingang 1 is.",
        kolommen=QK,
    ),
    beeldbij("poorten-A-EN-B-OF-C", tabel(
        "Vul de waarheidstabel in voor deze schakeling: (A EN B) OF C.",
        [(r, "Q = 1" if (bits(r)[0] and bits(r)[1]) or bits(r)[2] else "Q = 0") for r in TT],
        "Eerst de EN-poort: die geeft 1 enkel als A én B 1 zijn. Daarna de OF-poort: Q is 1 als de EN-poort 1 geeft of als C 1 is.",
        kolommen=QK,
    )),
    beeldbij("poorten-A-EN-NIET-B", tabel(
        "Vul de waarheidstabel in voor deze schakeling: A EN (NIET B).",
        [("A = 0, B = 0", "Q = 0"), ("A = 0, B = 1", "Q = 0"), ("A = 1, B = 0", "Q = 1"), ("A = 1, B = 1", "Q = 0")],
        "De NIET-poort keert B om. Q is dus enkel 1 als A = 1 en B = 0.",
        kolommen=QK,
    )),
    beeldbij("poorten-A-OF-B-EN-C", casus(
        "Een alarm (Q) gaat af als de deur (A) of het raam (B) opengaat, maar enkel als het alarm ingeschakeld is met de sleutelschakelaar (C). Open = 1, ingeschakeld = 1.",
        [
            tabel("Wanneer gaat het alarm af?",
                  [(r, "Q = 1" if (bits(r)[0] or bits(r)[1]) and bits(r)[2] else "Q = 0") for r in TT],
                  "Q = (A OF B) EN C. Zonder C = 1 gaat het alarm nooit af, met C = 1 gaat het af zodra A of B 1 is.",
                  kolommen=QK),
            mk("Welke poorten heb je nodig voor dit alarm?",
               "een OF-poort voor deur en raam, en een EN-poort met de sleutelschakelaar",
               ["twee EN-poorten", "een NIET-poort en een OF-poort", "enkel één OF-poort met drie ingangen"],
               "Deur OF raam is genoeg om te melden, maar dat signaal moet samen (EN) met de sleutelschakelaar 1 zijn."),
        ],
    )),
    mk(
        "Gegeven deze waarheidstabel: 0 0 → 1, 0 1 → 0, 1 0 → 0, 1 1 → 0. Welke schakeling geeft deze tabel?",
        "NIET (A OF B): de uitgang is enkel 1 als geen enkele ingang 1 is",
        ["A EN B", "A OF B", "NIET A"],
        "Een OF-poort geeft 0 1 1 1. Keer je dat om met een NIET-poort, dan krijg je 1 0 0 0.",
    ),
    sorteer(
        "Is het onderdeel invoer, verwerking of uitvoer?",
        ["Invoer", "Verwerking", "Uitvoer"],
        [["drukknop", "Invoer"], ["printer", "Uitvoer"], ["lichtsensor", "Invoer"], ["processor", "Verwerking"],
         ["luidspreker", "Uitvoer"], ["microfoon", "Invoer"], ["logische poort", "Verwerking"], ["zoemer", "Uitvoer"], ["toetsenbord", "Invoer"]],
        "Invoer (input) neemt een signaal op: knoppen, sensoren, microfoon. Verwerking (process) beslist: processor, poorten. Uitvoer (output) doet iets: lamp, zoemer, luidspreker, printer, scherm.",
    ),
    sleep(
        "IPO-model van een automatische buitenlamp: Input: de [[bewegingssensor]] en de [[lichtsensor]]. Process: de [[microcontroller]] beslist: is het donker EN is er beweging? Output: de [[lamp]] gaat aan.",
        ["luidspreker", "batterij", "schakelaar"],
        "De sensoren meten (invoer), de microcontroller verwerkt met EN-logica, de lamp is de actuator (uitvoer).",
    ),
    mm(
        "Een serre krijgt automatische ramen die opengaan als het binnen te warm wordt. Welke onderdelen heb je nodig?",
        ["een temperatuursensor", "een motor die het raam opent (actuator)", "een verwerkingseenheid die de temperatuur vergelijkt met een grenswaarde"],
        ["een microfoon", "een lichtsensor die de kleur van de planten meet"],
        "Sensor (temperatuur), verwerking (te warm?) en actuator (motor). Een microfoon meet geluid en is hier niet nodig.",
    ),
    mk(
        "Waar plaats je de lichtsensor van een straatlamp die vanzelf aangaat als het donker wordt?",
        "bovenaan, waar daglicht op de sensor valt maar het licht van de lamp zelf niet",
        ["vlak naast de lamp, in het licht van de lamp", "onder de grond", "binnen in de paal, in het donker"],
        "Valt het licht van de lamp op de sensor, dan 'denkt' de sensor dat het dag is en gaat de lamp weer uit.",
    ),
]

# ===========================================================================
H["Examenstijl — Werktekening, aanzichten en functiedriehoek"] = [
    beeldbij("werktekening-kapstok", mk(
        "In welke maateenheid staan de maten op een technische werktekening, als er geen eenheid bij staat?",
        "millimeter (mm)",
        ["centimeter (cm)", "meter (m)", "decimeter (dm)"],
        "Op een werktekening staan alle maten in millimeter. Daarom staat er 600 en niet 60 cm.",
    )),
    beeldbij("werktekening-kapstok", invul(
        "Hoe lang is de rugplank van de kapstok in het echt, in centimeter? Typ enkel het getal.",
        ["60"],
        "600 mm = 60 cm. De schaal 1:5 verandert niets aan de maat die erbij staat: maten op een werktekening zijn altijd de echte maten.",
    )),
    beeldbij("werktekening-kapstok", invul(
        "Bereken de omtrek van de rugplank (600 mm bij 120 mm) in millimeter. Typ enkel het getal.",
        ["1440"],
        "Omtrek rechthoek: P = 2 · (b + h) = 2 · (600 + 120) = 2 · 720 = 1440 mm, dat is 144 cm.",
    )),
    beeldbij("werktekening-kapstok", keuze(
        "De tekening staat op schaal 1:5. Dat betekent: 1 cm op de tekening is [[*5 cm|1 cm|50 cm]] in het echt. De plank van 600 mm is op de tekening dus [[*120 mm|600 mm|3000 mm]] lang. De plank is [[*18 mm|18 cm|1,8 m]] dik.",
        "Schaal 1:5: alles is vijf keer kleiner getekend. 600 : 5 = 120 mm. De dikte staat in het titelblok: 18, dus 18 mm.",
    )),
    beeldbij("schuifmaat", koppel(
        "Welk meetinstrument kies je?",
        [["de dikte van een plank tot op 0,1 mm nauwkeurig", "schuifmaat"], ["de lengte van een plank van 2 m", "rolmeter"],
         ["de stroomsterkte in een stroomkring", "multimeter (ampèremeter)"], ["50 mL water voor een proef", "maatcilinder"], ["de massa van een stuk hout", "weegschaal"]],
        ["thermometer"],
        "Op de foto zie je een schuifmaat: daarmee meet je kleine lengtes, diktes en diameters heel nauwkeurig. Kies altijd het instrument dat de grootheid meet en dat nauwkeurig genoeg is.",
    )),
    invul(
        "Een rond tafelblad heeft een straal van 40 cm. Bereken de omtrek in cm, afgerond op één cijfer na de komma. Gebruik π = 3,14.",
        ["251,2", "251.2"],
        "P = 2 · π · r = 2 · 3,14 · 40 = 251,2 cm.",
    ),
    beeldbij("aanzichten-figuur-1-keuze", koppel(
        "Bekijk het voorwerp. Welke tekening is welk aanzicht?",
        [["A", "linkerzijaanzicht (LZA)"], ["B", "vooraanzicht (VA)"], ["D", "bovenaanzicht (BA)"]],
        ["onderaanzicht", "C is geen aanzicht van dit voorwerp"],
        "VA: je kijkt recht naar de voorkant: links de hoge toren, rechts laag. BA: van boven zie je het hele grondvlak met lijnen waar de hoogte verandert. LZA: van links zie je de toren vooraan het hoogst. C is het vooraanzicht in spiegelbeeld.",
    )),
    beeldbij("aanzichten-figuur-1-keuze", mk(
        "Welke tekening is het vooraanzicht (VA) van het voorwerp?",
        "B",
        ["A", "C", "D"],
        "Kijk je recht op de voorkant, dan zie je links drie blokjes hoog en rechts één blokje hoog. C is dat beeld gespiegeld.",
    )),
    beeldbij("aanzichten-figuur-2-voorwerp", teken(
        "Teken van dit voorwerp het vooraanzicht (VA), het bovenaanzicht (BA) en het linkerzijaanzicht (LZA). Teken elk blokje als een vakje van het raster. Zet het BA onder het VA en het LZA rechts van het VA.",
        "VA: 3 vakjes breed; links 3 hoog, midden 1 hoog, rechts 2 hoog. LZA: 3 vakjes breed en 3 hoog, met rechtsboven één vakje weg (de achterste rij is 2 hoog... zie de verbetertekening). BA: een vierkant van 3 op 3 met lijnen waar de hoogte verandert. Vergelijk met de verbetertekening in de uitleg.",
        "Verbetertekening: oefenplatform.connectopia.one/examenvormen/techniek-spark-examenstijl/aanzichten-figuur-2-oplossing.svg. VA van links naar rechts: 3, 1 en 2 hoog. BA: de linkerkolom is apart afgelijnd omdat die hoger is, en rechtsonder het blokje dat 2 hoog is.",
    )),
    tabel(
        "Welke modelvoorstelling is het?",
        [("een snelle schets op papier om een idee uit te leggen", "conceptschets"), ("een tekening met alle maten in mm om het voorwerp te maken", "werktekening"),
         ("de doos opengevouwen in één plat vlak", "ontvouwing"), ("een 3D-tekening waarbij de hoogtelijnen verticaal blijven en de andere onder 30°", "isometrisch perspectief")],
        "Elke modelvoorstelling heeft een eigen doel: idee (schets), maken (werktekening), uitsnijden (ontvouwing), tonen (isometrie).",
        kolommen=["conceptschets", "werktekening", "ontvouwing", "isometrisch perspectief"],
    ),
    beeldbij("functiedriehoek-leeg", koppel(
        "Vul de functiedriehoek van een houten wandkapstok in. In vak 1 komt de functie, in vak 2 het materiaal, in vak 3 de vorm en in vak 4 de bewerking. Wat hoort in elk vak?",
        [["vak 1: functie", "jassen en tassen ophangen"], ["vak 2: materiaal", "grenen hout en metalen haken"],
         ["vak 3: vorm", "een lange smalle plank met vier haken"], ["vak 4: bewerking", "zagen, boren, schuren, lakken en vastschroeven"]],
        ["de kapstok kost 25 euro"],
        "De functiedriehoek toont het verband tussen functie (waarvoor dient het?), materiaal (waarvan?), vorm (hoe ziet het eruit?) en bewerking (hoe maak je het?). De prijs hoort er niet in.",
    )),
    beeldbij("kapstok-hout", mm(
        "Bekijk de staande kapstok op de foto. Welke uitspraken passen in de functiedriehoek?",
        ["Functie: jassen, hoeden en tassen ophangen.", "Materiaal: hout, omdat het sterk genoeg en mooi is.", "Vorm: hoog en breed onderaan, zodat hij niet omvalt."],
        ["Prijs: de kapstok is goedkoop.", "Kleur van de jassen: bruin."],
        "Functie, materiaal, vorm en bewerking hangen samen: een staande kapstok moet stabiel zijn (vorm) en het gewicht van jassen dragen (materiaal). Prijs en de kleur van de jassen horen er niet in.",
    )),
    mk(
        "Bij de kapstok kies je voor sterke metalen haken omdat er zware jassen aan moeten hangen. Welk verband in de functiedriehoek is dat?",
        "De functie bepaalt het materiaal.",
        ["Het materiaal bepaalt de prijs.", "De vorm bepaalt de kleur.", "De bewerking bepaalt de functie."],
        "Wat het voorwerp moet kunnen (zware jassen dragen) bepaalt welk materiaal geschikt is.",
    ),
]

# ===========================================================================
H["Examenstijl — Materialen, krachten en overbrengingen"] = [
    beeldbij("magneet-ijzervijlsel", sorteer(
        "Is het een ferrometaal of een non-ferrometaal?",
        ["Ferrometaal", "Non-ferrometaal"],
        [["gietijzer", "Ferrometaal"], ["staal", "Ferrometaal"], ["ijzeren spijker", "Ferrometaal"],
         ["aluminium", "Non-ferrometaal"], ["koper", "Non-ferrometaal"], ["lood", "Non-ferrometaal"], ["messing", "Non-ferrometaal"]],
        "Ferrometalen bevatten ijzer (Latijn: ferrum): ijzer, gietijzer, staal. Non-ferrometalen bevatten geen ijzer: aluminium, koper, lood, zink en legeringen zoals messing en brons.",
    )),
    mk(
        "Je hebt twee grijze metalen plaatjes. Hoe kun je eenvoudig nagaan welk een ferrometaal is?",
        "Je houdt er een magneet bij: het ferrometaal wordt aangetrokken.",
        ["Je kijkt welk plaatje het meest glanst.", "Je weegt de plaatjes: het zwaarste is ferro.", "Je test of ze elektriciteit geleiden."],
        "IJzer en staal worden door een magneet aangetrokken, aluminium of zink niet. Alle metalen geleiden stroom, dus die test helpt hier niet.",
    ),
    mk(
        "Hoe onderzoek je of een materiaal een metaal of een niet-metaal is?",
        "Je neemt het op in een stroomkring met een lampje: brandt het lampje, dan geleidt het materiaal (metaal).",
        ["Je houdt er een magneet bij.", "Je legt het in water: drijft het, dan is het een metaal.", "Je kijkt naar de kleur."],
        "Metalen geleiden elektrische stroom. Een magneet trekt enkel ferrometalen aan, dus koper of aluminium zou je dan fout indelen.",
    ),
    casus(
        "Je maakt een houten bloembak voor buiten. Hij staat in de regen. In de winkel staan drie lijmen:\n• Lijm 1 – houtlijm D2: voor meubels binnen, niet watervast.\n• Lijm 2 – watervaste houtlijm D3: voor hout binnen en buiten, bestand tegen regen en vocht.\n• Lijm 3 – contactlijm: voor rubber, leder en kurk op een gladde ondergrond.",
        [
            mk("Welke lijm kies je voor de bloembak?", "lijm 2, de watervaste houtlijm D3",
               ["lijm 1, de houtlijm D2", "lijm 3, de contactlijm", "het maakt niet uit, alle houtlijm is watervast"],
               "De bak staat buiten in het vocht: de lijm moet watervast zijn en geschikt voor hout. D3 is watervast, D2 niet."),
            mm("Hoe werk je de bloembak af zodat het hout tegen vocht kan?",
               ["beitsen of lakken met een product voor buiten", "oliën met een houtolie voor buiten"],
               ["enkel schuren", "beschilderen met waterverf"],
               "Schuren maakt glad maar beschermt niet. Beits, lak, vernis of olie voor buiten maken het hout waterafstotend."),
        ],
    ),
    beeldbij("beits-of-lak-op-hout", sorteer(
        "Welke afwerkingstechniek beschermt hout tegen vocht, en welke niet?",
        ["Beschermt tegen vocht", "Beschermt niet tegen vocht"],
        [["lakken", "Beschermt tegen vocht"], ["vernissen", "Beschermt tegen vocht"], ["oliën", "Beschermt tegen vocht"],
         ["beitsen (buitenbeits)", "Beschermt tegen vocht"], ["schuren", "Beschermt niet tegen vocht"]],
        "Schuren maakt het hout glad en bereidt het voor op de afwerking, maar sluit het niet af. Lak, vernis, olie en beits vormen een laag of dringen in het hout en houden water tegen.",
    )),
    tabel(
        "Welk materiaal kies je? Het mag niet roesten en moet licht zijn.",
        [("aluminium", True), ("onbehandeld staal", False), ("kunststof", True), ("gietijzer", False)],
        "Staal en gietijzer roesten en zijn zwaar. Aluminium en kunststof zijn licht en roesten niet.",
        kolommen=["Geschikt", "Niet geschikt"],
    ),
    beeldbij("mobilhome-trekt-auto", casus(
        "Een mobilhome trekt een kleine auto aan een trekstang over de snelweg.",
        [
            keuze("Tijdens het rijden werkt er op de trekstang een [[*trekkracht|drukkracht|torsiekracht]]. Als de mobilhome hard remt, duwt de auto tegen de mobilhome en werkt er op de trekstang een [[*drukkracht|trekkracht|buigkracht]].",
                  "Trekken: de stang wordt uitgerekt. Remmen: de auto rolt verder en duwt de stang samen."),
            mk("Waarom moet de trekstang van staal zijn en niet van touw?",
               "Staal kan zowel trek- als drukkrachten opvangen; een touw kan alleen trekken.",
               ["Touw is te zwaar.", "Staal is goedkoper dan touw.", "Touw geleidt elektriciteit."],
               "Bij het remmen zou de auto tegen de mobilhome botsen: een touw plooit gewoon dubbel onder een drukkracht."),
        ],
    )),
    koppel(
        "Welke kracht werkt er vooral?",
        [["de kabels waaraan een hangbrug hangt", "trekkracht"], ["de pilaren onder een brug", "drukkracht"],
         ["een plank waar je in het midden op springt", "buigkracht"], ["een schroevendraaier die je ronddraait", "torsiekracht"]],
        ["magnetische kracht"],
        "Trekken: uitrekken. Duwen: samendrukken. Buigen: in het midden doorbuigen. Torsie: wringen of verdraaien.",
    ),
    mk(
        "Een rekje van latjes wiebelt. Hoe maak je het het stevigst?",
        "Je zet er een schuine lat in, zodat je driehoeken krijgt.",
        ["Je maakt de rechthoeken groter.", "Je verft het rekje.", "Je gebruikt dunnere latjes."],
        "Een driehoek kan niet vervormen zonder dat een zijde breekt. Een rechthoek kan scheef getrokken worden tot een parallellogram.",
    ),
    beeldbij("tandwielen-schuin", casus(
        "Een groot tandwiel met 40 tanden (drijver) drijft een klein tandwiel met 10 tanden (volger) aan.",
        [
            keuze("Het kleine tandwiel draait [[*sneller|trager|even snel]] dan het grote, namelijk [[*4 keer|2 keer|10 keer]] zo snel. Het kleine tandwiel draait in [[*de andere zin|dezelfde zin]]. Het levert [[*minder|meer]] kracht.",
                  "40 : 10 = 4. Groot drijft klein: versnelling, maar minder kracht. Twee tandwielen die in elkaar grijpen, draaien in tegengestelde zin."),
            mk("Je wil met een fiets steil bergop. Welke overbrenging kies je?",
               "een klein tandwiel vooraan en een groot achteraan: trager, maar meer kracht",
               ["een groot tandwiel vooraan en een klein achteraan", "twee even grote tandwielen", "de ketting eraf halen"],
               "Klein drijft groot is een vertraging: je trapt lichter, het achterwiel draait trager maar met meer kracht."),
        ],
    )),
    beeldbij("riemoverbrenging-AB", tabel(
        "Bekijk de twee riemoverbrengingen. Wat is juist?",
        [("Bij A draait de volger in dezelfde zin als de drijver.", True), ("Bij B is de riem gekruist, de volger draait in de andere zin.", True),
         ("Bij A en B draait de kleine volger sneller dan de grote drijver.", True), ("Een gekruiste riem maakt de volger trager.", False)],
        "Een open riem houdt de draaizin, een gekruiste riem keert ze om. De snelheid hangt af van de grootte van de wielen, niet van het kruisen.",
    )),
    beeldbij("fietsketting-tandwielen", keuze(
        "Bij een fiets gaat de beweging van de trappers via een [[*ketting|riem|hefboom]] naar het achterwiel. Dat is een [[*onrechtstreekse|rechtstreekse]] aandrijving. Het tandwiel aan de trappers is de [[*drijver|volger]].",
        "De ketting brengt de beweging over van het voorste tandwiel (drijver) naar de tandwielen achteraan (volger).",
    )),
    mk(
        "Bij welk voertuig is er een rechtstreekse aandrijving, zonder ketting, riem of tandwielen?",
        "een kinderdriewieler waarbij de trappers aan het voorwiel vastzitten",
        ["een gewone fiets", "een auto met versnellingsbak", "een fiets met naafversnelling"],
        "Rechtstreeks: de trappers zitten op de as van het wiel. Bij een fiets gaat de kracht via een ketting naar het achterwiel: onrechtstreeks.",
    ),
]

# ===========================================================================
EZ = (900, 640)
H["Examenstijl — Voeding, etiket en verpakking"] = [
    klik("Bekijk het etiket. Klik op de ingrediëntenlijst.", "etiket-koekjes", [Z(40, 122, 430, 180, *EZ)],
         "De ingrediëntenlijst begint met 'Ingrediënten:' en somt alles op van veel naar weinig."),
    klik("Klik op de gebruiksaanwijzing.", "etiket-koekjes", [Z(40, 330, 430, 75, *EZ)],
         "De gebruiksaanwijzing vertelt hoe je het product gebruikt of bereidt: 3 minuten in de oven op 150 °C."),
    klik("Klik op de houdbaarheidsdatum.", "etiket-koekjes", [Z(500, 368, 360, 46, *EZ)],
         "'Ten minste houdbaar tot' staat bij producten die na die datum nog veilig zijn, maar minder lekker kunnen worden. 'Te gebruiken tot' staat bij bederfelijke producten zoals vlees."),
    klik("Klik op de bewaarvoorschriften.", "etiket-koekjes", [Z(40, 444, 430, 48, *EZ)],
         "Bewaarvoorschriften zeggen hoe je het product bewaart: droog en koel, na opening goed sluiten."),
    beeldbij("etiket-koekjes", mm(
        "Welke allergenen zitten er in deze koekjes?",
        ["haver en tarwe (gluten)", "soja", "melk", "eieren"],
        ["pindanoten", "vis"],
        "Allergenen staan in de ingrediëntenlijst vetgedrukt of in HOOFDLETTERS. Hazelnoten staan bij 'kan sporen bevatten'.",
    )),
    beeldbij("etiket-koekjes", tabel(
        "Lees het etiket. Wat is juist?",
        [("Er zit 300 gram koekjes in de verpakking.", True), ("Haver is het ingrediënt waarvan er het meest in zit.", True),
         ("In 100 g koekjes zit 27 g suiker.", True), ("Je mag de koekjes in de microgolfoven opwarmen.", False),
         ("Iemand met een notenallergie kan deze koekjes zonder risico eten.", False)],
        "Het nettogewicht staat bij ℮ 300 g. Ingrediënten staan van veel naar weinig. Er kunnen sporen van hazelnoten in zitten.",
    )),
    beeldbij("zuurkool-in-pot", casus(
        "Zuurkool maken: je snijdt witte kool fijn, mengt hem met zout en drukt hem stevig aan in een pot. Je sluit de pot snel af. Na enkele weken is de kool zuur.",
        [
            keuze("De kool wordt zuur door [[*melkzuurbacteriën|gisten|schimmels]]. Die maken [[*melkzuur|alcohol|koolstofdioxide]] van de suikers in de kool. Dat heet [[*fermenteren|pasteuriseren|steriliseren]].",
                  "Melkzuurbacteriën zitten al op de kool. Ze zetten suikers om in melkzuur, dat de kool zuur en houdbaar maakt."),
            mk("Waarom moet je de pot snel en goed afsluiten?",
               "Er mag geen zuurstof bij: melkzuurbacteriën werken zonder zuurstof, schimmels en rottingsbacteriën hebben net zuurstof nodig.",
               ["Zo blijft de kool groen.", "Zo verdampt het zout niet.", "Zo kunnen de gisten beter alcohol maken."],
               "Zonder lucht krijgen schimmels geen kans en kunnen de melkzuurbacteriën hun werk doen."),
        ],
    )),
    koppel(
        "Welk micro-organisme heb je nodig?",
        [["yoghurt", "melkzuurbacteriën"], ["brood laten rijzen", "gist"], ["blauwe kaas", "schimmel"], ["zuurkool", "melkzuurbacteriën"]],
        ["virussen"],
        "Melkzuurbacteriën maken yoghurt en zuurkool zuur. Gist maakt koolstofdioxide in het deeg en alcohol in bier. Blauwe kaas krijgt zijn aders van een schimmel.",
    ),
    tabel(
        "Is dit een taak van het FAVV (Federaal Agentschap voor de veiligheid van de voedselketen)?",
        [("restaurants en slagerijen controleren op hygiëne", "Wel"), ("een product terugroepen als er salmonella in zit", "Wel"),
         ("controleren of dieren en planten gezond zijn in de voedselketen", "Wel"), ("de prijs van brood vastleggen", "Niet"),
         ("de Nutri-Score op een verpakking kiezen", "Niet")],
        "Het FAVV waakt over de veiligheid van ons voedsel van boer tot bord: controles, inspecties, terugroepacties. Prijzen of de Nutri-Score bepaalt het niet.",
        kolommen=["Wel", "Niet"],
    ),
    koppel(
        "Welke bewaartechniek is het?",
        [["melk kort verhitten tot 72 °C om bacteriën te doden", "pasteuriseren"], ["groenten in een glazen pot verhitten en luchtdicht afsluiten", "wecken"],
         ["vlees in een plastic verpakking zonder lucht", "vacuüm verpakken"], ["haring in zout water leggen", "pekelen"], ["vis in rook hangen", "roken"]],
        ["bestralen"],
        "Elke techniek remt of doodt micro-organismen: door hitte (pasteuriseren, wecken), zonder lucht (vacuüm), met zout (pekelen) of met rook.",
    ),
    beeldbij("brooddoos", casus(
        "Lotte neemt elke schooldag boterhammen mee. Ze twijfelt: elke dag een nieuwe plastic broodzak, of één stevige brooddoos die ze jaren gebruikt.",
        [
            mk("Welke verpakking is het duurzaamst?",
               "de brooddoos, want ze gaat jaren mee en maakt geen dagelijks afval",
               ["de broodzak, want die is lichter", "de broodzak, want die kost minder", "ze zijn even duurzaam"],
               "Een brooddoos kost meer materiaal en energie om te maken, maar je gebruikt ze honderden keren. Een broodzak is na één keer afval."),
            mm("Welke functies van een verpakking zie je bij de brooddoos?",
               ["bescherming: de boterhammen worden niet platgedrukt", "hygiënische bewaring"],
               ["communicatie naar de klant met een etiket", "bescherming tegen licht zodat de wijn niet bederft"],
               "Een verpakking beschermt, bewaart hygiënisch, is handig in gebruik en communiceert (etiket). Bij een brooddoos vooral de eerste twee."),
        ],
    )),
    beeldbij("broodzak-plastic", tabel(
        "Een plastic broodzak voor één keer. Wat is juist?",
        [("Ze is licht en kost weinig materiaal per stuk.", True), ("Na één keer gebruik is ze afval.", True),
         ("Ze is duurzamer dan een brooddoos die je drie jaar gebruikt.", False), ("Je kan ze een paar keer opnieuw gebruiken om afval te beperken.", True)],
        "Eén broodzak kost weinig materiaal, maar elke dag een nieuwe geeft op een schooljaar honderden zakjes afval.",
    )),
    beeldbij("verpakking-A-tot-H", koppel(
        "Wat betekent elk pictogram op een verpakking?",
        [["A", "groene punt: de fabrikant betaalt mee aan de inzameling en recyclage van verpakkingen"], ["B", "recycleerbaar"],
         ["C", "soort kunststof (code 1: PET)"], ["D", "hoort na gebruik in de vuilnisbak, niet op straat"],
         ["E", "veilig voor contact met eten en drinken"], ["F", "mag in de microgolfoven"], ["G", "mag in de diepvries"]],
        ["composteerbaar"],
        "Deze pictogrammen staan in bijlage 1 van de vakfiche. H is ook een kunststofcode (5: PP). De groene punt betekent niet dat de verpakking recycleerbaar is, wel dat de fabrikant meebetaalt aan Fost Plus.",
    )),
    mk(
        "Waarom zit rode wijn meestal in een donkere fles?",
        "Licht kan een chemische reactie in de wijn veroorzaken waardoor hij bederft.",
        ["Zodat je niet ziet hoeveel er nog in zit.", "Donker glas is goedkoper.", "Zodat de fles niet breekt."],
        "Donker glas houdt licht tegen: de verpakking beschermt de inhoud tegen licht.",
    ),
    tabel(
        "Plastic fles of glazen fles? Wat is juist?",
        [("Een plastic fles is lichter, dus er is minder energie nodig om ze te vervoeren.", True),
         ("Een glazen fles met statiegeld kan vaak opnieuw gevuld worden.", True),
         ("Plastic in het milieu breekt snel af.", False), ("Glas kan je opnieuw smelten tot nieuw glas.", True)],
        "Elke verpakking heeft voor- en nadelen. Plastic zorgt wel voor veel zwerfvuil en breekt heel traag af tot microplastics.",
    ),
]

# ===========================================================================
H["Examenstijl — Scratch, algoritmen en STEM"] = [
    beeldbij("scratch-groter-kleiner-ABCD", mk(
        "Met welk script wordt de sprite eerst groter en daarna weer even klein als bij het begin?",
        "A",
        ["B", "C", "D"],
        "A: vijf keer +10 (tot 150 %) en vijf keer -10 (terug naar 100 %). B wordt alleen groter (200 %). C eindigt op 50 %. D verandert de grootte niet, het verplaatst de sprite.",
    )),
    beeldbij("scratch-groter-kleiner-ABCD", invul(
        "Bekijk script B. Hoe groot is de sprite op het einde, in procent? Typ enkel het getal.",
        ["200"],
        "Start op 100 %, daarna tien keer 'verander grootte met 10': 100 + 10 · 10 = 200 %.",
    )),
    klik(
        "De sprite voert dit uit: ga naar x: 0 y: 0, verander x met 120, verander y met -80. Klik op de plaats waar de sprite op het einde staat.",
        "scratch-speelveld-PQRST",
        [Z(522, 372, 36, 36, 720, 540, 4)],
        "x = 0 + 120 = 120 (naar rechts), y = 0 − 80 = −80 (naar beneden). Dat is punt R.",
    ),
    beeldbij("scratch-speelveld-PQRST", koppel(
        "Welke coördinaten horen bij welk punt?",
        [["P", "x: 120 y: 80"], ["Q", "x: -120 y: 80"], ["S", "x: -120 y: -80"], ["T", "x: 200 y: 160"]],
        ["x: 80 y: 120"],
        "Eerst x (links-rechts), dan y (onder-boven). Het midden van het speelveld is x: 0 y: 0.",
    )),
    beeldbij("scratch-script-vierkant-fout", mk(
        "Dit script moet een vierkant tekenen, maar dat lukt niet. Hoe debug je het?",
        "Verander 'draai 60 graden' in 'draai 90 graden'.",
        ["Verander 'herhaal 4 keer' in 'herhaal 6 keer'.", "Verander 'neem 100 stappen' in 'neem 60 stappen'.", "Haal 'pen neer' weg."],
        "Een vierkant heeft vier rechte hoeken: na elke zijde draai je 90°. Met 60° krijg je geen gesloten figuur.",
    )),
    koppel(
        "Welk principe van computationeel denken is het?",
        [["Je laat de kleur en het merk van de auto weg en houdt enkel snelheid en afstand over.", "abstractie"],
         ["Je splitst 'een spel maken' op in: speelveld, figuur laten bewegen, punten tellen.", "decompositie"],
         ["Je ziet dat elke vraag van je quiz op dezelfde manier werkt en gebruikt dezelfde blokjes.", "patroonherkenning"],
         ["Je zoekt waarom je figuur door de muur loopt en verbetert het script.", "debuggen"]],
        ["compileren"],
        "Abstractie: irrelevante details weglaten. Decompositie: opsplitsen in deelproblemen. Patroonherkenning: gelijkenissen zien en oplossingen hergebruiken. Debuggen: fouten opsporen en oplossen.",
    ),
    mk(
        "In een Scratch-spel van een kat die muizen vangt, maakt Sam de muizen gewoon grijze bolletjes en de kat een oranje vierkant. Welk principe gebruikt Sam?",
        "abstractie",
        ["decompositie", "patroonherkenning", "debuggen"],
        "Hoe de dieren eruitzien doet er voor de werking van het spel niet toe: die details laat Sam weg.",
    ),
    volgorde(
        "Zet de stappen om een algoritme te ontwerpen in de juiste volgorde.",
        ["probleemstelling formuleren", "het probleem analyseren met het IPO-model", "het probleem oplossen, eventueel in deelproblemen", "het algoritme testen en bijsturen"],
        "Eerst weten wat je wil, dan wat erin gaat en eruit moet komen, dan de oplossing uitwerken en ten slotte testen en debuggen.",
    ),
    keuze(
        "STEM staat voor science, technology, engineering en mathematics. Iets ontwerpen en maken hoort bij de [[*E (engineering)|S (science)|M (mathematics)]]. Met wetenschappelijke kennis verklaren hoe iets werkt, hoort bij de [[*S (science)|T (technology)|E (engineering)]]. Berekenen en meten hoort bij de [[*M (mathematics)|S (science)|E (engineering)]].",
        "Engineering is het ontwerpen en bouwen van een oplossing. Science zoekt verklaringen. Technology gaat over technische systemen en hulpmiddelen. Mathematics berekent, meet en stelt voor met grafieken.",
    ),
    mk(
        "Tijdens de coronacrisis werkten de STEM-disciplines samen. Welke taak hoort bij wiskunde (M)?",
        "de verspreiding van het virus in kaart brengen met grafieken en voorspellingen",
        ["het vaccin ontwikkelen in een labo", "koelkasten bouwen om het vaccin koud te houden", "een app programmeren"],
        "Wetenschap ontwikkelt het vaccin, technologie houdt het koel, wiskunde rekent de verspreiding uit.",
    ),
    beeldbij("grafiek-insecten", casus(
        "Lees de tekst en bekijk de grafiek.\n\nInsecten in gevaar (tekst geschreven voor deze oefening, verzonnen cijfers). Onderzoekers telden tien jaar lang insecten in een gemeente. Ze bekeken per groep welk deel van de soorten achteruitging. Bij de bijen ging 52 % van de soorten achteruit, bij de vlinders 47 %. Libellen deden het het best: maar 12 % van de soorten ging achteruit, omdat er de voorbije jaren veel poelen werden aangelegd. De onderzoekers wijzen naar drie oorzaken: minder bloemrijke bermen, bestrijdingsmiddelen en de klimaatverandering. Ingenieurs ontwierpen daarom een 'slimme berm': een sensor meet hoe droog de grond is en een pomp geeft water uit een regenput als het te droog wordt.",
        [
            tabel("Wat kun je afleiden uit de tekst en de grafiek?",
                  [("Bij de bijen gaat meer dan de helft van de soorten achteruit.", "Kun je afleiden"),
                   ("Libellen doen het beter dan kevers.", "Kun je afleiden"),
                   ("Bij de vlinders gaat bijna de helft van de soorten achteruit.", "Kun je afleiden"),
                   ("Er zijn meer soorten bijen dan soorten vlinders.", "Kun je niet afleiden"),
                   ("Over tien jaar zijn alle bijen verdwenen.", "Kun je niet afleiden")],
                  "Een percentage zegt welk deel achteruitgaat, niet hoeveel soorten er in totaal zijn. Een voorspelling voor later staat nergens.",
                  kolommen=["Kun je afleiden", "Kun je niet afleiden"]),
            invul("Bij de sprinkhanen ging 38 % van de soorten achteruit. Er werden 50 soorten sprinkhanen geteld. Hoeveel soorten gingen achteruit? Typ enkel het getal.",
                  ["19"], "38 % van 50 = 0,38 · 50 = 19 soorten."),
            mk("Waarom doen de libellen het in deze tekst beter?",
               "Er werden veel poelen aangelegd, waar libellen hun larven leggen.",
               ["Libellen eten bestrijdingsmiddelen.", "Libellen houden van droge bermen.", "Libellen werden niet geteld."],
               "Dat staat letterlijk in de tekst: 'omdat er de voorbije jaren veel poelen werden aangelegd'."),
            sorteer("Bij welke STEM-discipline hoort elk stukje van het project?",
                    ["Science", "Technology", "Engineering", "Mathematics"],
                    [["onderzoeken waarom insecten verdwijnen", "Science"], ["de percentages berekenen en in een grafiek zetten", "Mathematics"],
                     ["de slimme berm met sensor en pomp ontwerpen en bouwen", "Engineering"], ["een vochtsensor en een pomp gebruiken", "Technology"]],
                    "De maatschappelijke uitdaging (insecten beschermen) brengt alle STEM-disciplines samen."),
        ],
    )),
]


def ruim_op():
    """Haalt prenten weg die geen enkele vraag gebruikt (de beeldgenerator maakt er meer)."""
    nodig = {"aanzichten-figuur-2-oplossing.svg"}
    for v in H.values():
        for w in v:
            for x in (w["vragen"] if "casus" in w else [w]):
                if x.get("afbeelding_url"):
                    nodig.add(os.path.basename(x["afbeelding_url"]))
    for f in os.listdir(PUB):
        if f not in nodig:
            os.remove(os.path.join(PUB, f))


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
