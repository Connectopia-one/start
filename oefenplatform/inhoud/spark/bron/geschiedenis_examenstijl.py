"""
Geschiedenis ✨ Spark: vier nieuwe hoofdstukken in de stijl van het echte examen.

Kim legde op 3 december 2026 met haar kinderen het examen geschiedenis 1A van de
Examencommissie af. Dat was veel moeilijker dan de leerstof op het platform:
kaarten met legendes en stellingen ("klik de enige foute stelling aan"), veel
bronnen tegelijk vergelijken, beelden interpreteren en leerstof die nog
ontbrak (Minoërs en Myceners, kolonisatie, Macedonië, Etrusken, Rome van
dichtbij). De kloofanalyse staat in de projectmap.

Deze hoofdstukken komen er als nieuwe hoofdstukken bij. Importeer ze met
Bulk-import op /beheer/vakken bij Geschiedenis. Ze bestaan nog niet, dus
"Bestaande vragen vervangen" maakt niet uit.

De kaarten zijn nagetekend in de stijl van het examen (Natural Earth, eigen
tekeningen) en staan met de foto's in public/examenvormen/geschiedenis-spark-examenstijl/.

Draaien: python3 inhoud/spark/bron/geschiedenis_examenstijl.py
"""
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from geschiedenis_examenvormen import tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus, tel  # noqa: E402

UIT = os.path.join(HIER, "..", "geschiedenis-examenstijl.json")
MAP = "/examenvormen/geschiedenis-spark-examenstijl"
FOUT = "Drie stellingen zijn juist, één is fout. Welke stelling is FOUT?"


def mk(vraag, juist, fout, uitleg):
    """Meerkeuze: het juiste antwoord eerst; het platform schudt de opties."""
    return {"type": "meerkeuze", "vraag": vraag, "opties": [juist] + fout, "antwoord": 0, "uitleg": uitleg}


BRON = {
    "achnaton-beeld": "Foto: Gary Todd from Xinzheng, China, CC0, Wikimedia Commons",
    "augustus-prima-porta": "Foto: Daderot, Public domain, Wikimedia Commons",
    "caesar-denarius-dict-perpetuo": "Foto: Andrew McCabe, CC BY 2.0, Wikimedia Commons",
    "etrusken-sarcofaag-echtgenoten": "Foto: Sailko, CC BY-SA 4.0, Wikimedia Commons",
    "farao-chefren-horusvalk": "Foto: Mustang Joe, CC0, Wikimedia Commons",
    "farao-sesostris-iii": "Foto: Marsupium, CC BY 4.0, Wikimedia Commons",
    "hatsjepsoet-tempel-deir-el-bahari": "Foto: Vyacheslav Argenberg, CC BY 4.0, Wikimedia Commons",
    "knossos-stierspringer-fresco": "Foto: Gleb Simonov, Public domain, Wikimedia Commons",
    "lucy-skelet": "Foto: Andrew from Cleveland, Ohio, USA, CC BY-SA 2.0, Wikimedia Commons",
    "masker-van-agamemnon": "Foto: Gleb Simonov, Public domain, Wikimedia Commons",
    "philippus-ii-gouden-stater": "Foto: Daderot, Public domain, Wikimedia Commons",
    "standaard-van-ur": "Foto: onbekend (Sumerisch, ca. 2600 v.C.), Public domain, Wikimedia Commons",
}


def prent(naam, vraag):
    """Een prent boven de vraag; bij een foto komt de bronvermelding achter de uitleg."""
    vraag["afbeelding_url"] = f"{MAP}/{naam}.webp"
    if naam in BRON:
        vraag["uitleg"] = (vraag.get("uitleg") or "") + f" ({BRON[naam]}.)"
    return vraag


def kaart(naam, vraag):
    return prent("kaart-" + naam, vraag)


H = {}

