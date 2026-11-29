"""Examentraining analyse — pittig (🌍 Beyond, wiskunde gevorderd).

Kim op 29 november 2026: na de examentraining bij wiskunde basis ook twee
delen voor wiskunde gevorderd. Van dit examen hebben we geen notities, dus de
leerstof komt uit de gewone hoofdstukken van het vak, in de vormen die bij het
examen wiskunde basis opvielen: grafisch oplossen en afronden op een gevraagd
aantal decimalen, een maximum zoeken met de rekenapp, een functie koppelen aan
haar afgeleide, een sinus aflezen, transformaties van een exponentiële functie
en een gemiddelde verandering uit een tabel. Eigen situaties en getallen.
Alle grafieken tekent Claude zelf (maak_prenten_wiskunde_beyond.py).
"""
import math

from .vormen import J, F, mk, inv, tabel, keuze, casus, klik, met_prent
from .prentmaat import venster, punt_zone, B as BREED
from .panelen import paneel, tekst, GROEN, BLAUW

AFG = venster("examen-afgeleide-derdegraads", -4, 3, -4, 6, 1, 1)
SIN = venster("examen-sinus-gevorderd", -1, 11, -2.5, 1.5, 1, 0.5)
OPP = venster("examen-oppervlakte-parabool", -1, 5, -1, 5, 1, 1)


def _fa(x):
    """De grafiek van f′: nulwaarde -2 (tekenwissel) en 1 (raakt de as)."""
    return (x + 2) * (x - 1) ** 2 / 2


def _sin(x):
    return 1.5 * math.sin(math.pi / 3 * (x + 0.5)) - 0.5


def _par(x):
    return -x * x + 4 * x


_F = {"1": lambda x: math.exp(x), "2": lambda x: 2 - x * x, "3": lambda x: math.sin(x)}
_KAND = {"P": lambda x: math.cos(x), "Q": lambda x: -2 * x, "R": lambda x: math.exp(x), "S": lambda x: -math.sin(x)}


def _koppel_svg():
    d = [tekst(BREED / 2, 28, "Bovenaan drie functies, onderaan vier mogelijke afgeleiden", 20)]
    for i, (lab, f) in enumerate(_F.items()):
        d += paneel(50 + i * 315, 45, 300, 270, f, GROEN, lab, xr=(-3.5, 3.5), yr=(-3, 4))
    for i, (lab, f) in enumerate(_KAND.items()):
        d += paneel(22 + i * 240, 340, 228, 280, f, BLAUW, lab, xr=(-3.5, 3.5), yr=(-3, 4))
    return d


KOPPEL = "examen-afgeleiden-koppelen-gevorderd"

GRAFIEKEN = [
    dict(naam=AFG, titel="De grafiek van f′ (niet van f)",
         krommen=[(_fa, "blauw", "f′", (-4, 3))], labelplek={"f′": (2.4, _fa(2.4))}, ijk_x=1, ijk_y=2),
    dict(naam=SIN, titel="f(x) = a·sin(b(x − c)) + d", krommen=[(_sin, "paars", "", (-1, 11))], ijk_x=1, ijk_y=0.5),
    dict(naam=OPP, titel="f(x) = −x² + 4x", krommen=[(_par, "groen", "", (-0.6, 4.6))],
         vlakken=[(_par, 0, 4, "#2f4a22")], ijk_x=1, ijk_y=1),
    dict(naam=KOPPEL, titel="", eigen=_koppel_svg),
]

PRENTEN = [dict(bestand=f"{g['naam']}.svg", zelf=True, wat=g["titel"] or g["naam"], vragen="examentraining analyse") for g in GRAFIEKEN]


