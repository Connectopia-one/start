"""Beelden bij gewone vragen van natuurwetenschappen 🚀 Boost doorstroom.

Dit vak behandelt biologie, chemie en fysica samen. Waar een vraag over
hetzelfde gaat als in die vakken, hergebruiken we dat beeld ("map/naam" in de
koppeling). Een paar beelden zijn nieuw en staan hieronder.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam of "map/beeldnaam").
"""
import math
import random
from teken import (Prent, mens, DONKER, GROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, PAARS)

MAP = "natuurwetenschappen-boost"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
WAT = "Water en homeostase bij planten"
PRI = "Van prikkel tot reactie, en het oog"
ZEN = "Het zenuwstelsel"
SPI = "Spieren, klieren en hormonen"
VOO = "Voortplanting en de hormonale regeling"
BIO = "Biodiversiteit en micro-organismen"
GED = "Gedrag, interactie en ecosystemen"
MEN = "Mengsels en zuivere stoffen"
ENK = "Enkelvoudige en samengestelde stoffen, en chemische reacties"
ATO = "De bouw van het atoom en het periodiek systeem"
BIN = "Chemische bindingen en roosters"
STO = "Stoffen classificeren en benoemen"
STW = "Stoffen in water, reacties en berekeningen"
REC = "Rechtlijnige bewegingen"
VRI = "Vrije val, verticale worp en krachten"
DRU = "Druk en de gaswetten"
ARB = "Arbeid, energie, vermogen en rendement"
WAR = "Warmte en faseovergangen"
ELE = "Elektriciteit en de wet van Ohm"
GRO = "Grootheden, eenheden en wetenschappelijk onderzoek"

HUID = "#f2c9a5"
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=44):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


p = prent("wortelharen", "Een wortelpunt onder de grond met heel veel fijne uitstulpinkjes; een vergrootglas toont één uitstulping met waterdruppeltjes ernaartoe")
p.rect(0, 0, 800, 500, "#d8bf98", "none", 0, 0)
p.pad("M 220 0 C 220 150, 230 300, 240 460", "none", "#efe3c5", 26)
for y in range(150, 430, 14):
    for s in (-1, 1):
        p.lijn(232 + s * 12, y, 232 + s * (40 + (y % 28)), y - 10, "#efe3c5", 3)
p.cirkel(560, 250, 170, "#eadbbf", GRIJS, 6)
p.lijn(275, 300, 395, 270, GRIJS, 3, True)
p.pad("M 430 250 L 650 250", "none", "#efe3c5", 40)
p.pad("M 430 250 L 650 250", "none", DONKER, 2, 'opacity="0.2"')
random.seed(2)
for i in range(10):
    x, y = random.uniform(470, 690), random.choice((180, 200, 300, 320)) + random.uniform(-10, 10)
    p.svg(f'<path d="M {x} {y-10} q 7 10 0 16 q -7 -6 0 -16 Z" fill="{BLAUW}"/>')
    p.pijl(x, y + (8 if y < 250 else -12), x, y + (35 if y < 250 else -38), BLAUW, 2, 9)
p.tekst(560, 470, "Waarmee neemt de wortel water op?", 24, kleur=ROOD, vet=True)

p = prent("hypofyse", "Doorsnede van een hoofd met de hersenen; een kleine klier onderaan de hersenen heeft een vraagteken")
p.pad("M 250 470 L 250 380 C 170 360, 130 280, 150 190 C 170 80, 290 30, 400 40 C 520 50, 600 130, 590 230 L 620 300 L 585 310 C 585 360, 560 380, 520 380 L 520 470 Z", HUID, DONKER, 4)
p.pad("M 200 200 C 210 100, 320 70, 410 80 C 510 90, 560 160, 540 230 C 520 280, 430 290, 360 280 C 280 270, 200 260, 200 200 Z", "#f1c3c8", "#b06a76", 4)
for d in ("M 260 140 q 30 30 60 0", "M 350 120 q 30 40 70 0", "M 440 150 q 20 30 60 10", "M 280 220 q 40 -20 80 10"):
    p.pad(d, "none", "#b06a76", 3)
p.pad("M 360 280 C 370 330, 380 380, 390 470", "none", "#e9d7b0", 26)
p.cirkel(410, 300, 13, ROOD, DONKER, 3)
p.pijl(560, 420, 425, 310, ROOD, 4)
vraag(p, 580, 450)

