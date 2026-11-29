"""Examentraining analyse en statistiek — pittig (🌍 Beyond, wiskunde basis).

Kim op 29 november 2026: iemand deelde online notities van het examen wiskunde
3de graad doorstroom van de Examencommissie (30/09/2026, analyse 25 vragen en
statistiek 14 vragen). Bijna alle onderwerpen zaten al in de gewone en pittige
hoofdstukken, maar niet altijd in de vorm van het examen. Dit hoofdstuk oefent
die vormen: een dataset doorrekenen in het rekenblad, de normale verdeling
omgekeerd gebruiken, beslissen of een histogram normaal verdeeld is, een
functie koppelen aan haar afgeleide, transformaties van een exponentiële
functie, een maximum op een interval zoeken met de rekenapp, de parameters van
een sinus aflezen, een kansboom invullen en afronden op een gevraagd aantal
decimalen.

Eigen situaties en eigen getallen, geen kopie van het examen. Alles blijft
binnen de leerstof van de gewone hoofdstukken. Verhouding zoals het examen:
19 vragen analyse, 11 vragen statistiek. Alle grafieken tekent Claude zelf.
"""
import math

from .vormen import J, F, mk, inv, tabel, keuze, casus, klik, met_prent
from .prentmaat import venster, punt_zone, _pct, B as BREED, H as HOOG

# ---------------------------------------------------------------------------
# Grafieken met een gewoon assenstelsel

DRONE = venster("examen-drone", 0, 19.5, 0, 120, 1, 10)
AFGELEIDE = venster("examen-afgeleide-parabool", -3, 6, -6, 10, 1, 1)
SINUS = venster("examen-sinus-aflezen", -1, 13, -2, 4, 1, 0.5)

_DRONE_PUNTEN = [(0, 0), (2, 40), (5, 40), (8, 100), (12, 100), (14, 60), (18, 0)]