# ---------------------------------------------------------------------------
H["Examenstijl — Kaarten lezen"] = [
    kaart("migratie-drie", koppel(
        "Bekijk de kaart. Elk gekleurd gebied toont waar een soort mens leefde. Welke soort hoort bij elk gebied?",
        [["Gebied 1 (rood)", "homo sapiens"], ["Gebied 2 (bruin)", "neanderthaler"], ["Gebied 3 (geel)", "homo erectus"]],
        ["australopithecus"],
        "Gebied 1 ligt in Afrika en daar vertrekken de pijlen met jaartallen naar de hele wereld: dat is de homo sapiens, ontstaan in Afrika rond 200 000 jaar geleden. Gebied 2, alleen Europa en West-Azië, is de neanderthaler. Gebied 3, over Afrika, Zuid-Europa en Azië maar zonder Amerika en Australië, is de homo erectus. De australopithecus kwam nooit buiten Afrika.",
    )),
    kaart("migratie-drie", mk(
        "Bekijk opnieuw de kaart van de verspreiding van de mens. " + FOUT,
        "De neanderthaler leefde ook in Amerika en Australië.",
        ["De homo sapiens bereikte Amerika als laatste werelddeel.", "Alle soorten mensen kwamen oorspronkelijk uit Afrika.", "De homo sapiens bereikte Australië eerder dan Amerika."],
        "Het bruine gebied van de neanderthaler beperkt zich tot Europa en West-Azië. De pijlen van de homo sapiens met jaartallen tonen dat de homo sapiens Australië (± 50 000 jaar geleden) eerder bereikte dan Amerika (± 15 000 jaar geleden).",
    )),
    kaart("landbouw", keuze(
        "Bekijk de kaart over de landbouw. De landbouw begon in [[*de Vruchtbare Sikkel|West-Europa|Noord-Afrika]]. Hoe [[*lichter|donkerder]] de kleur, hoe later de landbouw er begon. De landbouw verspreidde zich van het [[*zuidoosten naar het noordwesten|noorden naar het zuiden|westen naar het oosten]].",
        "De donkerste kleur ligt in het Midden-Oosten, de Vruchtbare Sikkel. Hoe verder naar het noordwesten, hoe lichter de kleur en hoe later de landbouw er aankwam.",
    )),
    kaart("egypte", mk(
        "Bekijk de kaart van het oude Egypte. " + FOUT,
        "Opper-Egypte ligt in het noorden, aan de Middellandse Zee.",
        ["Bijna alle steden en tempels liggen langs de Nijl.", "De piramides van Gizeh liggen in Neder-Egypte.", "Abu Simbel ligt het verst naar het zuiden."],
        "De Nijl stroomt van het zuiden naar het noorden. Opper-Egypte ligt stroomopwaarts, dus in het zuiden. Neder-Egypte is de delta in het noorden.",
    )),
    kaart("mesopotamie", sorteer(
        "Bekijk de kaart van Mesopotamië. Kun je dit op de kaart zien of niet?",
        ["Zie je op de kaart", "Zie je niet op de kaart"],
        [["De steden liggen langs de Tigris en de Eufraat", "Zie je op de kaart"],
         ["Ur lag vroeger dichter bij de zee dan vandaag", "Zie je op de kaart"],
         ["Sumer lag in het zuiden, Assyrië in het noorden", "Zie je op de kaart"],
         ["In Ur werd het spijkerschrift uitgevonden", "Zie je niet op de kaart"],
         ["Babylon had de hoogste muren", "Zie je niet op de kaart"]],
        "Een kaart toont waar iets ligt. Wie iets uitvond of hoe hoog muren waren, staat er niet op. De stippellijn van de oude kustlijn toont dat de zee vroeger verder landinwaarts lag.",
    )),
    kaart("kolonies", sorteer(
        "Bekijk de kaart van de kolonies. Wie stichtte elke kolonie?",
        ["Feniciërs", "Grieken"],
        [["Carthago", "Feniciërs"], ["Gades", "Feniciërs"], ["Utica", "Feniciërs"], ["Massalia", "Grieken"], ["Byzantion", "Grieken"], ["Syracuse", "Grieken"]],
        "De Feniciërs zaten vooral in Noord-Afrika en Zuid-Spanje, de Grieken vooral in Zuid-Italië, op Sicilië, in Zuid-Frankrijk en rond de Zwarte Zee.",
    )),
    kaart("kolonies", mk(
        "Bekijk opnieuw de kaart van de kolonies. " + FOUT,
        "De kolonies lagen vooral diep in het binnenland.",
        ["Rond de Zwarte Zee lagen vooral Griekse kolonies.", "Op Sicilië hadden zowel Grieken als Feniciërs kolonies.", "Zowel Grieken als Feniciërs reisden over zee."],
        "Bijna alle kolonies op de kaart liggen aan de kust: de kolonisten kwamen over zee en leefden van handel over zee.",
    )),
    kaart("perzische-oorlogen", keuze(
        "Bekijk de kaart van de Perzische oorlogen. In 490 v.C. kwamen de Perzen [[*over zee|over land]] en vochten ze bij [[*Marathon|Thermopylae|Salamis]]. In 480 v.C. kwamen ze over land én over zee, via de [[*Hellespont|Nijl|Tiber]]. De zeeslag van 480 v.C. was bij [[*Salamis|Marathon|Plataea]].",
        "De pijl van 490 v.C. loopt over de Egeïsche Zee naar Marathon. In 480 v.C. trok het leger over de Hellespont door Thracië, terwijl de vloot langs de kust voer. Bij Salamis werd de Perzische vloot verslagen.",
    )),
    kaart("bonden", mk(
        "Bekijk de kaart van Griekenland in 431 v.C. Wat kun je afleiden?",
        "Athene was sterk op zee, Sparta was sterk op het land.",
        ["Sparta had alle eilanden en dus de grootste vloot.", "Athene had geen bondgenoten.", "Alle Griekse steden hoorden bij Sparta."],
        "De bondgenoten van Athene liggen op de eilanden en langs de kusten: Athene had de vloot. Sparta en zijn bondgenoten liggen op de Peloponnesos en in Midden-Griekenland, op het land.",
    )),
    kaart("alexander-tocht", volgorde(
        "Bekijk de tocht van Alexander. Zet de veldslagen in de volgorde waarin hij ze uitvocht.",
        ["Granikos (334 v.C.)", "Issos (333 v.C.)", "Gaugamela (331 v.C.)", "Hydaspes in India (326 v.C.)"],
        "Volg de route en de jaartallen: eerst Klein-Azië (Granikos, Issos), dan Mesopotamië (Gaugamela) en ten slotte India (Hydaspes).",
    )),
    kaart("diadochen", keuze(
        "Bekijk de kaart van het verdeelde rijk. Egypte kwam in handen van de [[*Ptolemaeën|Seleuciden|Antigoniden]]. Het grootste rijk was dat van de [[*Seleuciden|Ptolemaeën|Antigoniden]]. Macedonië werd bestuurd door de [[*Antigoniden|Ptolemaeën|Seleuciden]].",
        "Na de dood van Alexander in 323 v.C. verdeelden zijn generaals het rijk. De Seleuciden kregen het grote oosten, de Ptolemaeën Egypte, de Antigoniden Macedonië.",
    )),
    kaart("uitbreiding-rome", sorteer(
        "Bekijk de kaart van de groei van Rome. Wanneer werd dit gebied Romeins?",
        ["vóór 264 v.C.", "264 – 133 v.C.", "133 – 44 v.C.", "44 v.C. – 117 n.C."],
        [["Italië rond Rome", "vóór 264 v.C."], ["Sicilië", "264 – 133 v.C."], ["Griekenland", "264 – 133 v.C."], ["Gallië", "133 – 44 v.C."], ["Britannia", "44 v.C. – 117 n.C."], ["Egypte", "44 v.C. – 117 n.C."]],
        "Lees de legende: elke kleur is een periode. Rome veroverde eerst Italië, dan de gebieden rond de Middellandse Zee en pas daarna de verre gebieden.",
    )),
    kaart("hannibal", mk(
        "Bekijk de kaart van de tocht van Hannibal. Waarom koos hij de lange weg over land en niet de korte weg over zee?",
        "De zee rond Italië was in handen van Rome.",
        ["Carthago had geen schepen.", "Over land was de weg korter.", "Hij wilde eerst Griekenland veroveren."],
        "Op de kaart zie je dat Sicilië, Sardinië en Corsica al Romeins waren. Over zee zou Hannibal de Romeinse vloot tegenkomen.",
    )),
    kaart("wegen-limes", mk(
        "Bekijk de kaart van de wegen en de limes. " + FOUT,
        "De legerkampen lagen vooral in het midden van het rijk, rond Rome.",
        ["De grens volgde grotendeels de rivieren Rijn en Donau.", "Wegen verbonden Rome met alle delen van het rijk.", "Ten noorden van de limes woonden Germaanse volkeren."],
        "De legerkampen liggen aan de grens, langs de Rijn en de Donau: daar moest het rijk verdedigd worden.",
    )),
    kaart("steden", mk(
        "Bekijk de kaart van de grootste steden. Hoe groter de cirkel, hoe meer inwoners. " + FOUT,
        "De grote steden lagen vooral in het noorden, ver van de zee.",
        ["Rome was veruit de grootste stad.", "In het oosten lagen meer grote steden dan in het noorden.", "Londinium was een kleine stad."],
        "Bijna alle grote cirkels liggen rond de Middellandse Zee, vooral in het oosten. In het noorden staan alleen kleine cirkels.",
    )),
    kaart("rome-handel-180", mk(
        "Bekijk de kaart van het handelsnetwerk van Rome rond 180 n.C. Wat kun je afleiden: voerde Rome vooral in of vooral uit?",
        "Vooral in: graan, olie, wijn en grondstoffen kwamen van overal naar Rome.",
        ["Vooral uit: Rome verkocht zijn producten aan de provincies.", "Evenveel in als uit.", "Rome dreef geen handel."],
        "Alle handelsroutes lopen naar Rome, en de producten (graan, olijfolie, wijn, metaal) komen uit de provincies. Ook de blauwe pijlen van buiten het rijk wijzen naar binnen.",
    )),
    kaart("rome-handel-180", tabel(
        "Bekijk opnieuw de kaart van het handelsnetwerk en het kader met de kosten. Is elke uitspraak juist of fout?",
        [("Het rijk gaf meer uit dan het binnenkreeg.", True),
         ("Het leger kostte meer dan de spelen.", True),
         ("Egypte leverde vooral zijde.", False),
         ("Zijde en specerijen kwamen van buiten het rijk.", True)],
        "Het saldo is negatief: de uitgaven waren groter dan de inkomsten. Het leger (37,5 miljoen) kostte meer dan de spelen (26,25 miljoen). Egypte leverde graan; zijde en specerijen kwamen via het oosten van buiten het rijk.",
    )),
    kaart("amforen", mk(
        "Op deze kaart staat elke amfoor voor een vondst van amforen. " + FOUT,
        "De meeste amforen werden ver van het water gevonden.",
        ["De vondsten liggen vooral langs de kust en langs rivieren.", "Handel ging vaak over water.", "Ook op de bodem van de zee werden amforen gevonden."],
        "Bijna alle amforen staan langs de kust en de rivieren, en de scheepswrakken tonen vondsten op de zeebodem. Vervoer over water was goedkoper dan over land.",
    )),
    kaart("invallen", sorteer(
        "Bekijk de kaart van de invallen. Welk volk deed dit?",
        ["Visigoten", "Vandalen", "Hunnen", "Angelen en Saksen"],
        [["plunderde Rome in 410", "Visigoten"], ["nam Carthago in 439", "Vandalen"], ["trok naar Britannia", "Angelen en Saksen"], ["kwam het verst uit het oosten", "Hunnen"]],
        "Volg elke pijl en lees de jaartallen. De Hunnen kwamen uit de steppe in het oosten en duwden andere volkeren voor zich uit.",
    )),
    kaart("christendom", keuze(
        "Bekijk de kaart van de verspreiding van het christendom. Het christendom ontstond in [[*Jeruzalem|Rome|Athene]]. Rond 100 n.C. waren er vooral christenen in [[*het oosten van het rijk|het westen van het rijk|Germanië]]. Rond 300 n.C. was het christendom verspreid over [[*bijna het hele rijk|alleen Italië|alleen Egypte]].",
        "De donkerste kleur (rond 100 n.C.) ligt in het oosten, rond Jeruzalem, Antiochië en Klein-Azië. De lichtere kleur (rond 300 n.C.) bedekt bijna het hele rijk.",
    )),
]