p = prent("chromatografie", "Een strook papier in een bekerglas met een laagje water: de stip van een stift is opgeschoven en uit elkaar gegaan in verschillende kleurvlekken")
p.pad("M 240 470 L 560 470 L 560 120 M 240 470 L 240 120", "none", DONKER, 5)
p.rect(245, 410, 310, 57, LICHTBLAUW, "none", 0, 0)
p.rect(340, 60, 120, 390, "#ffffff", DONKER, 4, 3)
p.lijn(320, 60, 480, 60, GRIJS, 6)
p.lijn(345, 380, 455, 380, GRIJS, 2, True)
p.rect(342, 300, 116, 140, "#e6f0fa", "none", 0, 0, 'opacity="0.8"')
for y, k in ((330, "#3b6fa0"), (270, "#c94f7c"), (205, GEEL)):
    p.ellips(400, y, 22, 14, k, "none", 0)
p.lijn(340, 160, 460, 160, BLAUW, 2, True)
p.tekst(620, 165, "water kwam", 22, "start", BLAUW)
p.tekst(620, 192, "tot hier", 22, "start", BLAUW)
p.tekst(170, 385, "start", 22, "end", GRIJS)
p.pijl(178, 380, 335, 380, GRIJS, 2, 10)

p = prent("fietser-heen-terug", "Een fietser rijdt 10 km naar het oosten en daarna 10 km terug naar het westen, tot aan het startpunt")
p.pijl(60, 400, 760, 400, DONKER, 3)
p.tekst(760, 440, "oost", 22, "end")
p.tekst(60, 440, "west", 22, "start")
p.cirkel(160, 400, 10, ROOD, DONKER, 2)
p.tekst(160, 370, "start", 22, kleur=ROOD)
p.pijl(160, 250, 640, 250, BLAUW, 6, 22)
p.tekst(400, 230, "10 km heen", 26, kleur=BLAUW, vet=True)
p.pijl(640, 320, 160, 320, ORANJE, 6, 22)
p.tekst(400, 305, "10 km terug", 26, kleur=ORANJE, vet=True)
for x in (650, 700):
    p.cirkel(x, 150, 26, "none", DONKER, 4)
p.pad("M 650 150 L 670 115 L 700 150 M 670 115 L 690 115 L 675 95", "none", DONKER, 4)
p.tekst(400, 70, "verplaatsing = ?", 30, kleur=ROOD, vet=True)

p = prent("krachten-90-graden", "Twee krachten van 30 N en 40 N die in hetzelfde punt aangrijpen en loodrecht op elkaar staan")
p.cirkel(200, 380, 10, DONKER, DONKER, 1)
p.pijl(200, 380, 200, 140, ROOD, 6, 22)
p.pijl(200, 380, 520, 380, BLAUW, 6, 22)
p.tekst(170, 270, "30 N", 28, "end", ROOD, True)
p.tekst(360, 425, "40 N", 28, kleur=BLAUW, vet=True)
p.rect(200, 350, 30, 30, "none", DONKER, 0, 2)
p.lijn(200, 140, 520, 140, GRIJS, 2, True)
p.lijn(520, 140, 520, 380, GRIJS, 2, True)
p.pijl(200, 380, 520, 140, GRIJS, 4, 18, True)
p.tekst(640, 220, "resultante = ?", 28, kleur=ROOD, vet=True)

p = prent("ballon-koelkast", "Links een stevig opgeblazen ballon bij kamertemperatuur, rechts dezelfde ballon die wat slapper is na een uur in de koelkast")
p.ellips(220, 220, 120, 150, "#e25b5b", DONKER, 4)
p.pad("M 210 370 L 230 370 L 220 390 Z", "#e25b5b", DONKER, 2)
p.pad("M 220 390 C 210 420, 240 440, 220 480", "none", GRIJS, 2)
p.tekst(220, 60, "20 °C", 28, kleur=ORANJE, vet=True)
p.rect(460, 60, 300, 420, "#eef4fb", DONKER, 16, 4)
p.lijn(460, 180, 760, 180, DONKER, 3)
p.ellips(610, 330, 85, 105, "#e25b5b", DONKER, 4)
p.pad("M 600 435 L 620 435 L 610 450 Z", "#e25b5b", DONKER, 2)
p.tekst(610, 130, "4 °C", 28, kleur=BLAUW, vet=True)