VRAGEN = [
    mk(
        r"Gegeven: \(x > 0\). Waaraan is \(\sqrt[3]{x^{2}} \cdot x^{-1}\) gelijk?",
        [r"\(x^{-\frac{2}{3}}\)", r"\(x^{-\frac{1}{3}}\)", r"\(x^{\frac{1}{3}}\)", r"\(x^{-\frac{3}{2}}\)"],
        1,
        r"\(\sqrt[3]{x^{2}} = x^{\frac{2}{3}}\). Exponenten optellen: \(\frac{2}{3} + (-1) = -\frac{1}{3}\).",
    ),
    inv(
        r"Los op: \(\log_{2}(x + 3) + \log_{2}(x - 3) = 4\). Schrijf de oplossing.",
        ["5"],
        r"\(\log_{2}\big((x + 3)(x - 3)\big) = 4\), dus \(x^{2} - 9 = 16\) en \(x = 5\) of \(x = -5\). Voor \(x = -5\) bestaat \(\log_{2}(x - 3)\) niet, dus enkel \(x = 5\).",
    ),
    tabel(
        "Juist of fout over deze logaritmen?",
        [
            (r"\(\ln\left(e^{3}\right) = 3\)", J),
            (r"\(\log(a + b) = \log a \cdot \log b\)", F),
            (r"\(\log_{3}\dfrac{1}{9} = -2\)", J),
            (r"\(\ln 0 = 1\)", F),
        ],
        r"\(\ln\) en \(e^{x}\) heffen elkaar op. Voor een som bestaat geen rekenregel. \(3^{-2} = \frac{1}{9}\). \(\ln 0\) bestaat niet, \(\ln 1 = 0\).",
    ),
    inv(
        r"Los grafisch op met de rekenapp: \(e^{x} = 3 - x^{2}\). Geef de positieve oplossing op drie cijfers na de komma.",
        ["0,834"],
        r"Teken \(y = e^{x}\) en \(y = 3 - x^{2}\). Het snijpunt rechts van de \(y\)-as ligt bij \(x \approx 0{,}83449\), afgerond \(0{,}834\). Links is er nog een snijpunt met een negatieve \(x\).",
    ),
    keuze(
        r"Je maakt \(g(x) = -2 \cdot 3^{x - 1} + 4\) uit \(f(x) = 3^{x}\). Je verschuift de grafiek [[*1 eenheid naar rechts|1 eenheid naar links|4 eenheden naar rechts]], rekt ze verticaal uit met factor 2, spiegelt ze om de \(x\)-as en verschuift ze [[*4 eenheden naar boven|4 eenheden naar onder|2 eenheden naar boven]]. De horizontale asymptoot van \(g\) is [[*y = 4|y = 0|y = -4]].",
        r"\(x - 1\) in de exponent schuift naar rechts. Het min-teken spiegelt om de \(x\)-as, en \(+4\) schuift alles naar boven, ook de asymptoot \(y = 0\), die \(y = 4\) wordt.",
    ),
    inv(
        r"Koolstof-14 heeft een halveringstijd van 5730 jaar. Hoeveel procent van de koolstof-14 is er na 1000 jaar nog over? Rond af op één decimaal.",
        ["88,6"],
        r"Na \(t\) jaar is er \(0{,}5^{\frac{t}{5730}}\) over. \(0{,}5^{\frac{1000}{5730}} \approx 0{,}8861\), dus \(88{,}6\) %.",
    ),
    inv(
        r"Een bacteriecultuur groeit volgens \(N(t) = 200 \cdot e^{0{,}04t}\) met \(t\) in uren. Na hoeveel uur zijn er 500 bacteriën? Rond af op twee decimalen.",
        ["22,91"],
        r"\(e^{0{,}04t} = 2{,}5\), dus \(0{,}04t = \ln 2{,}5\) en \(t = \dfrac{\ln 2{,}5}{0{,}04} \approx 22{,}91\) uur.",
    ),
    inv(
        r"Wat is de rest bij de deling van \(x^{3} - 2x^{2} + 5\) door \(x + 2\)? Schrijf het getal.",
        ["-11"],
        r"Reststelling: de rest is \(p(-2) = -8 - 8 + 5 = -11\).",
    ),
    inv(
        r"Bereken \(\lim\limits_{x \to 2} \dfrac{x^{2} - 4}{x^{2} - x - 2}\). Schrijf het antwoord als breuk.",
        ["4/3"],
        r"Teller en noemer worden 0. Ontbinden: \(\dfrac{(x - 2)(x + 2)}{(x - 2)(x + 1)} = \dfrac{x + 2}{x + 1}\), en in \(x = 2\) geeft dat \(\dfrac{4}{3}\).",
    ),
    tabel(
        r"Juist of fout over de asymptoten van \(f(x) = \dfrac{2x^{2} + 1}{x^{2} - 9}\)?",
        [
            (r"De rechte \(x = 3\) is een verticale asymptoot.", J),
            (r"De rechte \(y = 2\) is een horizontale asymptoot.", J),
            (r"De rechte \(x = 9\) is een verticale asymptoot.", F),
            (r"De grafiek heeft een schuine asymptoot.", F),
        ],
        r"De noemer is 0 in \(x = 3\) en \(x = -3\), en de teller is daar niet 0. Teller en noemer hebben dezelfde graad: horizontale asymptoot \(y = \frac{2}{1} = 2\), dus geen schuine.",
    ),
    klik(
        r"Je ziet de grafiek van de afgeleide \(f'\). Klik op de plaats op de \(x\)-as waar \(f\) een extremum bereikt.",
        f"{AFG}.svg",
        [punt_zone(AFG, -2, 0, 30)],
        r"In \(x = -2\) gaat \(f'\) van negatief naar positief: daar ligt een minimum. In \(x = 1\) raakt \(f'\) de as maar blijft positief: \(f\) stijgt links en rechts, dus geen extremum.",
    ),
    met_prent(f"{KOPPEL}.svg", tabel(
        "Welke grafiek onderaan is de afgeleide van functie 1, 2 en 3?",
        [
            ("Afgeleide van functie 1", "R"),
            ("Afgeleide van functie 2", "Q"),
            ("Afgeleide van functie 3", "P"),
        ],
        "Functie 1 stijgt overal en steeds sneller, net als haar afgeleide: R, dezelfde kromme. Functie 2 is een bergparabool met top in x = 0: de helling is positief links en negatief rechts, een dalende rechte (Q). Functie 3 golft en heeft een top waar de afgeleide 0 wordt en daalt: P. S hoort bij geen enkele.",
        kolommen=["P", "Q", "R", "S"],
    )),
    casus(
        r"De concentratie van een geneesmiddel in het bloed is \(C(t) = 12t \cdot e^{-0{,}4t}\) (in mg per liter), \(t\) uur na de inname.",
        [
            inv(
                "Na hoeveel uur is de concentratie het hoogst? Geef het exacte getal.",
                ["2,5"],
                r"\(C'(t) = 12e^{-0{,}4t}(1 - 0{,}4t)\). Dat is 0 voor \(t = \dfrac{1}{0{,}4} = 2{,}5\). Ervoor is \(C'\) positief, erna negatief.",
            ),
            inv(
                "Hoe hoog is die grootste concentratie? Rond af op twee decimalen.",
                ["11,04"],
                r"\(C(2{,}5) = 30 \cdot e^{-1} \approx 11{,}04\) mg per liter. Met de rekenapp vind je hetzelfde maximum.",
            ),
        ],
    ),
    inv(
        "Een boer zet een rechthoekig weiland af langs een rivier. Langs de rivier komt geen draad, voor de drie andere zijden heeft hij 120 m draad. Hoe groot is de grootste oppervlakte die hij kan afzetten, in m²?",
        ["1800"],
        r"Met breedte \(x\) is de lengte \(120 - 2x\) en de oppervlakte \(A(x) = x(120 - 2x)\). \(A'(x) = 120 - 4x = 0\) geeft \(x = 30\), dus \(A = 30 \cdot 60 = 1800\) m².",
    ),
    mk(
        r"Wat is een vergelijking van de raaklijn aan de grafiek van \(f(x) = \ln x\) in het punt met \(x = e\)?",
        [r"\(y = \dfrac{x}{e} + 1\)", r"\(y = \dfrac{x}{e}\)", r"\(y = ex - e^{2} + 1\)", r"\(y = x - e + 1\)"],
        1,
        r"\(f(e) = 1\) en \(f'(x) = \dfrac{1}{x}\), dus \(f'(e) = \dfrac{1}{e}\). Dan \(y - 1 = \dfrac{1}{e}(x - e)\), of \(y = \dfrac{x}{e}\).",
    ),
    casus(
        "Voor f(x) = √x bereken je het differentiequotiënt over [x, 4] of [4, x].\nx = 3,9: 0,251582\nx = 3,99: 0,250156\nx = 3,999: 0,250016\nx = 4,01: 0,249844\nx = 4,1: 0,248457",
        [
            inv(
                r"Welk getal benaderen die differentiequotiënten? Dat is \(f'(4)\). Schrijf het als kommagetal.",
                ["0,25"],
                r"Van links en van rechts komen de waarden dicht bij \(0{,}25\). Controle: \(f'(x) = \dfrac{1}{2\sqrt{x}}\), dus \(f'(4) = \dfrac{1}{4}\).",
            ),
        ],
    ),
    inv(
        r"Gegeven \(f(x) = x^{2} \cdot e^{x}\). Bereken \(f'(1)\). Rond af op twee decimalen.",
        ["8,15"],
        r"Productregel: \(f'(x) = 2x \cdot e^{x} + x^{2} \cdot e^{x}\). Dan \(f'(1) = 2e + e = 3e \approx 8{,}15\).",
    ),
    casus(
        r"De grafiek hoort bij \(f(x) = a \sin\big(b(x - c)\big) + d\), met \(a\) en \(b\) strikt positief.",
        [
            met_prent(f"{SIN}.svg", inv(
                r"Hoeveel is \(b\)? Rond af op twee decimalen.",
                ["1,05"],
                r"Van top tot top is het 6 eenheden: de periode is 6. Dan \(b = \dfrac{2\pi}{6} = \dfrac{\pi}{3} \approx 1{,}05\).",
            )),
            met_prent(f"{SIN}.svg", mk(
                r"Hoeveel zijn \(a\) en \(d\)?",
                [r"\(a = 2\) en \(d = 0\)", r"\(a = 1\) en \(d = -0{,}5\)", r"\(a = 1{,}5\) en \(d = 0{,}5\)", r"\(a = 1{,}5\) en \(d = -0{,}5\)"],
                3,
                r"De grafiek gaat van \(-2\) tot \(1\). De evenwichtslijn ligt in het midden: \(d = -0{,}5\). De amplitude is de afstand van die lijn tot een top: \(a = 1{,}5\).",
            )),
        ],
    ),
    inv(
        r"Los op in \([0, 2\pi]\): \(\sin x = 0{,}4\). Geef de grootste oplossing op drie cijfers na de komma.",
        ["2,730"],
        r"\(\sin^{-1}(0{,}4) \approx 0{,}412\). De tweede oplossing in \([0, 2\pi]\) is \(\pi - 0{,}412 \approx 2{,}730\). Zet je toestel in radialen.",
    ),
    inv(
        r"Een meetkundige rij heeft \(u_{1} = 81\) en reden \(q = \frac{1}{3}\). Hoeveel is de som van alle termen? Schrijf het als kommagetal.",
        ["121,5"],
        r"Omdat \(|q| < 1\) bestaat de som: \(S = \dfrac{u_{1}}{1 - q} = \dfrac{81}{\frac{2}{3}} = 121{,}5\).",
    ),
    inv(
        "Noor loopt op dag 1 twee km. Elke dag loopt ze 0,5 km meer dan de dag ervoor. Na hoeveel dagen heeft ze in totaal minstens 100 km gelopen?",
        ["17"],
        r"Een rekenkundige rij: \(S_{n} = \dfrac{n}{2}\big(4 + 0{,}5(n - 1)\big)\). \(S_{16} = 92\) en \(S_{17} = 102\), dus na 17 dagen.",
    ),
    mk(
        r"Welke functie is een primitieve van \(f(x) = 3x^{2} - \dfrac{4}{x}\) (voor \(x > 0\))?",
        [r"\(F(x) = 6x + \dfrac{4}{x^{2}}\)", r"\(F(x) = x^{3} - 4x^{-2}\)", r"\(F(x) = x^{3} - 4\ln x + 7\)", r"\(F(x) = x^{3} + 4\ln x\)"],
        2,
        r"Een primitieve van \(3x^{2}\) is \(x^{3}\), van \(\dfrac{1}{x}\) is \(\ln x\). De constante 7 mag erbij: ook die afleiden geeft \(f\).",
    ),
    met_prent(f"{OPP}.svg", inv(
        r"Bereken de oppervlakte van het gekleurde gebied tussen de grafiek van \(f(x) = -x^{2} + 4x\) en de \(x\)-as. Schrijf het antwoord als breuk.",
        ["32/3"],
        r"De nulwaarden zijn 0 en 4. \(\int_{0}^{4} (-x^{2} + 4x)\,dx = \left[-\dfrac{x^{3}}{3} + 2x^{2}\right]_{0}^{4} = -\dfrac{64}{3} + 32 = \dfrac{32}{3}\).",
    )),
    inv(
        r"Bereken de oppervlakte van het gebied tussen de grafieken van \(y = x\) en \(y = x^{2}\). Schrijf het antwoord als breuk.",
        ["1/6"],
        r"Ze snijden in \(x = 0\) en \(x = 1\), en daartussen ligt \(y = x\) boven. \(\int_{0}^{1} (x - x^{2})\,dx = \dfrac{1}{2} - \dfrac{1}{3} = \dfrac{1}{6}\).",
    ),
    tabel(
        r"Juist of fout over integralen van \(\sin x\)?",
        [
            (r"\(\int_{0}^{\pi} \sin x\,dx = 2\)", J),
            (r"\(\int_{0}^{2\pi} \sin x\,dx = 0\)", J),
            (r"De oppervlakte tussen de grafiek van \(\sin x\) en de \(x\)-as op \([0, 2\pi]\) is 0.", F),
            (r"\(\int_{\pi}^{2\pi} \sin x\,dx = 2\)", F),
        ],
        r"Op \([\pi, 2\pi]\) ligt de grafiek onder de as: die integraal is \(-2\). Samen met de \(+2\) van \([0, \pi]\) geeft dat 0, maar de oppervlakte is \(2 + 2 = 4\).",
    ),
    casus(
        "Een tas thee koelt af. Je meet de temperatuur.\nTijd (min): 0 | 5 | 10 | 25 | 40\nTemperatuur (°C): 90 | 78 | 69 | 52 | 43",
        [
            inv(
                "Wat is de gemiddelde verandering van de temperatuur tussen minuut 10 en minuut 25, in °C per minuut? Rond af op twee decimalen.",
                ["-1,13"],
                r"\(\dfrac{52 - 69}{25 - 10} = \dfrac{-17}{15} \approx -1{,}13\) °C per minuut. Het min-teken toont dat de temperatuur daalt.",
            ),
        ],
    ),
    inv(
        r"De functie \(f\) is \(x^{2} + a\) voor \(x < 2\) en \(3x - 1\) voor \(x \geq 2\). Voor welke waarde van \(a\) is \(f\) continu in \(x = 2\)?",
        ["1"],
        r"De linkerlimiet is \(4 + a\), de functiewaarde en rechterlimiet \(3 \cdot 2 - 1 = 5\). Gelijk als \(a = 1\).",
    ),
    inv(
        r"Een gemeente telt \(N(t) = 1200 \cdot 1{,}05^{t}\) leden van de jeugdbeweging, met \(t = 0\) in 2020. In welk jaar zijn het er voor het eerst meer dan 2000?",
        ["2031"],
        r"\(1{,}05^{t} > \dfrac{5}{3}\) geeft \(t > \dfrac{\log(5/3)}{\log 1{,}05} \approx 10{,}47\). Het eerste gehele jaar is \(t = 11\): 2031.",
    ),
]
