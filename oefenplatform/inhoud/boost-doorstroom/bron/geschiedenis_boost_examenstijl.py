"""
Geschiedenis 🚀 Boost (2de graad, doorstroom en dubbele finaliteit): hoofdstukken in de stijl
van het echte examen van de Examencommissie (vakfiche geschiedenis 2DO/2DU 2027).

Kim, 3 december 2026: na het examen geschiedenis 1A bleek de echte examenstijl veel moeilijker
dan de leerstof op het platform: lange bronnen, zes bronnen tegelijk vergelijken ("bevestigen
bron 2 en 4 elkaar?"), kaarten waaruit je moet afleiden, beelden interpreteren (stap 3 van het
stappenplan) en vragen over betekenisgeving. Na Spark vroeg ze dat ook voor Boost en Beyond.

Dezelfde vier hoofdstukken komen bij boost-doorstroom en boost-dubbele-finaliteit (de vakfiches
2DO en 2DU hebben dezelfde leerstof, alleen andere gewichten).

Kaarten: eigen tekeningen op Natural Earth (publiek domein). Foto's: Wikimedia Commons, bron
in de uitleg. Prenten in public/examenvormen/geschiedenis-boost-examenstijl/.

Draaien: python3 inhoud/boost-doorstroom/bron/geschiedenis_boost_examenstijl.py
"""
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
sys.path.insert(0, os.path.join(HIER, "..", "..", "spark", "bron"))
from geschiedenis_examenvormen import tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus, tel  # noqa: E402
from geschiedenis_boost_bronnendossiers import D as DOSSIERS, V, K  # noqa: E402

UIT = os.path.join(HIER, "..", "geschiedenis-examenstijl.json")
MAP = "/examenvormen/geschiedenis-boost-examenstijl"
FOUT = "Drie stellingen zijn juist, één is fout. Welke stelling is FOUT?"
AFL = ["Kun je afleiden", "Kun je niet afleiden"]


def mk(vraag, juist, fout, uitleg):
    return {"type": "meerkeuze", "vraag": vraag, "opties": [juist] + fout, "antwoord": 0, "uitleg": uitleg}


BRON = {}
BRON.update({
    "alva-tirannie-allegorie": "Prent: anoniem, 1569, Rijksmuseum, Public domain",
    "arnolfini-van-eyck": "Jan van Eyck, 1434, National Gallery Londen, Public domain",
    "bruegel-boerenbruiloft": "Pieter Bruegel de Oude, ± 1567, Kunsthistorisches Museum Wenen, Public domain",
    "coalbrookdale-bij-nacht": "Philip James de Loutherbourg, 1801, Science Museum Londen, Public domain",
    "david-michelangelo": "Foto: Jörg Bittner Unna, CC BY 3.0, Wikimedia Commons",
    "de-bry-columbus-aankomst": "Theodor de Bry, 1594, ingekleurd, Public domain",
    "de-bry-wreedheden-las-casas": "Theodor de Bry, 1598, Public domain",
    "gilles-li-muisis-pest-doornik": "Kroniek van Gilles li Muisis, ± 1350, Koninklijke Bibliotheek Brussel, Public domain",
    "gotisch-interieur-amiens": "Foto: Wikimedia Commons, CC BY-SA",
    "groeningemonument-kortrijk": "Foto: Wikimedia Commons, CC BY-SA",
    "jeruzalem-1099-miniatuur": "Miniatuur, 14de eeuw, Public domain",
    "karel-de-grote-denarius": "Foto: Public domain, Wikimedia Commons",
    "kinderarbeid-mijn-1842": "Gravure uit het Britse mijnrapport van 1842, Public domain",
    "kortrijkse-kist": "Foto: Bernard Pauwels, Stad Kortrijk, CC BY-SA 4.0, Wikimedia Commons",
    "lam-gods-gent": "Jan en Hubert van Eyck, 1432, Sint-Baafskathedraal Gent, Public domain",
    "lodewijk-xiv-rigaud": "Hyacinthe Rigaud, 1701, Louvre, Public domain",
    "romaans-schip-doornik": "Foto: Wikimedia Commons, CC BY-SA",
    "rubens-kruisoprichting": "Peter Paul Rubens, 1610 – 1611, Onze-Lieve-Vrouwekathedraal Antwerpen, Public domain",
    "suleyman-titiaan": "Melchior Lorck, 1559, Public domain",
    "tapijt-van-bayeux-gevecht": "Tapijt van Bayeux, 11de eeuw, Public domain",
    "tapijt-van-bayeux-harold": "Tapijt van Bayeux, 11de eeuw, Public domain",
    "versailles-spiegelzaal": "Foto: Wikimedia Commons",
})
_KRED = os.path.join(HIER, "geschiedenis_boost_fotobronnen.json")
if os.path.exists(_KRED):
    BRON.update(json.load(open(_KRED, encoding="utf-8")))


def prent(naam, vraag):
    vraag["afbeelding_url"] = f"{MAP}/{naam}.webp"
    if naam in BRON:
        vraag["uitleg"] = (vraag.get("uitleg") or "") + f" ({BRON[naam]}.)"
    return vraag


def kaart(naam, vraag):
    vraag["afbeelding_url"] = f"{MAP}/kaart-{naam}.webp"
    return vraag


H = {}