# ---------------------------------------------------------------------------
def vergelijk(intro, bronnen, paren, uitleg, extra=None):
    """Een casus met genummerde bronnen en een tabel: bevestigen elkaar of spreken elkaar tegen."""
    tekst = intro + "\n\n" + "\n\n".join(f"Bron {i}. {b}" for i, b in enumerate(bronnen, 1))
    vragen = [tabel("Vergelijk de bronnen. Bevestigen ze elkaar of spreken ze elkaar tegen?",
                    paren, uitleg, kolommen=["Bevestigen elkaar", "Spreken elkaar tegen"])]
    vragen += extra or []
    return casus(tekst, vragen)


H["Examenstijl — Bronnen vergelijken"] = [
    vergelijk(
        "Onderwerp: wie bouwde de piramides van Gizeh?",
        ["De Griekse schrijver Herodotos (± 440 v.C., 2000 jaar na de bouw) schreef dat farao Cheops 100 000 mannen dwong om twintig jaar aan zijn piramide te werken.",
         "Archeologen vonden bij de piramides een dorp van arbeiders met bakkerijen, brouwerijen en ziekenzorg: gebroken botten van arbeiders waren goed verzorgd.",
         "Naast de piramides liggen graven van arbeiders met grafgiften, voor de eeuwigheid. Slaven kregen zo'n graf niet.",
         "Een Hollywoodfilm uit 1956 toont slaven die met zwepen worden voortgedreven bij de bouw van een piramide."],
        [("Bron 2 en bron 3", "Bevestigen elkaar"), ("Bron 1 en bron 2", "Spreken elkaar tegen"), ("Bron 1 en bron 4", "Bevestigen elkaar"), ("Bron 3 en bron 4", "Spreken elkaar tegen")],
        "Bron 2 en 3 zijn archeologische vondsten die tonen dat de arbeiders verzorgd en geëerd werden. Bron 1 en 4 spreken van dwang en slaven. Herodotos schreef 2000 jaar later, de film is fictie.",
        [mk("Welke bron is het minst betrouwbaar om te weten hoe de piramides gebouwd werden?",
            "Bron 4, want een film is fictie en werd duizenden jaren later gemaakt.",
            ["Bron 2, want archeologen kunnen zich vergissen.", "Bron 3, want graven zeggen niets.", "Alle bronnen zijn even betrouwbaar."],
            "Een film wil vooral boeien. Archeologische vondsten uit de tijd zelf (bron 2 en 3) zijn primaire bronnen.")],
    ),
    vergelijk(
        "Onderwerp: de slag bij Kadesj (± 1274 v.C.) tussen Egypte en de Hettieten.",
        ["Op de tempelmuren van Ramses II staat dat de farao de Hettieten helemaal alleen versloeg, als een god.",
         "Hettitische kleitabletten melden dat koning Muwatalli de Egyptenaren terugdreef en het gebied rond Kadesj hield.",
         "Na de slag bleef Kadesj in Hettitische handen.",
         "Een paar jaar later sloten Egypte en de Hettieten een vredesverdrag, als gelijken. Het verdrag bestaat in beide talen."],
        [("Bron 1 en bron 2", "Spreken elkaar tegen"), ("Bron 2 en bron 3", "Bevestigen elkaar"), ("Bron 1 en bron 3", "Spreken elkaar tegen")],
        "Ramses (bron 1) en de Hettieten (bron 2) claimen allebei de overwinning. Bron 3 sluit aan bij de Hettitische versie: Kadesj bleef van hen.",
        [keuze("Bron 1 is [[*propaganda|een neutraal verslag|een wetenschappelijk artikel]]: de farao wilde zich laten [[*verheerlijken|bekritiseren|vergeten]].",
               "Een tempelmuur van de farao zelf toont wat hij wilde dat mensen geloofden. Bron 4 toont dat er eigenlijk geen echte winnaar was.")],
    ),
    vergelijk(
        "Onderwerp: de Etruskische vrouw.",
        ["De Griekse schrijver Theopompos (4de eeuw v.C.) schreef dat Etruskische vrouwen 'zich niet schaamden', met mannen dronken en aan tafel lagen.",
         "Op de 'sarcofaag van de echtgenoten' liggen een man en een vrouw samen aan een feestmaal, even groot en vriendelijk lachend.",
         "Op Etruskische grafschriften staat vaak de eigen voornaam van de vrouw, en die van haar moeder.",
         "Een Griekse vrouw uit een rijke familie at niet samen met de mannen aan het banket."],
        [("Bron 1 en bron 2", "Bevestigen elkaar"), ("Bron 2 en bron 3", "Bevestigen elkaar"), ("Bron 1 en bron 4", "Bevestigen elkaar")],
        "Bron 1 en 2 tonen allebei vrouwen aan tafel. Bron 2 en 3 tonen dat de vrouw een eigen plaats had. Bron 1 en 4 zijn het eens dat Etruskische en Griekse vrouwen anders leefden. Wat verschilt, is het oordeel: Theopompos vindt het schandalig.",
        [mk("Waarom is bron 1 eenzijdig?",
            "Theopompos was een Griek die de Etrusken beoordeelde met de normen van zijn eigen cultuur.",
            ["Theopompos was zelf een Etrusk.", "Theopompos leefde 2000 jaar later.", "Bron 1 is een voorwerp en geen tekst."],
            "Standplaatsgebondenheid: wie schrijft, kijkt vanuit zijn eigen tijd en cultuur. De Etrusken lieten zelf bijna geen leesbare teksten na.")],
    ),
    vergelijk(
        "Onderwerp: was Augustus een koning?",
        ["Augustus schreef zelf: 'Ik gaf de staat terug aan de senaat en het volk van Rome.'",
         "De senaat bleef vergaderen en er werden nog elk jaar consuls gekozen.",
         "De geschiedschrijver Tacitus (± 100 n.C.) schreef: 'Alle macht lag bij één man.'",
         "Augustus had het bevel over alle legers en besliste wie een belangrijk ambt kreeg."],
        [("Bron 1 en bron 2", "Bevestigen elkaar"), ("Bron 3 en bron 4", "Bevestigen elkaar"), ("Bron 1 en bron 3", "Spreken elkaar tegen")],
        "Bron 1 en 2 tonen de schijn van de republiek. Bron 3 en 4 tonen de echte macht van Augustus.",
        [open_("Bevestig of nuanceer de stelling 'Augustus herstelde de republiek'. Verwijs naar minstens twee bronnen.",
               "Ik nuanceer de stelling. Volgens bron 1 en 2 bleven de senaat en de consuls bestaan, dus leek de republiek hersteld. Maar bron 3 en 4 tonen dat Augustus het leger en de ambten in handen had. De republiek bestond alleen nog in schijn.",
               ["Ik bevestig / nuanceer de stelling, want", "Dat zie je in bron"])],
    ),
    vergelijk(
        "Onderwerp: was de Pax Romana een tijd van vrede voor iedereen?",
        ["De dichter Vergilius prees Augustus omdat hij een einde maakte aan de burgeroorlogen.",
         "Tussen 27 v.C. en 180 n.C. waren er binnen het rijk geen grote burgeroorlogen meer.",
         "Tacitus laat een Britse leider zeggen over de Romeinen: 'Ze maken een woestijn en noemen het vrede.'",
         "In 70 n.C. verwoestten Romeinse legioenen Jeruzalem na een opstand."],
        [("Bron 1 en bron 2", "Bevestigen elkaar"), ("Bron 3 en bron 4", "Bevestigen elkaar"), ("Bron 2 en bron 4", "Spreken elkaar tegen")],
        "Bron 1 en 2 tonen vrede binnen het rijk, voor de Romeinen. Bron 3 en 4 tonen het geweld tegen wie zich verzette.",
        [keuze("De Pax Romana was vooral vrede voor [[*de Romeinen binnen het rijk|alle volkeren|de Britten]]. Wie zich verzette, kreeg te maken met [[*het leger|de senaat|de spelen]].",
               "Bron 3 en 4 nuanceren het beeld uit bron 1 en 2.")],
    ),
]