p = prent("schommel", "Een kind op een schommel: in het hoogste punt links, door het laagste punt in het midden en weer hoog rechts")
p.lijn(100, 40, 700, 40, BRUIN, 12)
for x, y, t in ((200, 300, "A"), (400, 400, "B"), (600, 300, "C")):
    p.lijn(400, 40, x, y, GRIJS, 3)
    p.rect(x - 30, y, 60, 12, BRUIN, DONKER, 2, 2)
    p.cirkel(x, y - 30, 22, HUID, DONKER, 3)
    p.tekst(x + (-60 if x < 400 else 60), y + (0 if x != 400 else -10), t, 32, "middle", ROOD, True)
p.boogpijl("M 210 360 A 360 360 0 0 0 590 360", GRIJS, 3)
p.lijn(0, 480, 800, 480, GROEN, 4)

p = prent("kring-12-volt", "Een stroomkring met een bron van 12 V en een weerstand van 4 Ω, met een ampèremeter met een vraagteken")
p.pad("M 150 120 L 650 120 L 650 380 L 150 380 Z", "none", DONKER, 4)
p.rect(130, 220, 40, 60, "#ffffff", "none", 0, 0)
p.lijn(142, 220, 142, 280, DONKER, 4)
p.lijn(158, 234, 158, 266, DONKER, 8)
p.tekst(90, 260, "12 V", 28, "end", BLAUW, True)
p.rect(360, 106, 80, 28, "#ffffff", DONKER, 0, 4)
p.tekst(400, 90, "4 Ω", 28, kleur=DONKER, vet=True)
p.cirkel(650, 250, 30, "#ffffff", DONKER, 4)
p.tekst(650, 260, "A", 28, vet=True)
p.tekst(720, 262, "?", 44, "middle", ROOD, True)

p = prent("stekkerdoos-vol", "Een stekkerdoos aan één stopcontact met een wasmachine, een oven, een waterkoker en een strijkijzer erop aangesloten")
p.rect(60, 60, 90, 120, "#ffffff", DONKER, 10, 4)
p.cirkel(105, 120, 24, LICHTGRIJS, DONKER, 3)
p.pad("M 150 120 C 220 120, 200 360, 260 360", "none", DONKER, 5)
p.rect(260, 330, 420, 60, "#ffffff", DONKER, 12, 4)
for i, (x, t) in enumerate(((320, "wasmachine"), (420, "oven"), (520, "waterkoker"), (620, "strijkijzer"))):
    p.cirkel(x, 360, 18, LICHTGRIJS, DONKER, 3)
    p.pad(f"M {x} 342 C {x} 280, {x - 20 + i * 10} 250, {x - 40 + i * 25} 200", "none", DONKER, 4)
    p.rect(x - 85 + i * 25, 150, 110, 50, "#f6dcae", DONKER, 8, 3)
    p.tekst(x - 30 + i * 25, 182, t, 18, vet=True)
p.tekst(400, 470, "De zekering slaat af. Waarom?", 26, kleur=ROOD, vet=True)

p = prent("tegels-en-tapijt", "Een blote voet op een tegelvloer en een blote voet op een tapijt, in dezelfde kamer van 20 °C")
p.rect(40, 300, 340, 160, "#d6dde4", DONKER, 0, 3)
for x in range(40, 381, 85):
    p.lijn(x, 300, x, 460, GRIJS, 2)
p.lijn(40, 380, 380, 380, GRIJS, 2)
p.rect(420, 300, 340, 160, "#b5776a", DONKER, 0, 3)
random.seed(3)
for i in range(120):
    x, y = random.uniform(425, 755), random.uniform(305, 455)
    p.lijn(x, y, x + 2, y - 6, "#8f5548", 2)
for x0 in (210, 590):
    p.ellips(x0, 390, 42, 62, HUID, DONKER, 3)
    for i, (dx, r) in enumerate(((-30, 13), (-8, 10), (10, 9), (26, 8), (40, 7))):
        p.cirkel(x0 + dx, 318 - (i == 0) * 4 + i * 3, r, HUID, DONKER, 2)
p.tekst(210, 120, "tegels", 28, vet=True)
p.tekst(590, 120, "tapijt", 28, vet=True)
p.tekst(400, 60, "allebei 20 °C", 26, kleur=ORANJE, vet=True)