# ---------------------------------------------------------------------------
H["Examenstijl — Kaarten lezen"] = [
    kaart("frankisch-rijk", sorteer(
        "Bekijk de kaart van de groei van het Frankische Rijk. Wanneer hoorde dit gebied (voor het eerst) bij het rijk?",
        ["481", "511", "768", "814"],
        [["Doornik", "481"], ["Parijs", "511"], ["Aquitanië (zuidwesten van Frankrijk)", "511"], ["de Provence, aan de Middellandse Zee", "768"], ["Saksen (rond Verden)", "814"], ["Rome", "814"]],
        "Lees de legende: hoe donkerder, hoe vroeger. Het rijk begon klein rond Doornik, de hoofdstad van Clovis. Onder Clovis kwam bijna heel Gallië erbij. Karel de Grote veroverde Saksen en het noorden van Italië met Rome.",
    )),
    kaart("frankisch-rijk", mk(
        "Bekijk opnieuw de kaart van het Frankische Rijk. " + FOUT,
        "Het Frankische Rijk groeide van oost naar west: het begon in Duitsland.",
        ["Het rijk begon in het gebied van het huidige België en Noord-Frankrijk.", "Onder Karel de Grote groeide het rijk vooral naar het oosten en het zuiden.", "Aken lag pas in 768 binnen het rijk, Doornik al in 481."],
        "Het donkerste gebied (481) ligt rond Doornik, in het huidige België en Noord-Frankrijk. Het rijk groeide naar het zuiden en daarna naar het oosten.",
    )),
    kaart("verdun", keuze(
        "Bekijk de kaart van het Verdrag van Verdun (843). Het rijk werd verdeeld in [[*drie|twee|vier]] delen. Deel 1 werd later [[*Frankrijk|Duitsland|Italië]], deel 3 werd later [[*Duitsland|Frankrijk|Spanje]]. Het middenrijk (deel 2) liep van de Noordzee tot [[*Rome|Parijs|Barcelona]]. De Schelde werd de grens tussen deel 1 en deel 2: daardoor lag Vlaanderen [[*in het westelijke deel|in het middenrijk|in het oostelijke deel]].",
        "Na Verdun kregen de drie kleinzonen van Karel de Grote elk een deel. West-Francië werd later Frankrijk, Oost-Francië werd later Duitsland. Het lange middenrijk van Lotharius viel snel uiteen. Het graafschap Vlaanderen lag ten westen van de Schelde, dus in het Franse deel.",
    )),
    kaart("verdun", mk(
        "Is het Verdrag van Verdun een voorbeeld van territoriale eenheid of van verdeeldheid?",
        "Van verdeeldheid: het rijk van Karel de Grote werd in drie stukken gesplitst, volgens het Frankische erfrecht.",
        ["Van eenheid: alle Franken kregen één koning.", "Van eenheid: het rijk werd groter.", "Geen van beide: er veranderde niets."],
        "Volgens het Frankische erfrecht werd het rijk verdeeld onder alle zonen. Daardoor verzwakte de koninklijke macht telkens weer.",
    )),
    kaart("karel-eu", tabel(
        "Vergelijk de kaart van het rijk van Karel de Grote met de grenzen van vandaag. Welke huidige landen lagen (bijna) helemaal binnen het rijk?",
        [("Frankrijk", "helemaal"), ("België", "helemaal"), ("Nederland", "helemaal"), ("Spanje", "gedeeltelijk"), ("Italië", "gedeeltelijk"), ("Verenigd Koninkrijk", "niet"), ("Polen", "niet")],
        "Frankrijk, België, Nederland, Zwitserland en Oostenrijk lagen bijna helemaal binnen het rijk. Van Spanje alleen het uiterste noordoosten, van Italië alleen het noorden en midden. Groot-Brittannië en Polen hoorden er niet bij.",
        kolommen=["helemaal", "gedeeltelijk", "niet"],
    )),
    kaart("islam", sorteer(
        "Bekijk de kaart van de verspreiding van de islam. In welke fase werd dit gebied islamitisch?",
        ["tot 632", "632 – 661", "661 – 750"],
        [["Mekka en Medina", "tot 632"], ["Syrië met Damascus", "632 – 661"], ["Egypte", "632 – 661"], ["Perzië (Iran)", "632 – 661"], ["Noord-Afrika (Maghreb)", "661 – 750"], ["Spanje", "661 – 750"]],
        "Drie fasen: onder Mohammed het Arabisch Schiereiland, onder de eerste kaliefen Syrië, Egypte, Irak en Perzië, onder de Omajjaden Noord-Afrika, Spanje en het gebied tot aan de Indus.",
    )),
    kaart("islam", tabel(
        "Bekijk opnieuw de kaart van de verspreiding van de islam. Wat kun je afleiden uit de kaart, en wat niet?",
        [("De islam verspreidde zich vanuit het Arabisch Schiereiland.", "Kun je afleiden"),
         ("Rond 750 reikte het islamitische rijk van Spanje tot aan de Indus.", "Kun je afleiden"),
         ("Bij Poitiers kwam de opmars in West-Europa tot stilstand.", "Kun je afleiden"),
         ("Alle inwoners van de veroverde gebieden werden meteen moslim.", "Kun je niet afleiden"),
         ("De Arabieren veroverden de gebieden vooral met het zwaard.", "Kun je niet afleiden")],
        "Een kaart toont waar en wanneer een gebied onder islamitisch bestuur kwam. Of de inwoners moslim werden, en hoe, staat er niet op. In werkelijkheid bleven veel christenen en joden nog eeuwenlang hun geloof trouw.",
        kolommen=AFL,
    )),
    kaart("islam", mk(
        "Bekijk opnieuw de kaart. Met welke twee rijken grensde het islamitische rijk rond 750 in Europa?",
        "het Frankische Rijk en het Byzantijnse Rijk",
        ["het Romeinse Rijk en het Perzische Rijk", "het Ottomaanse Rijk en Engeland", "het Frankische Rijk en China"],
        "In het westen hielden de Franken de islamitische legers tegen (Poitiers, 732); in het oosten hield het Byzantijnse Rijk met Constantinopel stand.",
    )),
    kaart("kruistochten", volgorde(
        "Bekijk de kaart van de eerste kruistocht. Zet de plaatsen in de volgorde waarin de kruisvaarders er aankwamen.",
        ["Constantinopel (1096 – 1097)", "Dorylaeum (1097)", "Antiochië (1098)", "Jeruzalem (1099)"],
        "Volg de rode lijn en de jaartallen: de kruisvaarders verzamelden in Constantinopel, trokken door Klein-Azië, belegerden Antiochië en kwamen in 1099 in Jeruzalem aan.",
    )),
    kaart("kruistochten", mk(
        "Bekijk opnieuw de kaart. " + FOUT,
        "De kruisvaarders trokken vooral over zee rechtstreeks van Frankrijk naar Jeruzalem.",
        ["Veel kruisvaarders trokken over land door Midden-Europa en de Balkan.", "Het Byzantijnse Rijk lag tussen Europa en de islamitische gebieden.", "Sommige kruisvaarders staken vanuit Zuid-Italië over naar de Balkan."],
        "De rode volle lijn (over land) loopt door Midden-Europa, de Balkan en Klein-Azië. Alleen tussen Bari en de Balkan was er een stuk over zee.",
    )),
    kaart("pest", sorteer(
        "Bekijk de kaart van de pest. Wanneer bereikte de pest deze plaats?",
        ["1347 – 1348", "1349", "1350 – 1351"],
        [["Messina op Sicilië", "1347 – 1348"], ["Marseille", "1347 – 1348"], ["Parijs", "1347 – 1348"], ["Doornik", "1349"], ["Trondheim in Noorwegen", "1350 – 1351"]],
        "De pest kwam in 1347 met schepen uit de Krim naar Sicilië en verspreidde zich van daar naar het noorden. Hoe lichter de kleur, hoe later. (Kaart vereenvoudigd.)",
    )),
    kaart("pest", tabel(
        "Bekijk opnieuw de kaart van de pest. Wat kun je afleiden uit de kaart, en wat niet?",
        [("De pest verspreidde zich van het zuiden naar het noorden.", "Kun je afleiden"),
         ("De pest kwam met schepen langs de handelsroutes over zee.", "Kun je afleiden"),
         ("In vier jaar tijd bereikte de pest bijna heel Europa.", "Kun je afleiden"),
         ("Ongeveer een derde van de Europeanen stierf aan de pest.", "Kun je niet afleiden"),
         ("De pest werd verspreid door vlooien van ratten.", "Kun je niet afleiden")],
        "De kaart toont wanneer en langs welke weg de pest kwam. Het aantal doden en de oorzaak (vlooien) staan er niet op, ook al weet je dat uit andere bronnen.",
        kolommen=AFL,
    )),
    kaart("handel-ma", sorteer(
        "Bekijk de kaart van de handel in de late middeleeuwen. Van welk handelsnetwerk maakte deze stad deel uit?",
        ["Hanze", "Italiaanse steden", "allebei"],
        [["Lübeck", "Hanze"], ["Bergen", "Hanze"], ["Novgorod", "Hanze"], ["Venetië", "Italiaanse steden"], ["Genua", "Italiaanse steden"], ["Brugge", "allebei"]],
        "Brugge lag op het kruispunt: de Hanze bracht er producten uit het noorden en oosten, de Italianen producten uit de Middellandse Zee en Azië. Daarom werd Brugge een wereldmarkt.",
    )),
    kaart("handel-ma", mk(
        "Bekijk opnieuw de kaart. Welke conclusie kun je het best afleiden over de producten?",
        "Uit het noorden kwamen vooral grondstoffen en voedsel, uit het zuiden vooral luxeproducten uit Azië.",
        ["Uit het noorden kwamen vooral zijde en specerijen.", "Er werd alleen binnen elk land handel gedreven.", "Brugge kocht niets uit Engeland."],
        "Lees de labels: hout, pelzen, graan, vis en was uit het noorden; zijde, specerijen en aluin via de Middellandse Zee; wol uit Engeland.",
    )),
    kaart("ontdekkingsreizen", koppel(
        "Bekijk de kaart van de ontdekkingsreizen. Welke ontdekkingsreiziger hoort bij welke tocht?",
        [["Tocht 1 (1492)", "Christoffel Columbus"], ["Tocht 2 (1487 – 1488)", "Bartolomeu Dias"], ["Tocht 3 (1497 – 1498)", "Vasco da Gama"], ["Tocht 4 (1519 – 1522)", "Magellaan en Elcano"]],
        ["Marco Polo"],
        "Columbus voer naar het westen en kwam in de Caraïben aan. Dias rondde als eerste de Kaap de Goede Hoop. Da Gama bereikte via Afrika India (Calicut). De expeditie van Magellaan voer als eerste rond de wereld; Magellaan zelf sneuvelde onderweg.",
    )),
    kaart("ontdekkingsreizen", mk(
        "Bekijk opnieuw de kaart. Waarom zochten de Portugezen een zeeweg rond Afrika?",
        "Ze wilden rechtstreeks specerijen halen in India, zonder Arabische en Italiaanse tussenhandelaars.",
        ["Ze wilden Amerika ontdekken.", "Ze wilden de Middellandse Zee vermijden omdat die bevroren was.", "Ze wilden de pest ontvluchten."],
        "Tocht 3 eindigt in Calicut, een specerijenhaven in India. Over land en via de Middellandse Zee verdienden veel tussenhandelaars aan specerijen; een zeeweg maakte ze goedkoper.",
    )),
    kaart("driehoekshandel", koppel(
        "Bekijk de kaart van de driehoekshandel. Welke lading hoort bij elke pijl?",
        [["Pijl 1: van Europa naar Afrika", "wapens, textiel, glas en alcohol"], ["Pijl 2: van Afrika naar Amerika", "tot slaaf gemaakte Afrikanen"], ["Pijl 3: van Amerika naar Europa", "suiker, katoen, tabak en koffie"]],
        ["zijde en porselein"],
        "Europese schepen kochten met goedkope fabrieksproducten mensen in Afrika, verkochten hen als slaven in Amerika, en brachten producten van de plantages naar Europa.",
    )),
    kaart("driehoekshandel", mk(
        "Bekijk opnieuw de kaart van de driehoekshandel. " + FOUT,
        "De plantageproducten werden in Afrika verkocht.",
        ["Op elk deel van de reis vervoerden de schepen een lading.", "De handel verbond drie werelddelen rond de Atlantische Oceaan.", "De tot slaaf gemaakte Afrikanen werkten op plantages in Amerika."],
        "Pijl 3 loopt van Amerika naar Europa: suiker, katoen, tabak en koffie werden in Europa verkocht.",
    )),
    kaart("karel-v", tabel(
        "Bekijk de kaart van het rijk van Karel V en vergelijk met de grenzen van vandaag. Welke huidige landen hoorden (bijna) helemaal bij zijn gebieden?",
        [("Spanje", True), ("België", True), ("Nederland", True), ("Frankrijk", False), ("Portugal", False)],
        "Karel V erfde Spanje (met Napels, Sicilië en de kolonies) en de Nederlanden (België, Nederland, Luxemburg). Zijn broer Ferdinand bestuurde de Oostenrijkse gebieden, die ook Habsburgs waren. Frankrijk en Portugal hoorden er niet bij.",
        kolommen=["hoorde erbij", "hoorde er niet bij"],
    )),
    kaart("karel-v", mk(
        "Bekijk opnieuw de kaart van het rijk van Karel V. Waarom voelde de Franse koning zich bedreigd?",
        "Frankrijk was aan bijna alle kanten omringd door gebieden van Karel V.",
        ["Karel V had Parijs veroverd.", "Karel V was koning van Frankrijk.", "Frankrijk lag op een eiland."],
        "Spanje in het zuiden, de Nederlanden en het Heilige Roomse Rijk in het noorden en oosten, Milaan in Italië: Frankrijk zat ingeklemd. Daarom zocht Frans I steun bij de Ottomaanse sultan.",
    )),
    kaart("reformatie", sorteer(
        "Bekijk de kaart van de godsdiensten rond 1600. Welke godsdienst was er het sterkst?",
        ["lutheranisme", "calvinisme", "anglicanisme", "katholicisme"],
        [["Zweden en Denemarken", "lutheranisme"], ["Noord-Duitsland met Wittenberg", "lutheranisme"], ["Engeland", "anglicanisme"], ["Schotland", "calvinisme"], ["Genève", "calvinisme"], ["Spanje en Italië", "katholicisme"]],
        "Het lutheranisme verspreidde zich vanuit Wittenberg in Noord-Duitsland en Scandinavië. Het calvinisme vanuit Genève naar onder meer Schotland, de Noordelijke Nederlanden en delen van Frankrijk. In Engeland ontstond de anglicaanse kerk. Het zuiden bleef katholiek.",
    )),
    kaart("nederlanden-1648", keuze(
        "Bekijk de kaart van de Nederlanden na de Vrede van Münster (1648). Het noorden werd de [[*Republiek der Verenigde Provinciën|Spaanse Nederlanden|Franse Republiek]] en was [[*onafhankelijk|Spaans|Oostenrijks]]. Antwerpen lag in [[*de Spaanse Nederlanden|de Republiek|Frankrijk]]. Omdat de Republiek de Schelde [[*afsloot|uitdiepte|aan Spanje gaf]], verloor Antwerpen zijn rol als wereldhaven aan [[*Amsterdam|Brugge|Gent]].",
        "Met de Vrede van Münster erkende Spanje de onafhankelijkheid van de Republiek. De Zuidelijke Nederlanden bleven Spaans. De monding van de Schelde lag in de Republiek, die ze sloot voor schepen naar Antwerpen.",
    )),
    kaart("gb-industrie", tabel(
        "Bekijk de kaart van Groot-Brittannië rond 1800. Wat kun je afleiden uit de kaart, en wat niet?",
        [("De nijverheidssteden liggen dicht bij de steenkoolvelden.", "Kun je afleiden"),
         ("Kanalen verbonden de steden met de havens.", "Kun je afleiden"),
         ("Ruwe katoen kwam binnen via Liverpool.", "Kun je afleiden"),
         ("Kinderen werkten in de mijnen.", "Kun je niet afleiden"),
         ("Groot-Brittannië had de meeste uitvinders van Europa.", "Kun je niet afleiden")],
        "Afleiden kan alleen wat op de kaart staat: de ligging van steenkool, steden, kanalen, havens en de pijlen van de handel.",
        kolommen=AFL,
    )),
    kaart("ottomaans-habsburg", mk(
        "Bekijk de kaart van Europa rond 1550. " + FOUT,
        "Het Ottomaanse Rijk lag helemaal buiten Europa.",
        ["Het Ottomaanse Rijk grensde in Hongarije aan de gebieden van de Habsburgers.", "Wenen lag dicht bij de grens met het Ottomaanse Rijk.", "Het Ottomaanse Rijk lag rond het oosten van de Middellandse Zee."],
        "Het Ottomaanse Rijk omvatte de hele Balkan en een groot deel van Hongarije, dus ook een groot stuk van Europa.",
    )),
]