# ---------------------------------------------------------------------------
H["Examenstijl — Beelden en mythes"] = [
    prent("hatsjepsoet-tempel-deir-el-bahari", mk(
        "Dit is de tempel van koningin Hatsjepsoet in Deir el-Bahari. Hoe is het gebouw geschikt?",
        "Symmetrisch: links en rechts van de middelste helling zijn elkaars spiegelbeeld.",
        ["Asymmetrisch: de linkerkant is veel groter.", "Er is geen schikking.", "Rond: alles staat in een cirkel."],
        "Trek in gedachten een lijn door de helling in het midden. Links en rechts zijn gelijk. Symmetrie toont orde en evenwicht.",
    )),
    prent("farao-chefren-horusvalk", keuze(
        "Dit is een beeld van farao Chefren (± 2500 v.C.) met de valk Horus achter zijn hoofd. Onderwerp: [[*een farao|een priester|een boer]]. Doelpubliek: [[*de goden en de Egyptenaren|de Grieken|kinderen]]. Bedoeling: de farao [[*verheerlijken|bekritiseren|belachelijk maken]]. De farao is [[*geïdealiseerd|realistisch]] afgebeeld.",
        "Jong, sterk, kalm en beschermd door Horus: zo moest een farao eruitzien. Dat is idealisering.",
    )),
    prent("farao-sesostris-iii", mk(
        "Dit is een beeld van farao Sesostris III. Wat valt op als je het vergelijkt met andere farao's?",
        "Hij heeft een ernstig, vermoeid gezicht: minder geïdealiseerd dan gewoonlijk.",
        ["Hij is als kind afgebeeld.", "Hij heeft een dierenkop.", "Hij lacht breed."],
        "De kunstenaar koos hier voor een zorgelijk gezicht. Misschien wilde hij tonen dat de farao hard werkte en zich zorgen maakte om zijn volk.",
    )),
    casus(
        "Rond 1350 v.C. besteeg Amenhotep IV de troon van Egypte. Hij liet de vele goden links liggen, vooral de machtige Amon van Thebe, en liet alleen nog Aton vereren, de zonneschijf. Hij noemde zichzelf voortaan Achnaton, 'nuttig voor Aton', en bouwde een nieuwe hoofdstad: Achetaton, nu Amarna. Op beelden en reliëfs ziet hij er anders uit dan vroegere farao's: een lang gezicht, smalle schouders en een dikke buik. Vaak staat hij met zijn vrouw Nefertiti en hun dochters onder de zonneschijf, waarvan de stralen eindigen in handjes. Na zijn dood kwamen de oude goden terug onder Toetanchamon, en zijn naam werd uitgewist.",
        [
            prent("achnaton-beeld", keuze(
                "Achnaton liet alleen nog [[*Aton|Amon|Osiris]] vereren, de [[*zonneschijf|maan|Nijl]]. Geloven in één god heet [[*monotheïsme|polytheïsme|hellenisme]]. Vooral de [[*priesters van Amon|boeren|soldaten]] verloren daardoor macht. Na zijn dood herstelde [[*Toetanchamon|Ramses II|Cheops]] de oude goden.",
                "Achnaton koos voor één god, Aton. De priesters van Amon in Thebe verloren hun rijkdom en invloed. Onder Toetanchamon werd alles teruggedraaid.",
            )),
            mk("Achnaton werd heel anders afgebeeld dan Chefren. Wat is het beste besluit?",
               "In de tijd van Achnaton veranderde niet alleen het geloof, maar ook de kunst.",
               ["Achnaton was ziek, dat bewijst het beeld.", "Egyptische kunst veranderde nooit.", "Achnaton was geen farao."],
               "Uit een beeld alleen kun je niet besluiten dat hij ziek was: de kunstenaars kozen een nieuwe stijl, net zoals er een nieuw geloof kwam."),
        ],
    ),
    prent("augustus-prima-porta", keuze(
        "Dit is het beeld van Augustus van Prima Porta. Hij staat als [[*legeraanvoerder|boer|priester]] met zijn arm omhoog, alsof hij [[*de soldaten toespreekt|danst|slaapt]]. Hij is [[*jong en volmaakt|oud en moe]] afgebeeld, hoewel hij toen al ouder was. Dat heet [[*idealisering|realisme]].",
        "Het beeld moest Augustus tonen als sterke, eeuwig jonge leider: propaganda in steen.",
    )),
    prent("caesar-denarius-dict-perpetuo", mk(
        "Op deze munt staat Caesar met de woorden 'dictator voor altijd'. Waarom liet hij dat op een munt zetten?",
        "Munten gingen door ieders handen: zo wist iedereen wie de macht had.",
        ["Om de munt meer waard te maken.", "Omdat de senaat dat verplichtte.", "Omdat munten alleen door rijken gebruikt werden."],
        "Munten waren het sociale medium van de oudheid. Maar 'dictator voor altijd' maakte de senatoren bang voor een koning: in 44 v.C. werd Caesar vermoord.",
    )),
    prent("knossos-stierspringer-fresco", mk(
        "Dit fresco komt uit het paleis van Knossos op Kreta. Wat leer je eruit?",
        "De stier was belangrijk voor de Minoërs.",
        ["De Minoërs waren bang van dieren.", "Het fresco komt uit Egypte.", "Op Kreta woonden geen mensen."],
        "Jongeren springen over een stier. Dat past bij de mythe van de Minotaurus, die ook over Kreta en een stier gaat.",
    )),
    sleep(
        "Koning Minos van Kreta hield een witte [[stier]] van Poseidon voor zichzelf. Als straf werd zijn vrouw verliefd op het dier. Zo werd de [[Minotaurus]] geboren, half mens, half stier. Daidalos bouwde een [[labyrint]] om het monster op te sluiten. Prins Theseus doodde het, en vond de weg terug dankzij de draad van [[Ariadne]].",
        ["hengst", "centaur", "gevangenis", "Medusa", "Hera"],
        "Let op de afleiders: een centaur is half mens, half paard. Het labyrint was geen gewone gevangenis, maar een doolhof.",
    ),
    prent("masker-van-agamemnon", mk(
        "Heinrich Schliemann vond dit gouden masker in 1876 in Mycene en noemde het meteen 'het masker van Agamemnon'. Later bleek het ongeveer 300 jaar ouder dan de Trojaanse oorlog. Wat leer je hieruit?",
        "Schliemann zag wat hij wilde zien: hij was standplaatsgebonden.",
        ["Agamemnon leefde 300 jaar langer.", "Het masker is vals.", "Archeologen vergissen zich nooit."],
        "Schliemann wilde bewijzen dat de verhalen van Homeros waar waren. Daardoor koppelde hij zijn vondst te snel aan Agamemnon.",
    )),
    prent("etrusken-sarcofaag-echtgenoten", keuze(
        "Dit is de Etruskische 'sarcofaag van de echtgenoten'. Een man en een vrouw liggen [[*samen aan een feestmaal|apart van elkaar|op het slagveld]]. Dat toont dat Etruskische vrouwen [[*meer vrijheid hadden|minder vrijheid hadden]] dan Griekse vrouwen.",
        "Bij de Grieken at een nette vrouw niet samen met mannen aan het banket. Bij de Etrusken wel.",
    )),
    prent("standaard-van-ur", keuze(
        "Op de standaard van Ur zie je onderaan mensen die dieren en goederen brengen, en bovenaan de koning die groter is afgebeeld. De koning is groter omdat hij [[*belangrijker|langer|jonger]] was. Dit noemen we [[*hiërarchische schikking|perspectief|symmetrie]].",
        "Hoe belangrijker iemand, hoe groter hij werd afgebeeld: zo zie je de rangorde in de samenleving.",
    )),
    tabel(
        "Een mythe vertelt niet wat er echt gebeurd is, maar wel wat mensen geloofden. Is elke uitspraak juist of fout?",
        [("Een mythe kan iets vertellen over hoe mensen vroeger dachten.", True),
         ("Een mythe is een betrouwbare bron voor wat er echt gebeurde.", False),
         ("In de mythe van de Minotaurus zit misschien een herinnering aan het grote paleis van Knossos.", True),
         ("Mythevorming kan ook vandaag nog gebeuren, bijvoorbeeld in films.", True)],
        "Mythes en verhalen kleuren het beeld van het verleden. Dat noemen we mythevorming.",
    ),
]