KOPPELING = [
    (T(WAT, 1), 5, "wortelharen"),
    (T(WAT, 1), 16, "biologie-boost/huidmondje"),
    (T(WAT, 2), 12, "biologie-boost/tropie-kiemplant"),
    (T(PRI, 2), 3, "biologie-boost/foto-oog-vooraanzicht"),
    (T(ZEN, 1), 8, "biologie-boost/neuron-ranvier"),
    (T(ZEN, 2), 17, "biologie-boost/foto-reflexboog"),
    (T(SPI, 1), 3, "biologie-boost/foto-arm-spierpaar"),
    (T(SPI, 2), 4, "hypofyse"),
    (T(SPI, 2), 8, "biologie-boost/glucose-maaltijd"),
    (T(VOO, 1), 4, "biologie-boost/cyclus-28-dagen"),
    (T(VOO, 1), 17, "biologie-boost/vrouwelijke-organen"),
    (T(BIO, 2), 0, "biologie-boost/gist-deeg"),
    (T(GED, 1), 3, "biologie-boost/foto-pavlov-hond"),
    (T(GED, 1), 9, "biologie-boost/foto-teek-hond"),
    (T(GED, 2), 5, "biologie-boost/voedselweb"),
    (T(GED, 2), 17, "biologie-boost/energiepiramide"),
    (T(MEN, 1), 0, "chemie-boost/deeltjes-stof-mengsel"),
    (T(MEN, 1), 4, "chemie-boost/suspensie-sap"),
    (T(MEN, 2), 10, "chromatografie"),
    (T(ENK, 1), 12, "chemie-boost/grafiet-diamant"),
    (T(ENK, 2), 11, "chemie-boost/balans-gesloten-fles"),
    (T(ENK, 2), 13, "chemie-boost/energiediagram-as"),
    (T(ATO, 1), 0, "chemie-boost/atoommodel"),
    (T(ATO, 1), 7, "chemie-boost/kern-stadion"),
    (T(ATO, 2), 18, "chemie-boost/pse-kolom"),
    (T(BIN, 2), 0, "chemie-boost/ionen-zout"),
    (T(BIN, 2), 7, "chemie-boost/grafiet-diamant"),
    (T(STO, 2), 1, "chemie-boost/alkanen-reeks"),
    (T(STW, 1), 0, "chemie-boost/zout-dissocieert"),
    (T(STW, 1), 6, "chemie-boost/ph-schaal"),
    (T(REC, 1), 8, "fysica-boost/xt-stilstand"),
    (T(REC, 1), 19, "fietser-heen-terug"),
    (T(REC, 2), 11, "fysica-boost/vt-a-en-b"),
    (T(VRI, 1), 3, "fysica-boost/worp-omhoog"),
    (T(VRI, 1), 12, "fysica-boost/boek-op-tafel"),
    (T(VRI, 1), 13, "fysica-boost/parachutist"),
    (T(VRI, 2), 6, "fysica-boost/twee-veren"),
    (T(VRI, 2), 7, "krachten-90-graden"),
    (T(DRU, 1), 3, "fysica-boost/sneeuwschoenen"),
    (T(DRU, 1), 13, "fysica-boost/hydraulische-pers"),
    (T(DRU, 1), 15, "fysica-boost/blok-twee-zijden"),
    (T(DRU, 2), 0, "fysica-boost/gas-deeltjes-vat"),
    (T(DRU, 2), 15, "ballon-koelkast"),
    (T(ARB, 1), 2, "fysica-boost/doos-dragen"),
    (T(ARB, 1), 7, "fysica-boost/bal-valt-muur"),
    (T(ARB, 2), 13, "schommel"),
    (T(WAR, 1), 3, "fysica-boost/warmtetransport-drie"),
    (T(WAR, 1), 12, "tegels-en-tapijt"),
    (T(WAR, 2), 4, "fysica-boost/fasen-driehoek"),
    (T(WAR, 2), 10, "fysica-boost/opwarmingscurve"),
    (T(ELE, 1), 3, "kring-12-volt"),
    (T(ELE, 2), 19, "stekkerdoos-vol"),
]


# --- beelden van Kim (29/11): vervangen de tekening met dezelfde naam ---------------------
# Eigen beelden van Connectopia, gemaakt met AI (bron onder het beeld en in
# ../fotobronnen-natuurwetenschappen-boost.json); originelen in de projectmap beelden-gewone-hoofdstukken/eigen-beelden.
FOTOS = {
    "foto-hypofyse": "Doorsnede van het hoofd met een kleine klier onderaan de hersenen in het rood",
}
_VERVANGEN = {n[len("foto-"):] for n in FOTOS}
PRENTEN = [p for p in PRENTEN if p.naam not in _VERVANGEN]
KOPPELING = [(t, nr, "foto-" + n if n in _VERVANGEN else n) for t, nr, n in KOPPELING]