# ---------------------------------------------------------------------------
def dossier(d):
    delen = [f"Historische vraag: {d['titel']}", d["context"]]
    prent_van = {}
    for b in d["bronnen"]:
        n = int(b["kop"].split()[-1])
        kop = f"{b['kop']}. {b['meta']}"
        if "beeld" in b:
            prent_van[n] = b["beeld"].rsplit(".", 1)[0].lower()
        if "kaart" in b:
            prent_van[n] = "kaart-dossier-" + b["kaart"].replace("_", "-")
        if b.get("tekst"):
            delen.append(kop + "\n“" + b["tekst"] + "”" + (" (De afbeelding staat bij een vraag over deze bron.)" if "beeld" in b else ""))
        else:
            delen.append(kop + " (De afbeelding staat bij de vraag over deze bron.)")
    getoond = set()

    def zet_prent(vraag, n):
        naam = prent_van[n]
        vraag["afbeelding_url"] = f"{MAP}/{naam}.webp"
        vraag["vraag"] = f"De afbeelding is bron {n}. " + vraag["vraag"]
        if naam in BRON:
            vraag["uitleg"] = (vraag.get("uitleg") or "") + f" ({BRON[naam]}.)"
        getoond.add(n)

    def met_prent(vraag):
        nrs = set(int(x) for x in re.findall(r"bron (\d)", vraag["vraag"], re.I))
        kaarten = [n for n, naam in prent_van.items() if naam.startswith("kaart-")]
        if len(nrs) == 1 and (n := nrs.pop()) in prent_van:
            zet_prent(vraag, n)
        elif not nrs and kaarten and re.search(r"\bkaart\b", vraag["vraag"], re.I):
            zet_prent(vraag, kaarten[0])
        return vraag

    lijst = list(d["vragen"])
    if d["nr"] in V:
        lijst.insert(len(lijst) - 1, ("sleep", "Vergelijk de bronnen twee aan twee. Bevestigen ze elkaar of spreken ze elkaar tegen over dit punt?", K, V[d["nr"]]))
    vragen = []
    for q in lijst:
        soort = q[0]
        if soort == "mc":
            v = mk(q[1], q[2][0], q[2][1:], "Juist: " + q[2][0] + " Kijk altijd wie de bron maakte, wanneer en waarom.")
        elif soort == "dd":
            juist = [m.split("|")[0] for m in re.findall(r"\{([^}]*)\}", q[2])]
            zin = re.sub(r"\{([^}]*)\}", lambda m: "[[*" + m.group(1) + "]]", q[2])
            v = keuze(zin, "Juist: " + ", ".join(juist) + ".")
        elif soort == "sleep":
            rijen = [(r, q[2][i]) for r, i in q[3]]
            v = tabel(q[1], rijen, " ".join(f"{r}: {q[2][i]}." for r, i in q[3]), kolommen=list(q[2]))
        elif soort == "open":
            model = " ".join(c.rsplit(" (", 1)[0] for c in q[3])
            punten = " ".join(f"• {c}" for c in q[3])
            v = open_(q[1] + f" ({q[2]} punten)", model,
                      ["Standpunt: ...", "Argument 1 (bron ...): ...", "Argument 2 (bron ...): ...", "Betrouwbaarheid / waarom schrijft de maker zo: ..."],
                      uitleg="Zo verdeel je de punten: " + punten)
        vragen.append(met_prent(v))
    for n in sorted(set(prent_van) - getoond):
        vrij = [v for v in vragen if "afbeelding_url" not in v]
        doel = next((v for v in vrij if v["type"] != "open" and str(n) in re.findall(r"bron (\d)", v["vraag"] + " ".join(v.get("rijen", [])), re.I)), None)
        doel = doel or next((v for v in vrij if v["type"] == "open"), None)
        if doel:
            zet_prent(doel, n)
    return casus("\n\n".join(delen), vragen)