# ---------------------------------------------------------------------------
H["Examenstijl — Extra leerstof"] = [
    prent("lucy-skelet", koppel(
        "Welke beschrijving hoort bij welke soort?",
        [["australopithecus", "liep rechtop maar had kleine hersenen; 'Lucy'"], ["homo habilis", "maakte de eerste eenvoudige stenen werktuigen"],
         ["homo erectus", "gebruikte vuur en verliet als eerste Afrika"], ["neanderthaler", "leefde in de kou van Europa en begroef zijn doden"]],
        ["maakte als enige kunst"],
        "Op de foto zie je Lucy, een australopithecus van ± 3,2 miljoen jaar oud. Ook de homo sapiens en de neanderthaler maakten kunst, dus 'als enige' klopt niet.",
    )),
    volgorde(
        "Zet de soorten in de volgorde waarin ze verschenen, van de oudste naar de jongste.",
        ["australopithecus", "homo habilis", "homo erectus", "homo sapiens"],
        "Australopithecus (± 4 miljoen jaar), homo habilis (± 2,4 miljoen), homo erectus (± 1,9 miljoen), homo sapiens (± 300 000 jaar geleden).",
    ),
    koppel(
        "Welke Egyptische god herken je aan elk kenmerk?",
        [["valkenkop", "Horus"], ["jakhalskop", "Anubis"], ["ibiskop", "Thoth"], ["gewikkeld als een mummie, groene huid", "Osiris"]],
        ["Zeus"],
        "Horus beschermde de farao, Anubis het balsemen, Thoth het schrift, Osiris het dodenrijk. Zeus is een Griekse god.",
    ),
    volgorde(
        "Zet de graven van de farao's in de volgorde waarin ze gebouwd werden.",
        ["mastaba", "trappenpiramide van Djoser", "piramides van Gizeh", "rotsgraven in de Vallei der Koningen"],
        "Mastaba's, dan stapelde Imhotep zes mastaba's tot een trappenpiramide, dan de gladde piramides van Gizeh, en in het Nieuwe Rijk verborgen rotsgraven tegen grafrovers.",
    ),
    sorteer(
        "Hoort het bij de Minoërs of bij de Myceners?",
        ["Minoërs", "Myceners"],
        [["eiland Kreta", "Minoërs"], ["paleis van Knossos zonder stevige muren", "Minoërs"], ["Lineair A, niet ontcijferd", "Minoërs"],
         ["burchten met reusachtige muren", "Myceners"], ["de Leeuwenpoort", "Myceners"], ["Lineair B, een vroege vorm van Grieks", "Myceners"]],
        "De Minoërs op Kreta voelden zich veilig dankzij hun vloot. De Myceners op het vasteland waren krijgers en bouwden burchten.",
    ),
    mk(
        "Waarom stichtten de Grieken tussen 750 en 550 v.C. veel kolonies?",
        "Er was te weinig vruchtbaar land voor een groeiende bevolking, en ze zochten handel.",
        ["Ze werden door de Romeinen verjaagd.", "Ze wilden het christendom verspreiden.", "Griekenland lag onder water."],
        "Griekenland is bergachtig. Bevolkingsgroei, onrust en handel deden mensen vertrekken naar nieuwe steden aan de kust.",
    ),
    keuze(
        "Een kolonie was een [[*nieuwe, zelfstandige polis|provincie van Athene|legerkamp]], die verbonden bleef met haar [[*moederstad|hoofdstad|koning]]. De Feniciërs stichtten [[*Carthago|Massalia|Byzantion]] en gaven de Grieken het [[*alfabet|spijkerschrift|papier]].",
        "Massalia en Byzantion waren Griekse kolonies. De Grieken namen het alfabet over van de Feniciërs.",
    ),
    prent("philippus-ii-gouden-stater", volgorde(
        "Op deze munt staat de naam van Filips II van Macedonië. Zet de oorzaken en gevolgen in de juiste volgorde.",
        ["De Griekse steden zijn verzwakt door oorlogen tegen elkaar", "Filips II bouwt een sterk leger met de falanx", "Filips verslaat Athene en Thebe bij Chaironeia (338 v.C.)", "Het gezag over de Griekse steden ligt bij de Macedonische koning"],
        "Eerst de oorzaak (verzwakte poleis), dan het middel (leger, goud, verbonden), dan de veldslag en het gevolg.",
    )),
    tabel(
        "Is elke uitspraak over Macedonië juist of fout?",
        [("Macedonië was een koninkrijk, geen polis.", True),
         ("Na Chaironeia bleven de Griekse steden helemaal vrij.", False),
         ("Alexander de Grote was de zoon van Filips II.", True),
         ("Na de dood van Alexander bleef zijn rijk één geheel.", False)],
        "Na 338 v.C. moesten de steden het gezag van Macedonië aanvaarden. Na Alexanders dood in 323 v.C. verdeelden zijn generaals het rijk.",
    ),
    mk(
        "Wat namen de Romeinen over van de Etrusken?",
        "Het voorspellen van de toekomst uit de ingewanden van offerdieren.",
        ["De democratie.", "Het spijkerschrift.", "De Olympische Spelen."],
        "De laatste koningen van Rome waren Etrusken. Rome nam veel van hen over, ook technieken om te bouwen en water af te voeren.",
    ),
    koppel(
        "Welk ambt of orgaan van de Romeinse republiek deed wat?",
        [["consuls", "de twee hoogste leiders, elk één jaar"], ["senaat", "raad van rijke, ervaren mannen"], ["volkstribunen", "beschermden de plebejers met hun veto"], ["dictator", "alle macht in nood, hooguit zes maanden"]],
        ["keizer voor het leven"],
        "In de republiek duurden ambten kort en werden ze gedeeld, zodat niemand te machtig werd. Een keizer voor het leven hoort bij de keizertijd.",
    ),
    volgorde(
        "Zet deze gebeurtenissen uit de crisis van de republiek in de juiste volgorde.",
        ["Marius vormt een beroepsleger", "Sulla trekt met zijn leger Rome binnen", "Eerste triumviraat: Caesar, Pompeius en Crassus", "Caesar wordt vermoord", "Octavianus wint bij Actium"],
        "Marius (± 107 v.C.), Sulla (82 v.C.), eerste triumviraat (60 v.C.), moord op Caesar (44 v.C.), Actium (31 v.C.). In 27 v.C. werd Octavianus Augustus.",
    ),
    sleep(
        "Door de veroveringen kochten rijke Romeinen grote domeinen, [[latifundia]], waar [[slaven]] het werk deden. Kleine [[boeren]] konden niet tegen die concurrentie op en trokken arm naar de stad.",
        ["villa's", "soldaten", "senatoren", "kolonies"],
        "Dat was de sociale crisis van de late republiek. De broers Gracchus probeerden het land te herverdelen.",
    ),
    tabel(
        "De crisis van de 3de eeuw (235 – 284 n.C.). Is elke uitspraak juist of fout?",
        [("Er waren op korte tijd heel veel keizers, vaak generaals.", True),
         ("Germanen en Perzen vielen het rijk binnen.", True),
         ("De munten bevatten steeds meer zilver.", False),
         ("Diocletianus verdeelde het bestuur over vier keizers.", True)],
        "De keizers lieten munten slaan met steeds minder zilver, waardoor de prijzen stegen. Diocletianus voerde de tetrarchie in.",
    ),
]


def main():
    hoofdstukken = [{"titel": t, "niveau": "spark", "vragen": v} for t, v in H.items()]
    with open(UIT, "w", encoding="utf-8") as f:
        json.dump({"hoofdstukken": hoofdstukken}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for t, v in H.items():
        print(f"{tel(v):3d}  {t}")
    print(f"{sum(tel(v) for v in H.values())} vragen -> {os.path.normpath(UIT)}")


if __name__ == "__main__":
    main()