def _drone(x):
    for (x0, y0), (x1, y1) in zip(_DRONE_PUNTEN, _DRONE_PUNTEN[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return None


def _fa(x):
    """De grafiek van f' bij de klikvraag: nulwaarden -1 en 3."""
    return (x + 1) * (x - 3) / 1.5


def _sin(x):
    return 2.5 * math.sin(math.pi / 4 * (x - 1)) + 1


# ---------------------------------------------------------------------------
# Prenten met kleine grafiekjes naast elkaar (eigen SVG)

DONKER, GROEN, BLAUW, ORANJE, RASTER = "#24331b", "#2f4a22", "#3b6fa0", "#b5651d", "#e7e2d2"


def _t(x, y, t, grootte=18, kleur=DONKER, vet=True):
    w = ' font-weight="bold"' if vet else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{grootte}" text-anchor="middle" fill="{kleur}"{w}>{t}</text>'


def _paneel(x0, y0, w, h, f, kleur, label, xr=(-3, 3), yr=(-3, 3), staven=None):
    """Een klein assenstelsel met één kromme of een histogram."""
    d = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="#ffffff" stroke="#b9b29c" stroke-width="2"/>']
    m = 14
    L, R, T, O = x0 + m, x0 + w - m, y0 + 34, y0 + h - m
    X = lambda x: L + (x - xr[0]) / (xr[1] - xr[0]) * (R - L)
    Y = lambda y: O - (y - yr[0]) / (yr[1] - yr[0]) * (O - T)
    for k in range(math.ceil(xr[0]), math.floor(xr[1]) + 1):
        d.append(f'<line x1="{X(k):.1f}" y1="{T}" x2="{X(k):.1f}" y2="{O}" stroke="{RASTER}"/>')
    for k in range(math.ceil(yr[0]), math.floor(yr[1]) + 1):
        d.append(f'<line x1="{L}" y1="{Y(k):.1f}" x2="{R}" y2="{Y(k):.1f}" stroke="{RASTER}"/>')
    if staven:
        for xs, b, hs in staven:
            d.append(f'<rect x="{X(xs):.1f}" y="{Y(hs):.1f}" width="{X(xs + b) - X(xs):.1f}" height="{Y(0) - Y(hs):.1f}" fill="#cfe0c3" stroke="{GROEN}" stroke-width="2"/>')
        d.append(f'<line x1="{L}" y1="{Y(0):.1f}" x2="{R}" y2="{Y(0):.1f}" stroke="{DONKER}" stroke-width="2"/>')
    else:
        d.append(f'<line x1="{L}" y1="{Y(0):.1f}" x2="{R}" y2="{Y(0):.1f}" stroke="{DONKER}" stroke-width="2"/>')
        d.append(f'<line x1="{X(0):.1f}" y1="{T}" x2="{X(0):.1f}" y2="{O}" stroke="{DONKER}" stroke-width="2"/>')
        d.append(_t(X(1), Y(0) + 18, "1", 13, vet=False))
        d.append(_t(X(0) - 10, Y(1) + 5, "1", 13, vet=False))
        # Enkel de stukken binnen het venster tekenen, nooit afvlakken tegen de rand.
        stukken, nu = [], []
        for i in range(801):
            x = xr[0] + (xr[1] - xr[0]) * i / 800
            y = f(x)
            if yr[0] <= y <= yr[1]:
                nu.append(f"{X(x):.1f},{Y(y):.1f}")
            elif nu:
                stukken.append(nu)
                nu = []
        if nu:
            stukken.append(nu)
        for st in stukken:
            d.append(f'<polyline points="{" ".join(st)}" fill="none" stroke="{kleur}" stroke-width="3.5"/>')
    d.append(f'<circle cx="{x0 + 22}" cy="{y0 + 20}" r="15" fill="{kleur}"/>')
    d.append(_t(x0 + 22, y0 + 26, label, 17, "#fff"))
    return d


_F = {"1": lambda x: x * x / 2 - 1, "2": lambda x: 2 - x, "3": lambda x: x ** 3 / 3 - x}
_KAND = {"P": lambda x: x * x - 1, "Q": lambda x: x, "R": lambda x: -1 + 0 * x, "S": lambda x: -x}


def _koppel_svg():
    d = [_t(BREED / 2, 28, "Bovenaan drie functies, onderaan vier mogelijke afgeleiden", 20)]
    w, h = 300, 270
    for i, (lab, f) in enumerate(_F.items()):
        d += _paneel(50 + i * 315, 45, w, h, f, GROEN, lab)
    w2 = 228
    for i, (lab, f) in enumerate(_KAND.items()):
        d += _paneel(22 + i * 240, 340, w2, 280, f, BLAUW, lab)
    return d


# Histogrammen: A scheef, B twee toppen, C klokvormig
_HIST = {
    "A": [(i, 1, h) for i, h in enumerate([9, 7.5, 5.5, 4, 3, 2.2, 1.5, 1, 0.6, 0.3])],
    "B": [(i, 1, h) for i, h in enumerate([1, 3, 6, 7, 4, 3, 6, 7.5, 4, 1.2])],
    "C": [(i, 1, h) for i, h in enumerate([0.4, 1.2, 3, 5.6, 8, 8.2, 5.5, 3.1, 1.1, 0.5])],
}
_HIST_TITELS = {"A": "Wachttijd aan de kassa", "B": "Reistijd naar school, fiets of bus", "C": "Lengte van 400 jongens"}
_HP = {k: (25 + i * 325, 70, 300, 520) for i, k in enumerate(_HIST)}


def _hist_svg():
    d = [_t(BREED / 2, 30, "Drie histogrammen", 20)]
    for k, (x0, y0, w, h) in _HP.items():
        d += _paneel(x0, y0, w, h, None, ORANJE, k, xr=(-0.5, 10.5), yr=(0, 9), staven=_HIST[k])
        d.append(_t(x0 + w / 2 + 12, y0 + 26, _HIST_TITELS[k], 15, vet=False))
    return d


KOPPEL = "examen-functie-en-afgeleide"
HIST = "examen-drie-histogrammen"

GRAFIEKEN = [
    dict(naam=DRONE, titel="Hoogte van een drone", xlabel="t (min)", ylabel="h (m)",
         krommen=[(_drone, "groen", "", (0, 18))], ijk_x=2, ijk_y=20),
    dict(naam=AFGELEIDE, titel="De grafiek van f′ (niet van f)",
         krommen=[(_fa, "blauw", "f′", (-3, 6))], labelplek={"f′": (4.6, _fa(4.6))}, ijk_x=1, ijk_y=2),
    dict(naam=SINUS, titel=r"f(x) = a·sin(b(x − c)) + d", krommen=[(_sin, "paars", "", (-1, 13))], ijk_x=1, ijk_y=1),
    dict(naam=KOPPEL, titel="", eigen=_koppel_svg),
    dict(naam=HIST, titel="", eigen=_hist_svg),
]

PRENTEN = [dict(bestand=f"{g['naam']}.svg", zelf=True, wat=g["titel"] or g["naam"], vragen="examentraining") for g in GRAFIEKEN]


def _paneelzone(k):
    x0, y0, w, h = _HP[k]
    return _pct(x0, y0, w, h)


DATA = [35.7, 42.6, 36.0, 35.2, 29.6, 36.1, 48.0, 41.8, 47.3, 40.2,
        41.6, 39.7, 23.0, 45.7, 42.6, 42.5, 22.8, 22.3, 30.0, 33.8]
_DATA_TEKST = "; ".join(f"{x:.1f}".replace(".", ",") for x in DATA)


VRAGEN = [
    # ------------------------------------------------------------------ analyse
    mk(
        r"Het debiet van een beek (in liter per seconde) wordt geschat met \(Q = 0{,}4 \cdot h^{2{,}5}\), met \(h\) de waterhoogte in cm. Met welke formule is dat gelijk?",
        [r"\(Q = 0{,}4\sqrt[5]{h^{2}}\)", r"\(Q = 0{,}4\sqrt{h^{5}}\)", r"\(Q = \sqrt{0{,}4\,h^{5}}\)", r"\(Q = 0{,}4\,h^{5} : 2\)"],
        1,
        r"\(h^{2{,}5} = h^{\frac{5}{2}} = \sqrt{h^{5}}\). De factor \(0{,}4\) blijft buiten de wortel staan.",
    ),
    mk(
        r"Gegeven: \(a\), \(b\) en \(c\) zijn strikt positieve getallen. Waaraan is \(2\log a - \log b + \frac{1}{2}\log c\) gelijk?",
        [r"\(\log\dfrac{a^{2}}{b\sqrt{c}}\)", r"\(\log\dfrac{2ac}{2b}\)", r"\(\log\dfrac{a^{2}\sqrt{c}}{b}\)", r"\(\log\left(a^{2} - b + \sqrt{c}\right)\)"],
        2,
        r"Een getal voor de log wordt een exponent: \(\log a^{2} - \log b + \log\sqrt{c}\). Plus wordt maal, min wordt gedeeld door.",
    ),
    inv(
        r"Los grafisch op met de rekenapp: \(2x^{2} - x + 3 = x^{3} + x\). Geef de oplossing op drie cijfers na de komma.",
        ["1,811"],
        r"Teken \(y = 2x^{2} - x + 3\) en \(y = x^{3} + x\) en zoek het snijpunt: \(x \approx 1{,}81054\). Er is maar één snijpunt. Afgerond op drie decimalen: \(1{,}811\).",
    ),
    tabel(
        r"Van de functie \(f(x) = ax^{2} + bx + c\) weet je: \(a < 0\) en de discriminant \(D = 0\). Juist of fout?",
        [
            (r"De grafiek raakt de \(x\)-as in precies één punt.", J),
            (r"\(f(x) \leq 0\) voor elke reële \(x\).", J),
            (r"De functie bereikt een minimum.", F),
            (r"De top van de grafiek ligt boven de \(x\)-as.", F),
        ],
        r"\(a < 0\): een bergparabool met een maximum in de top. \(D = 0\): één nulpunt, dus de top ligt op de \(x\)-as en de rest van de grafiek eronder.",
    ),
    keuze(
        r"Je vertrekt van \(f(x) = 2^{x}\). Je rekt de grafiek verticaal uit met factor 3 en verschuift ze daarna 5 eenheden naar onder. Je krijgt \(g(x) = b \cdot a^{x} + c\) met \(a =\) [[*2|3|5]], \(b =\) [[*3|2|-5]] en \(c =\) [[*-5|5|3]].",
        r"Het grondtal blijft 2. Een verticale uitrekking vermenigvuldigt de functiewaarden met 3: \(3 \cdot 2^{x}\). Naar onder verschuiven trekt 5 af: \(g(x) = 3 \cdot 2^{x} - 5\).",
    ),
    inv(
        r"De hoeveelheid van een geneesmiddel in het bloed halveert elke 6 uur. Met hoeveel procent neemt de hoeveelheid per uur af? Rond af op één decimaal.",
        ["10,9"],
        r"Groeifactor per uur: \(0{,}5^{\frac{1}{6}} \approx 0{,}8909\). Dat is een afname van \(1 - 0{,}8909 = 0{,}1091\), ongeveer \(10{,}9\) % per uur.",
    ),
    inv(
        r"Een kapitaal staat uit tegen samengestelde intrest en neemt in 12 jaar met \(100\) % toe. Met hoeveel procent per jaar groeit het? Rond af op twee decimalen.",
        ["5,95"],
        r"\(100\) % erbij betekent: het kapitaal verdubbelt. Groeifactor per jaar: \(2^{\frac{1}{12}} \approx 1{,}05946\), dus ongeveer \(5{,}95\) % per jaar.",
    ),
    casus(
        r"Een pretpark is open van 9 tot 22 uur. Het aantal bezoekers in het park is \(N(t) = -2{,}5t^{3} + 121t^{2} - 1850t + 10\,000\), met \(t\) het uur van de dag en \(9 \leq t \leq 22\).",
        [
            inv(
                "Hoeveel bezoekers zijn er op het drukste moment in het park? Rond af op een geheel getal.",
                ["1401"],
                r"Teken \(N\) op \([9, 22]\) en zoek het maximum: bij \(t \approx 19{,}82\) is \(N \approx 1400{,}9\). Kijk ook naar de randen: \(N(9) = 1328{,}5\) en \(N(22) = 1244\) zijn kleiner.",
            ),
            mk(
                "Rond welk uur is het park op zijn drukst?",
                ["Rond 12.26 uur", "Rond 19.49 uur", "Rond 19.82 uur", "Rond 22 uur"],
                1,
                r"Het maximum ligt bij \(t \approx 19{,}82\). Dat is 19 uur en \(0{,}82 \cdot 60 \approx 49\) minuten. Bij \(t \approx 12{,}44\) ligt een minimum, geen maximum.",
            ),
        ],
    ),
    klik(
        "De grafiek toont de hoogte van een drone tijdens een vlucht. Klik op het stuk van de grafiek waar de drone het snelst daalt.",
        f"{DRONE}.svg",
        [punt_zone(DRONE, 13, 80, 34)],
        r"Van minuut 12 tot 14 zakt de drone 40 m in 2 minuten: \(-20\) m/min. Van minuut 14 tot 18 zakt hij 60 m in 4 minuten: \(-15\) m/min.",
    ),
    casus(
        "Tijdens een fietstocht noteer je de afgelegde afstand.\nTijd (min): 0 | 15 | 30 | 50 | 70\nAfstand (km): 0 | 4,5 | 9 | 14 | 20",
        [
            inv(
                "Wat is de gemiddelde snelheid tussen minuut 30 en minuut 50, in km per minuut?",
                ["0,25"],
                r"Gemiddelde verandering: \(\dfrac{14 - 9}{50 - 30} = \dfrac{5}{20} = 0{,}25\) km per minuut.",
            ),
        ],
    ),
    casus(
        "Voor f(x) = x³ − 2x bereken je het differentiequotiënt over [x, 2].\nx = 1,9: 9,41\nx = 1,99: 9,9401\nx = 1,999: 9,994001\nx = 1,9999: 9,99940001",
        [
            inv(
                r"Welk getal benaderen die differentiequotiënten? Dat is \(f'(2)\).",
                ["10"],
                r"Hoe dichter \(x\) bij 2 komt, hoe dichter het differentiequotiënt bij 10 ligt. Controle: \(f'(x) = 3x^{2} - 2\), dus \(f'(2) = 12 - 2 = 10\).",
            ),
        ],
    ),
    met_prent(f"{KOPPEL}.svg", tabel(
        "Welke grafiek onderaan is de afgeleide van functie 1, 2 en 3?",
        [
            ("Afgeleide van functie 1", "Q"),
            ("Afgeleide van functie 2", "R"),
            ("Afgeleide van functie 3", "P"),
        ],
        "Functie 1 is een parabool met top bij x = 0: de helling gaat van negatief naar positief en is 0 in x = 0, dus een stijgende rechte door de oorsprong (Q). Functie 2 is een dalende rechte: de helling is overal even groot en negatief (R). Functie 3 daalt tussen x = −1 en x = 1 en stijgt daarbuiten: de afgeleide is negatief tussen −1 en 1 (P). S is de afgeleide van geen enkele.",
        kolommen=["P", "Q", "R", "S"],
    )),
    klik(
        r"Je ziet de grafiek van de afgeleide \(f'\). Klik op de plaats op de \(x\)-as waar \(f\) een minimum bereikt.",
        f"{AFGELEIDE}.svg",
        [punt_zone(AFGELEIDE, 3, 0, 30)],
        r"Een minimum van \(f\) ligt waar \(f'\) van negatief naar positief gaat: in \(x = 3\). In \(x = -1\) gaat \(f'\) van positief naar negatief: daar ligt een maximum.",
    ),
    mk(
        r"Wat is een vergelijking van de raaklijn aan de grafiek van \(g(x) = x^{2} - 3x + 1\) in het punt met \(x = 4\)?",
        [r"\(y = 5x + 5\)", r"\(y = 4x - 11\)", r"\(y = 5x - 20\)", r"\(y = 5x - 15\)"],
        3,
        r"Richtingscoëfficiënt: \(g'(x) = 2x - 3\), dus \(g'(4) = 5\). Raakpunt: \(g(4) = 16 - 12 + 1 = 5\). Dan \(y - 5 = 5(x - 4)\), of \(y = 5x - 15\).",
    ),
    inv(
        r"Gegeven de rij met \(u_{n+1} = 2u_{n}\) en \(u_{1} = \frac{1}{16}\). Bereken de som van de eerste 10 termen. Schrijf het antwoord als breuk.",
        ["1023/16"],
        r"Een meetkundige rij met reden 2. \(S_{10} = u_{1} \cdot \dfrac{2^{10} - 1}{2 - 1} = \dfrac{1}{16} \cdot 1023 = \dfrac{1023}{16}\).",
    ),
    casus(
        r"De grafiek hoort bij \(f(x) = a \sin\big(b(x - c)\big) + d\), met \(a\) en \(b\) strikt positief.",
        [
            met_prent(f"{SINUS}.svg", inv(
                r"Hoeveel is \(b\)? Rond af op twee decimalen.",
                ["0,79"],
                r"Van top tot top is het 8 eenheden: de periode is 8. Dan \(b = \dfrac{2\pi}{8} = \dfrac{\pi}{4} \approx 0{,}79\).",
            )),
            met_prent(f"{SINUS}.svg", mk(
                r"Welke waarde van \(c\) past bij de grafiek?",
                [r"\(c = 3\)", r"\(c = -1\)", r"\(c = 1\)", r"\(c = 5\)"],
                2,
                r"De evenwichtslijn is \(y = 1\). In \(x = 1\) gaat de grafiek stijgend door die lijn: daar begint een periode. In \(x = -1\) ligt een minimum, in \(x = 3\) een top en in \(x = 5\) gaat ze dalend door de evenwichtslijn.",
            )),
        ],
    ),
    inv(
        r"Een punt \(P\) op de goniometrische cirkel heeft coördinaat \((-0{,}8;\ 0{,}6)\). Hoe groot is de hoek \(t\) (tussen \(0\) en \(2\pi\)) die bij \(P\) hoort, in radialen? Rond af op twee decimalen.",
        ["2,50", "2,5"],
        r"\(\sin t = 0{,}6\) en \(P\) ligt in het tweede kwadrant. \(t = \pi - \sin^{-1}(0{,}6) \approx 3{,}1416 - 0{,}6435 \approx 2{,}50\) rad. Let op: zet je toestel in radialen.",
    ),
    # --------------------------------------------------------------- statistiek
    casus(
        "Een verzekeraar bekijkt 400 fietsongevallen.\nMet helm: 18 met hoofdletsel, 182 zonder hoofdletsel (200 samen).\nZonder helm: 54 met hoofdletsel, 146 zonder hoofdletsel (200 samen).\nSamen: 72 met hoofdletsel, 328 zonder.",
        [
            mk(
                r"Met welke breuk komt \(P(\text{helm} \mid \text{hoofdletsel})\) overeen?",
                [r"\(\dfrac{18}{200}\)", r"\(\dfrac{18}{72}\)", r"\(\dfrac{18}{400}\)", r"\(\dfrac{72}{400}\)"],
                1,
                r"Na de streep staat de voorwaarde: je kijkt enkel naar de 72 ongevallen met hoofdletsel. Daarvan droegen er 18 een helm.",
            ),
            inv(
                "Hoe groot is de kans op hoofdletsel bij een fietser zonder helm? Geef het antwoord in procent.",
                ["27"],
                r"Enkel de 200 fietsers zonder helm tellen: \(\dfrac{54}{200} = 0{,}27\), dus \(27\) %.",
            ),
            inv(
                "Hoe groot is de kans dat een ongeval geen hoofdletsel gaf én de fietser een helm droeg? Geef het antwoord in procent.",
                ["45,5"],
                r"Hier is er geen voorwaarde: je deelt door alle 400 ongevallen. \(\dfrac{182}{400} = 0{,}455\), dus \(45{,}5\) %.",
            ),
        ],
    ),
    casus(
        "In een zakje zitten 6 rode en 4 gele snoepjes. Je neemt er blind twee, zonder het eerste terug te leggen. Je tekent een kansboom met eerst R1 of G1 en dan R2 of G2.",
        [
            mk(
                "Welke kans zet je op de tak van R1 naar G2?",
                [r"\(\dfrac{4}{10}\)", r"\(\dfrac{3}{9}\)", r"\(\dfrac{6}{9}\)", r"\(\dfrac{4}{9}\)"],
                3,
                "Na een rood snoepje zitten er nog 9 in het zakje, waarvan 4 geel. Omdat je niet teruglegt, veranderen de kansen op de tweede tak.",
            ),
            inv(
                "Hoe groot is de kans op twee snoepjes van een verschillende kleur? Schrijf het antwoord als vereenvoudigde breuk.",
                ["8/15"],
                r"Twee paden: \(\dfrac{6}{10} \cdot \dfrac{4}{9} + \dfrac{4}{10} \cdot \dfrac{6}{9} = \dfrac{24}{90} + \dfrac{24}{90} = \dfrac{48}{90} = \dfrac{8}{15}\).",
            ),
        ],
    ),
    inv(
        r"De levensduur van een ledlamp is normaal verdeeld met \(\mu = 8000\) uur en \(\sigma = 600\) uur. Vanaf hoeveel branduren hoort een lamp bij de \(5\) % lampen die het langst meegaan? Rond af op een geheel getal.",
        ["8987"],
        r"Je zoekt de grens met rechts \(5\) %, dus links \(95\) %. Met de kansrekenmachine (normaal, \(P(X \leq k) = 0{,}95\)) vind je \(k \approx 8986{,}9\). Of met de z-waarde: \(8000 + 1{,}645 \cdot 600 \approx 8987\).",
    ),
    inv(
        r"Het gewicht van eieren is normaal verdeeld met \(\mu = 62\) g en \(\sigma = 4\) g. Een kweker heeft 480 eieren. Hoeveel eieren verwacht je die zwaarder zijn dan 68 g? Rond af op een geheel getal.",
        ["32"],
        r"\(P(X > 68) \approx 0{,}0668\) (68 ligt \(1{,}5\sigma\) boven het gemiddelde). Verwacht aantal: \(480 \cdot 0{,}0668 \approx 32\) eieren.",
    ),
    klik(
        "Je ziet drie histogrammen. Klik op het histogram waarvan de variabele ongeveer normaal verdeeld is.",
        f"{HIST}.svg",
        [_paneelzone("C")],
        "Een normale verdeling geeft een symmetrische klokvorm met één top in het midden. A is scheef met een lange staart naar rechts, B heeft twee toppen.",
    ),
    casus(
        "Een tankstation noteert bij 20 tankbeurten hoeveel liter er getankt wordt. Typ de getallen in het rekenblad van de rekenmachine (knop S).\n" + _DATA_TEKST,
        [
            inv(
                r"Welke waarde vind je als schatter van het gemiddelde \(\mu\)? Geef het exacte gemiddelde.",
                ["36,825"],
                r"Tel de 20 getallen op en deel door 20: \(\bar{x} = \dfrac{736{,}5}{20} = 36{,}825\) liter. Het rekenblad geeft dat met =gemiddelde(…) of met de statistiek van één variabele.",
            ),
            inv(
                r"Welke waarde vind je als schatter van de standaardafwijking \(\sigma\)? Rond af op vijf decimalen.",
                ["7,91846"],
                r"Als schatter van \(\sigma\) gebruik je de standaardafwijking van de steekproef \(s\) (met \(n - 1\) in de noemer): \(s \approx 7{,}91846\). De versie met \(n\) in de noemer geeft \(7{,}71799\): die hoort hier niet.",
            ),
        ],
    ),
    mk(
        "Een milieudienst wil weten hoeveel nitraat er in het grondwater van de Kempen zit. Ze nemen een staal uit 60 putten, verspreid over de streek. Wat is de populatie?",
        [
            "De 60 putten waaruit een staal komt",
            "Het grondwater van de Kempen",
            "De nitraatwaarde in de 60 stalen",
            "Alle putten in Vlaanderen samen",
        ],
        1,
        "De populatie is alles waarover je iets wil besluiten: het grondwater van de Kempen. De 60 putten vormen de steekproef, de nitraatwaarde is de variabele.",
    ),
]