H["Examenstijl — Bronnen vergelijken"] = [dossier(d) for d in DOSSIERS]

# ---------------------------------------------------------------------------
STAP3 = "Stap 3 van het stappenplan: bepaal het onderwerp, het doelpubliek en de bedoeling."
H["Examenstijl — Kunst en beeldvorming"] = [
    prent("romaans-schip-doornik", mk(
        "Dit is het middenschip van de kathedraal van Doornik (12de eeuw). Tot welke stijl behoort het?",
        "romaans: dikke muren, ronde bogen, kleine vensters",
        ["gotisch: spitsbogen en grote glasramen", "renaissance: zuilen zoals bij de Grieken", "barok: veel goud en beweging"],
        "Ronde bogen, zware pijlers en dikke muren met kleine vensters: de muren dragen het gewicht van het gewelf. Dat is romaans.",
    )),
    prent("gotisch-interieur-amiens", keuze(
        "Dit is het middenschip van de kathedraal van Amiens (13de eeuw). De stijl is [[*gotisch|romaans|barok]]. Je herkent dat aan de [[*spitsbogen|ronde bogen|koepels]] en de [[*grote glasramen|kleine vensters|muurschilderingen]]. Het gebouw is heel [[*hoog|laag|breed]], om de gelovigen naar [[*de hemel en God|de koning|de stad]] te laten opkijken. Steunberen aan de buitenkant dragen het gewicht, zodat de muren [[*dunner|dikker]] kunnen zijn.",
        "In de gotiek wordt het gewicht van het gewelf naar buiten afgeleid via luchtbogen en steunberen. Zo kunnen de muren hoger en dunner worden, met veel licht.",
    )),
    tabel(
        "Romaans of gotisch? Kruis aan.",
        [("ronde bogen", "romaans"), ("spitsbogen", "gotisch"), ("dikke muren, kleine vensters", "romaans"), ("luchtbogen en steunberen", "gotisch"), ("veel licht door glas-in-loodramen", "gotisch"), ("zwaar en gesloten, als een burcht van God", "romaans")],
        "Romaans (± 1000 – 1150): zwaar, rond, donker. Gotisch (vanaf ± 1150): hoog, spits, licht.",
        kolommen=["romaans", "gotisch"],
    ),
    prent("lam-gods-gent", keuze(
        "Dit is het Lam Gods van Jan en Hubert van Eyck (1432) in de Sint-Baafskathedraal in Gent. " + STAP3 + " Onderwerp: [[*een religieus onderwerp: de aanbidding van het Lam, symbool van Christus|het dagelijkse leven van boeren|een veldslag]]. Doelpubliek: [[*gelovigen in de kerk|de soldaten van de koning|kinderen op school]]. Bedoeling: [[*het geloof bevestigen en schoonheid creëren|bekritiseren|entertainen]]. De Vlaamse primitieven schilderden heel [[*realistisch en gedetailleerd|vaag en schetsmatig|abstract]], met [[*olieverf|houtskool|waterverf]].",
        "Het altaarstuk stond in een kerk en toonde de gelovigen het verhaal van de verlossing. De Van Eycks gebruikten olieverf in dunne laagjes, waardoor ze elk detail en elke glans konden schilderen.",
    )),
    prent("arnolfini-van-eyck", mk(
        "Dit is het portret van het echtpaar Arnolfini door Jan van Eyck (Brugge, 1434). Giovanni Arnolfini was een rijke Italiaanse koopman in Brugge. Wat leer je hieruit over de samenleving?",
        "Rijke burgers lieten zich nu ook schilderen, in hun eigen huis, met dure spullen die hun rijkdom tonen.",
        ["Alleen koningen en heiligen werden geschilderd.", "Brugge was een arme boerenstad.", "Kunstenaars schilderden alleen voor de Kerk."],
        "Het bontmantel, de kroonluchter, de spiegel en de sinaasappels (duur, uit het zuiden) tonen rijkdom. Brugge was een internationale handelsstad met rijke kooplieden uit heel Europa.",
    )),
    prent("david-michelangelo", tabel(
        "Dit is de David van Michelangelo (Florence, 1501 – 1504). Waarom behoort dit beeld tot de renaissance? Kruis de juiste kenmerken aan.",
        [("Het beeld is gemaakt naar het voorbeeld van Griekse en Romeinse beelden.", True), ("De mens is anatomisch juist en natuurlijk afgebeeld.", True), ("Het beeld is plat en stijf, zonder diepte.", False), ("De mens staat centraal: zijn kracht en schoonheid worden getoond.", True), ("Het beeld is gemaakt van brons en goud.", False)],
        "De renaissance ('wedergeboorte') grijpt terug naar de klassieke oudheid. Het naakte lichaam, het contrapposto (gewicht op één been) en de aandacht voor spieren en aders tonen het humanistische mensbeeld.",
        kolommen=["juist kenmerk", "geen kenmerk"],
    )),
    prent("rubens-kruisoprichting", keuze(
        "Dit is De kruisoprichting van Peter Paul Rubens (1610 – 1611) in de kathedraal van Antwerpen. De stijl is [[*barok|gotisch|romaans]]. Je ziet veel [[*beweging en spierkracht|rust en stilte|geometrische vormen]], een sterke [[*diagonaal|horizontale lijn|cirkel]] en scherp contrast tussen [[*licht en donker|groot en klein]]. Het werk hing in een katholieke kerk kort na de Beeldenstorm. De bedoeling was [[*de gelovigen raken en het katholieke geloof versterken|de protestanten steunen|het dagelijkse leven tonen]]: kunst in dienst van de [[*Contrareformatie|Reformatie|Verlichting]].",
        "Barokkunst wil emoties opwekken. Na de Beeldenstorm wilde de Katholieke Kerk met indrukwekkende kunst de gelovigen terugwinnen: dat is de Contrareformatie.",
    )),
    prent("bruegel-boerenbruiloft", keuze(
        "Dit is De boerenbruiloft van Pieter Bruegel de Oude (± 1567). " + STAP3 + " Onderwerp: [[*het alledaagse leven van boeren|een veldslag|een heilige]]. Bruegel schilderde dit voor [[*rijke burgers en verzamelaars in de stad|de boeren zelf|de paus]]. Een mogelijke bedoeling: [[*entertainen en informeren over het leven op het platteland|bekritiseren van de koning|praktisch gebruiken als altaarstuk]].",
        "Bruegel schilderde het boerenleven voor rijke stedelingen, die het grappig en leerrijk vonden. Daardoor is het ook een bron over het platteland in de 16de eeuw.",
    )),
    prent("lodewijk-xiv-rigaud", tabel(
        "Dit is het portret van Lodewijk XIV door Hyacinthe Rigaud (1701). Welk element ondersteunt de bedoeling 'de macht van de koning verheerlijken'?",
        [("de mantel met gouden lelies, het symbool van de Franse koningen", True), ("de scepter en het zwaard", True), ("de hoge, rijke zuil en het zware gordijn", True), ("de koning kijkt neer op de toeschouwer", True), ("de kleine boer op de achtergrond", False)],
        "Alles in het portret toont macht: de kroningsmantel, scepter, zwaard, kroon, de pose. Er staat geen boer op het schilderij.",
        kolommen=["ondersteunt de bedoeling", "staat er niet op"],
    )),
    prent("versailles-spiegelzaal", mk(
        "Dit is de Spiegelzaal van het paleis van Versailles (1678 – 1684). Op het plafond staan schilderingen van de overwinningen van Lodewijk XIV. Wat was de belangrijkste bedoeling van deze zaal?",
        "De macht en rijkdom van de koning tonen aan buitenlandse gezanten en aan de adel.",
        ["Een gezellige woonkamer voor de koning maken.", "Spiegels verkopen aan de bezoekers.", "De boeren een plaats geven om te feesten."],
        "Spiegels waren toen peperduur. De zaal moest bezoekers overweldigen: wie hier ontvangen werd, zag de macht van de Zonnekoning.",
    )),
    prent("tapijt-van-bayeux-harold", keuze(
        "Dit is een scène uit het tapijt van Bayeux: 'Harold rex interfectus est' (koning Harold werd gedood). Het tapijt werd waarschijnlijk besteld door bisschop Odo, [[*de halfbroer van Willem de Veroveraar|de broer van Harold|de paus]]. Het vertelt het verhaal vanuit het perspectief van [[*de Normandiërs|de Angelsaksen|de Vikingen]]. Daarom toont het Harold als [[*een eedbreker die zijn straf krijgt|een held|een heilige]].",
        "Het tapijt begint met Harold die een eed zweert aan Willem en eindigt met zijn dood. Zo rechtvaardigt het de verovering door Willem.",
    )),
    prent("de-bry-wreedheden-las-casas", mk(
        "Deze gravure van Theodor de Bry (1598) hoorde bij een vertaling van het boek van Las Casas. Ze toont Spanjaarden die inheemse mensen mishandelen. Welke historische beeldvorming verspreidden zulke prenten in protestantse landen?",
        "de 'Zwarte Legende': Spanje als wreed en fanatiek",
        ["Spanje als beschermer van de inheemse volken", "Amerika als leeg en onbewoond land", "de protestanten als veroveraars van Amerika"],
        "De Bry was protestant en werkte in Frankfurt. Zijn prenten maakten de Spaanse wreedheden in heel Europa bekend, en voedden het negatieve beeld van het katholieke Spanje.",
    )),
    prent("gilles-li-muisis-pest-doornik", keuze(
        "Deze miniatuur uit de kroniek van Gilles li Muisis, abt in Doornik, toont de begrafenis van pestdoden in Doornik in 1349. Het is een [[*primaire|secundaire]] bron, gemaakt door [[*een tijdgenoot|een historicus van nu]]. Je ziet [[*veel doodskisten tegelijk|een feest|een veldslag]]. Het onderwerp is [[*de dood|liefde|het alledaagse leven op de markt]].",
        "Gilles li Muisis beschreef de pest in zijn eigen stad. Volgens hem stierven er duizenden inwoners.",
    )),
    prent("kinderarbeid-mijn-1842", mk(
        "Deze gravure komt uit een Brits regeringsrapport over de mijnen (1842). Kinderen trekken kolenwagens door smalle gangen. Wat was de bedoeling van de prent in het rapport?",
        "Informeren en bekritiseren: de parlementsleden tonen hoe zwaar kinderarbeid was, zodat er wetten kwamen.",
        ["Reclame maken voor werk in de mijnen.", "Decoreren: het rapport mooier maken.", "Tonen dat kinderen graag in de mijnen werkten."],
        "Na het rapport stemde het parlement in 1842 een wet die vrouwen en kinderen onder de 10 jaar verbood ondergronds te werken.",
    )),
    prent("groeningemonument-kortrijk", tabel(
        "Het Groeningemonument in Kortrijk (1906) herdenkt de Guldensporenslag van 1302. Wat zegt dit monument over 1302, en wat over 1906?",
        [("In 1302 vochten de Vlamingen met goedendags.", "over 1302"), ("Rond 1906 wilde men de Vlaamse identiteit in de verf zetten.", "over 1906"), ("De Vlaamse Beweging gebruikte de slag als symbool.", "over 1906"), ("De slag vond plaats bij Kortrijk.", "over 1302")],
        "Een monument is een bron over de tijd waarin het werd gemaakt, en over hoe men toen naar het verleden keek.",
        kolommen=["over 1302", "over 1906"],
    )),
    tabel(
        "Historische beeldvorming. Welke historische redeneerwijze gebruik je? Kruis aan.",
        [("Je legt een Arabische en een westerse bron over 1099 naast elkaar.", "meerdere perspectieven hanteren"),
         ("Je zegt dat de standbeelden van Columbus nu anders bekeken worden dan in 1900.", "continuïteit en verandering"),
         ("Je legt uit dat de pest leidde tot een tekort aan arbeiders en hogere lonen.", "oorzaak en gevolg"),
         ("Je toont dat 'alle Spanjaarden waren wreed' een te snelle uitspraak is.", "veralgemening analyseren")],
        "Historische redeneerwijzen helpen je om een beargumenteerd antwoord te geven op een historische vraag.",
        kolommen=["meerdere perspectieven hanteren", "continuïteit en verandering", "oorzaak en gevolg", "veralgemening analyseren"],
    ),
]

# ---------------------------------------------------------------------------
H["Examenstijl — Tijd, betekenis en vergelijken"] = [
    volgorde(
        "Zet deze scharnierpunten in de juiste volgorde.",
        ["einde van het West-Romeinse Rijk (476)", "kroning van Karel de Grote (800)", "uitvinding van de boekdrukkunst (± 1450)", "aankomst van Columbus in Amerika (1492)", "Franse Revolutie (1789)"],
        "476 en 1492 zijn de symbolische grenzen van de middeleeuwen; 1789 begint de hedendaagse tijd in de westerse periodisering.",
    ),
    mk(
        "Waarom laat men met de aankomst van Columbus in Amerika (1492) een nieuwe periode beginnen?",
        "Ze leidde tot een nieuw wereldbeeld, wereldhandel en kolonisatie: Europa kwam in contact met de hele wereld.",
        ["Op die dag veranderde het leven van iedereen in Europa meteen.", "Columbus was de eerste mens in Amerika.", "In 1492 eindigde het Romeinse Rijk."],
        "Een scharnierpunt is een symbolische datum. De verandering zelf ging geleidelijk, maar 1492 staat voor het begin van een nieuwe tijd met wereldwijde contacten.",
    ),
    tabel(
        "Beperkingen van de westerse periodisering. Is elke uitspraak juist of fout?",
        [("De periodes zijn gekozen vanuit de geschiedenis van West-Europa.", True), ("In China begonnen de 'middeleeuwen' ook in 476.", False), ("Op 1 januari 1493 voelden de mensen zich plots 'vroegmodern'.", False), ("Een begin- en einddatum van een periode is een symbolische keuze.", True), ("Voor de inheemse Amerikanen betekende 1492 iets heel anders dan voor Europeanen.", True)],
        "Periodisering is een hulpmiddel: historici selecteren kenmerken en gebeurtenissen. Ze geldt niet voor de hele wereld en veranderingen verlopen geleidelijk.",
    ),
    mk(
        "In het begin van de 13de eeuw schreef men in het Arabische Rijk al op papier, terwijl men in West-Europa nog vooral op perkament schreef. Hoe noem je dat?",
        "ongelijktijdigheid",
        ["gelijktijdigheid", "continuïteit", "chronologie"],
        "Op hetzelfde moment staan twee samenlevingen op een ander punt: dat is ongelijktijdigheid. Het papier kwam via de Arabieren uit China naar Europa.",
    ),
    sorteer(
        "In welk maatschappelijk domein hoort dit vooral thuis?",
        ["politiek", "economisch", "sociaal", "cultureel"],
        [["de Glorious Revolution in Engeland", "politiek"], ["de Hanze", "economisch"], ["de standensamenleving", "sociaal"], ["de gotische kathedraal", "cultureel"], ["het mercantilisme", "economisch"], ["de Reformatie", "cultureel"]],
        "Sommige onderwerpen horen in meerdere domeinen (de Reformatie had ook grote politieke gevolgen), maar hier gaat het om het belangrijkste domein.",
    ),
    tabel(
        "Onderzoekbaarheid. De historische vraag is: 'Waarom gingen mensen op ontdekkingstocht?' Aan welke criteria voldoet die vraag?",
        [("afbakening in tijd", False), ("afbakening in ruimte", False), ("afbakening binnen maatschappelijke domeinen", False), ("bestaan van bronnen", True)],
        "De vraag zegt niet welke mensen, wanneer en waar. Een betere vraag: 'Welke economische motieven hadden Portugese ontdekkingsreizigers tussen 1415 en 1500?'",
        kolommen=["voldoet", "voldoet niet"],
    ),
    mk(
        "Welke historische vraag is het best onderzoekbaar?",
        "Welke rol speelden Italiaanse handelaars in de handel van Brugge tussen 1300 en 1400?",
        ["Welke rol speelden de Arabieren in de internationale handel?", "Waren de mensen vroeger gelukkiger?", "Wat is de beste godsdienst?"],
        "Alleen die vraag is afgebakend in tijd (1300 – 1400), ruimte (Brugge) en domein (economisch), en er bestaan bronnen over.",
    ),
    tabel(
        "Vergelijk de middeleeuwse standensamenleving met de samenleving in het oude Egypte. Kruis aan.",
        [("Een kleine groep aan de top had de meeste macht en rijkdom.", "allebei"), ("Aan de top stond een farao die als god werd vereerd.", "alleen Egypte"), ("De samenleving was verdeeld in geestelijken, adel en derde stand.", "alleen middeleeuwen"), ("De meeste mensen waren boeren die belastingen of diensten moesten leveren.", "allebei")],
        "Beide samenlevingen waren gelaagd, met een kleine elite en veel boeren. Maar de opbouw verschilde.",
        kolommen=["allebei", "alleen Egypte", "alleen middeleeuwen"],
    ),
    tabel(
        "Vergelijk het absolutisme van Lodewijk XIV met dat van sultan Süleyman I. Kruis aan.",
        [("De vorst haalde zijn macht bij God.", "allebei"), ("De vorst liet zich omringen met pracht en praal.", "allebei"), ("Hoge ambtenaren waren vaak van lage afkomst en volledig afhankelijk van de vorst.", "allebei"), ("De oude adel werd aan het hof gelokt en zo onder controle gehouden.", "alleen Lodewijk XIV"), ("Christelijke jongens werden opgeleid tot soldaat of bestuurder.", "alleen Süleyman")],
        "Zie ook bronnendossier 7. Gelijkenissen én verschillen samen vormen een goede vergelijking.",
        kolommen=["allebei", "alleen Lodewijk XIV", "alleen Süleyman"],
    ),
    keuze(
        "Verlichte ideeën in de Belgische grondwet. 'Alle machten gaan uit van de Natie' is het idee van [[*volkssoevereiniteit|absolutisme|mercantilisme]], bekend van [[*Rousseau|Lodewijk XIV|Luther]]. De verdeling in wetgevende, uitvoerende en rechterlijke macht is de [[*scheiding der machten|standensamenleving|Reformatie]] van [[*Montesquieu|Voltaire|Locke]]. 'De Belgen zijn gelijk voor de wet' is [[*rechtsgelijkheid|rechtszekerheid|weerstandsrecht]].",
        "De Belgische grondwet van 1831 was een van de meest liberale van haar tijd en steunde op ideeën van de Verlichting.",
    ),
    mk(
        "Een tekst zegt: 'Een volk heeft het recht een koning die zijn plichten niet nakomt af te zetten.' Welk verlicht idee en welke filosoof horen daarbij?",
        "weerstandsrecht, John Locke",
        ["scheiding der machten, Montesquieu", "vooruitgangsoptimisme, Kant", "absolutisme, Bossuet"],
        "Locke schreef dat het volk een regering die de natuurlijke rechten (leven, vrijheid, bezit) schendt, mag afzetten. Dat inspireerde de Amerikaanse en de Franse Revolutie.",
    ),
    tabel(
        "Welke betekenis geeft deze groep aan de Guldensporenslag? Kruis aan.",
        [("Vlaamsgezinden in de 19de eeuw", "symbool van Vlaamse taal en identiteit"), ("de Franse koning in 1302", "een smadelijke nederlaag"), ("een historicus van nu", "een strijd om macht tussen graaf, steden en koning"), ("de Vlaamse regering, die op 11 juli feest viert", "symbool van Vlaamse taal en identiteit")],
        "Dezelfde gebeurtenis krijgt verschillende betekenissen, afhankelijk van wie ernaar kijkt en wanneer. Zie bronnendossier 4.",
        kolommen=["symbool van Vlaamse taal en identiteit", "een smadelijke nederlaag", "een strijd om macht tussen graaf, steden en koning"],
    ),
    keuze(
        "Lagen van identiteit. Een Antwerpenaar die trots is op Rubens, voelt dat vooral als deel van zijn [[*Vlaamse|Ottomaanse|Amerikaanse]] identiteit. Een moslim die trots is op de wetenschap in het Arabische Rijk, voelt dat vooral als deel van zijn [[*levensbeschouwelijke|sociaaleconomische]] identiteit. Een Italiaans-Amerikaan die Columbus viert, verbindt hem met zijn [[*afkomst|beroep|leeftijd]].",
        "Historische fenomenen geven mee vorm aan lagen van identiteit: Vlaams, Belgisch, westers of niet-westers, sociaaleconomisch en levensbeschouwelijk.",
    ),
    tabel(
        "Napoleon en de Franse tijd (1795 – 1814) lieten sporen na in onze streken die vandaag nog bestaan. Is elke uitspraak juist of fout?",
        [("de verdeling in provincies en gemeenten", True), ("het metrieke stelsel (meter, kilogram)", True), ("het burgerlijk wetboek (Code civil)", True), ("de feestdag van 11 juli", False)],
        "De Fransen voerden een centraal bestuur in met departementen (later provincies), het metrieke stelsel en het burgerlijk wetboek. 11 juli is een Vlaamse feestdag uit 1973.",
    ),
    mk(
        "Bij de pest in 1349 beschuldigde men in veel Duitse en Vlaamse steden de joden van het vergiftigen van de waterputten, en werden joden vermoord. Welke kenmerken van de middeleeuwse samenleving herken je?",
        "wij-zij-denken en vervolging van minderheden",
        ["verdraagzaamheid tegenover andere godsdiensten", "volkssoevereiniteit", "mercantilisme"],
        "In tijden van angst zocht men een zondebok. Joden waren een minderheid die vaak apart moest wonen en al door vooroordelen werd getroffen.",
    ),
]


def main():
    hoofdstukken = []
    for niveau in ("boost-doorstroom", "boost-dubbele-finaliteit"):
        hoofdstukken += [{"titel": t, "niveau": niveau, "vragen": v} for t, v in H.items()]
    with open(UIT, "w", encoding="utf-8") as f:
        json.dump({"hoofdstukken": hoofdstukken}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for t, v in H.items():
        print(f"{tel(v):3d}  {t}")
    print(f"{sum(tel(v) for v in H.values())} vragen per niveau -> {os.path.normpath(UIT)}")


if __name__ == "__main__":
    main()
