"""Examentraining statistiek, algebra en ruimte — pittig (🌍 Beyond, wiskunde gevorderd).

Tweede deel van de examentraining (Kim, 29 november 2026). Kansen met een
kruistabel en een kansboom, de binomiale en de normale verdeling (ook
omgekeerd), beslissen welk histogram normaal verdeeld is, een dataset
doorrekenen in het rekenblad, een hypothesetoets, samenhang en oorzaak, en
daarna complexe getallen, matrices, stelsels, vectoren, rechten en vlakken,
groepen, een algoritme en het binomium. Alles uit de gewone hoofdstukken van
het vak, in de vormen van het examen. Eigen situaties en getallen.
"""
from .vormen import J, F, mk, inv, tabel, casus, klik, met_prent
from .prentmaat import pix_zone, kansboom, s_tekst, B as BREED
from .panelen import paneel, tekst, ORANJE

# ---------------------------------------------------------------- kansboom
_BOOM, _MIDDEN, _KNOPEN = kansboom(
    (90, 320),
    [("ziek", "0,02", (330, 170)), ("niet ziek", "0,98", (330, 470))],
    {
        "ziek": [("positief", "0,95", (680, 95)), ("negatief", "0,05", (680, 245))],
        "niet ziek": [("positief", "0,10", (680, 395)), ("negatief", "0,90", (680, 545))],
    },
)


def _boom_svg():
    return [s_tekst(BREED / 2, 36, "Een test op een zeldzame ziekte", 22, vet=True), *_BOOM]


# ---------------------------------------------------------------- histogrammen
_HIST = {
    "A": [(i, 1, h) for i, h in enumerate([0.5, 1.4, 3.2, 5.8, 8.1, 7.9, 5.6, 3.0, 1.3, 0.4])],
    "B": [(i, 1, h) for i, h in enumerate([5, 5.4, 4.8, 5.2, 5.1, 4.9, 5.3, 5, 4.7, 5.2])],
    "C": [(i, 1, h) for i, h in enumerate([0.4, 0.8, 1.2, 1.8, 2.6, 3.6, 5, 6.6, 8.4, 6])],
}
_TITELS = {"A": "Gewicht van 500 broden", "B": "Laatste cijfer van een gsm-nummer", "C": "Leeftijd bij overlijden"}
_HP = {k: (25 + i * 325, 70, 300, 520) for i, k in enumerate(_HIST)}


def _hist_svg():
    d = [tekst(BREED / 2, 30, "Drie histogrammen", 20)]
    for k, (x0, y0, w, h) in _HP.items():
        d += paneel(x0, y0, w, h, None, ORANJE, k, xr=(-0.5, 10.5), yr=(0, 9), staven=_HIST[k])
        d.append(tekst(x0 + w / 2 + 12, y0 + 26, _TITELS[k], 15, vet=False))
    return d


BOOM = "examen-kansboom-ziektetest"
HIST = "examen-histogrammen-gevorderd"

GRAFIEKEN = [
    dict(naam=BOOM, titel="", eigen=_boom_svg),
    dict(naam=HIST, titel="", eigen=_hist_svg),
]

PRENTEN = [dict(bestand=f"{g['naam']}.svg", zelf=True, wat=g["naam"], vragen="examentraining statistiek") for g in GRAFIEKEN]

DATA = [10.4, 13.0, 14.0, 11.6, 10.3, 12.3, 13.2, 14.2, 10.5, 10.3, 13.5, 13.2, 14.9, 14.0, 12.2, 12.0]
_DATA_TEKST = "; ".join(f"{x:.1f}".replace(".", ",") for x in DATA)


VRAGEN = [
    # ------------------------------------------------------------ statistiek
    casus(
        "Een school volgt 500 leerlingen tijdens de winter.\nGevaccineerd: 15 kregen griep, 285 niet (300 samen).\nNiet gevaccineerd: 40 kregen griep, 160 niet (200 samen).\nSamen: 55 kregen griep, 445 niet.",
        [
            mk(
                r"Met welke breuk komt \(P(\text{gevaccineerd} \mid \text{griep})\) overeen?",
                [r"\(\dfrac{15}{300}\)", r"\(\dfrac{15}{500}\)", r"\(\dfrac{15}{55}\)", r"\(\dfrac{55}{500}\)"],
                2,
                r"De voorwaarde staat na de streep: je kijkt enkel naar de 55 leerlingen met griep. Daarvan waren er 15 gevaccineerd.",
            ),
            inv(
                "Hoe groot is de kans op griep bij een leerling die niet gevaccineerd is? Geef het antwoord in procent.",
                ["20"],
                r"Enkel de 200 niet-gevaccineerden tellen: \(\dfrac{40}{200} = 0{,}20\), dus \(20\) %.",
            ),
            inv(
                "Hoe groot is de kans dat een leerling gevaccineerd is én geen griep kreeg? Geef het antwoord in procent.",
                ["57"],
                r"Geen voorwaarde, dus delen door alle 500: \(\dfrac{285}{500} = 0{,}57\), of \(57\) %.",
            ),
        ],
    ),
    casus(
        "Een ziekte komt voor bij 2 % van de mensen. Een test is positief bij 95 % van de zieken en bij 10 % van de gezonde mensen. De kansboom toont dat.",
        [
            met_prent(f"{BOOM}.svg", inv(
                "Hoe groot is de kans dat de test positief is bij een willekeurige persoon? Schrijf het als kommagetal.",
                ["0,117"],
                r"Twee paden eindigen op positief: \(0{,}02 \cdot 0{,}95 + 0{,}98 \cdot 0{,}10 = 0{,}019 + 0{,}098 = 0{,}117\).",
            )),
            met_prent(f"{BOOM}.svg", inv(
                "De test is positief. Hoe groot is de kans dat de persoon echt ziek is? Geef het antwoord in procent, op één decimaal.",
                ["16,2"],
                r"\(P(\text{ziek} \mid \text{positief}) = \dfrac{0{,}019}{0{,}117} \approx 0{,}162\), dus ongeveer \(16{,}2\) %. Omdat de ziekte zeldzaam is, zijn de meeste positieve tests vals alarm.",
            )),
        ],
    ),
    inv(
        r"Bij een toets met 10 meerkeuzevragen met elk 4 opties gok je op elke vraag. Hoe groot is de kans op precies 3 juiste antwoorden? Rond af op vier decimalen.",
        ["0,2503"],
        r"Binomiaal met \(n = 10\) en \(p = 0{,}25\): \(\binom{10}{3} \cdot 0{,}25^{3} \cdot 0{,}75^{7} \approx 0{,}2503\).",
    ),
    inv(
        r"Bij dezelfde toets (10 vragen, kans \(0{,}25\) per vraag): hoe groot is de kans op minstens één juist antwoord? Rond af op vier decimalen.",
        ["0,9437"],
        r"Complement: \(1 - P(X = 0) = 1 - 0{,}75^{10} \approx 0{,}9437\).",
    ),
    inv(
        "Een fietsslot heeft een code van 4 cijfers, en elk cijfer van 0 tot 9 komt er hoogstens één keer in voor. Hoeveel codes zijn er?",
        ["5040"],
        r"De volgorde telt en er is geen herhaling: een variatie. \(10 \cdot 9 \cdot 8 \cdot 7 = 5040\).",
    ),
    inv(
        r"Het gewicht van pakken koffie is normaal verdeeld met \(\mu = 500\) g en \(\sigma = 8\) g. Vanaf welk gewicht hoort een pak bij de \(2\) % zwaarste? Rond af op twee decimalen.",
        ["516,43"],
        r"Links van de grens ligt \(98\) %. De kansrekenmachine (normaal, \(P(X \leq k) = 0{,}98\)) geeft \(k \approx 516{,}43\) g. Met de z-waarde: \(500 + 2{,}054 \cdot 8\).",
    ),
    inv(
        r"De lengte van volwassen mannen in een stad is normaal verdeeld met \(\mu = 175\) cm en \(\sigma = 7\) cm. In een groep van 1200 mannen: hoeveel verwacht je er kleiner dan 165 cm? Rond af op een geheel getal.",
        ["92"],
        r"\(P(X < 165) \approx 0{,}0766\). Verwacht aantal: \(1200 \cdot 0{,}0766 \approx 92\).",
    ),
    klik(
        "Je ziet drie histogrammen. Klik op het histogram waarvan de variabele ongeveer normaal verdeeld is.",
        f"{HIST}.svg",
        [pix_zone(*_HP["A"])],
        "A is symmetrisch en klokvormig met één top in het midden. B is vlak: elk cijfer komt even vaak voor. C is scheef met een lange staart naar links.",
    ),
    casus(
        "Een wielrenner noteert 16 keer de tijd (in minuten) die hij nodig heeft voor dezelfde beklimming. Typ de getallen in het rekenblad van de rekenmachine (knop S).\n" + _DATA_TEKST,
        [
            inv(
                r"Welke waarde vind je voor het steekproefgemiddelde \(\bar{x}\)? Geef het exacte getal.",
                ["12,475"],
                r"De som is \(199{,}6\). \(\bar{x} = \dfrac{199{,}6}{16} = 12{,}475\) minuten.",
            ),
            inv(
                r"Welke waarde vind je als schatter van de standaardafwijking \(\sigma\)? Rond af op vijf decimalen.",
                ["1,51987"],
                r"Als schatter van \(\sigma\) neem je de steekproefstandaardafwijking \(s\), met \(n - 1\) in de noemer: \(s \approx 1{,}51987\). Met \(n\) in de noemer krijg je \(1{,}47161\): die hoort hier niet.",
            ),
        ],
    ),
    casus(
        r"Een fabrikant zegt dat zijn pakken gemiddeld 500 g wegen, met \(\sigma = 8\) g. Een consumentenorganisatie weegt 16 pakken en vindt \(\bar{x} = 496{,}5\) g. Ze toetst \(H_{0}: \mu = 500\) tegen \(H_{1}: \mu < 500\) met \(\alpha = 0{,}05\).",
        [
            inv(
                r"Hoe groot is de p-waarde? Rond af op vier decimalen.",
                ["0,0401"],
                r"Het steekproefgemiddelde heeft standaardafwijking \(\dfrac{8}{\sqrt{16}} = 2\). \(z = \dfrac{496{,}5 - 500}{2} = -1{,}75\), en \(P(Z \leq -1{,}75) \approx 0{,}0401\).",
            ),
            mk(
                "Wat besluit de consumentenorganisatie?",
                [
                    r"\(H_{0}\) niet verwerpen: de pakken wegen gemiddeld 500 g",
                    r"\(H_{0}\) verwerpen: de pakken wegen gemiddeld minder dan 500 g",
                    r"\(H_{0}\) verwerpen: de pakken wegen gemiddeld 496,5 g",
                    r"\(H_{1}\) verwerpen: de pakken wegen gemiddeld meer dan 500 g",
                ],
                1,
                r"De p-waarde \(0{,}0401\) is kleiner dan \(\alpha = 0{,}05\). Je verwerpt \(H_{0}\) en aanvaardt \(H_{1}\). Dat het gemiddelde precies 496,5 g is, bewijst de toets niet.",
            ),
        ],
    ),
    tabel(
        r"In zomerse weken is er een sterke samenhang (\(r = 0{,}85\)) tussen de verkoop van ijsjes en de verkoop van zonnecrème. Juist of fout?",
        [
            ("Wie ijsjes eet, gaat daardoor zonnecrème kopen.", F),
            ("Een derde factor, zoals het weer, kan beide verklaren.", J),
            ("In weken met veel ijsverkoop wordt meestal ook veel zonnecrème verkocht.", J),
            ("Minder ijsjes verkopen zou de verkoop van zonnecrème doen dalen.", F),
        ],
        "Samenhang is nog geen oorzaak. Warm en zonnig weer doet beide stijgen. Wie het ijs weghaalt, verandert niets aan het weer.",
    ),
    # ------------------------------------------------- algebra en ruimte
    inv(
        r"Bereken \((2 + 3i)(1 - i)\). Schrijf het antwoord als \(a + bi\).",
        ["5+i", "5 + i", "5+1i", "5 + 1i"],
        r"\(2 - 2i + 3i - 3i^{2} = 2 + i + 3 = 5 + i\), want \(i^{2} = -1\).",
    ),
    inv(
        r"Hoe groot is de modulus van \(z = 3 - 4i\)?",
        ["5"],
        r"\(|z| = \sqrt{3^{2} + (-4)^{2}} = \sqrt{25} = 5\).",
    ),
    mk(
        r"Wat zijn de oplossingen in \(\mathbb{C}\) van \(z^{2} + 4z + 13 = 0\)?",
        [r"\(2 \pm 3i\)", r"\(-2 \pm 3i\)", r"\(-4 \pm 6i\)", r"\(-2 \pm 9i\)"],
        1,
        r"\(D = 16 - 52 = -36 = (6i)^{2}\). Dan \(z = \dfrac{-4 \pm 6i}{2} = -2 \pm 3i\).",
    ),
    inv(
        r"Gegeven \(A = \begin{pmatrix} 1 & 2 \\ 0 & -1 \end{pmatrix}\) en \(B = \begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}\). Welk getal staat in de eerste rij en de tweede kolom van \(A \cdot B\)?",
        ["9"],
        r"Eerste rij van \(A\) maal tweede kolom van \(B\): \(1 \cdot 1 + 2 \cdot 4 = 9\).",
    ),
    inv(
        r"Hoeveel is de determinant van \(\begin{pmatrix} 3 & 5 \\ 2 & 4 \end{pmatrix}\)?",
        ["2"],
        r"\(3 \cdot 4 - 5 \cdot 2 = 12 - 10 = 2\). Omdat die niet 0 is, heeft de matrix een inverse.",
    ),
    inv(
        r"Los op met de rekenapp: \(x + y + z = 6\), \(2x - y + z = 3\) en \(x + 2y - z = 2\). Hoeveel is \(z\)?",
        ["3"],
        r"De oplossing is \(x = 1\), \(y = 2\), \(z = 3\). Controle in de derde vergelijking: \(1 + 4 - 3 = 2\).",
    ),
    inv(
        "Van de klanten van fitnesszaal A blijft elk jaar 80 % bij A en gaat 20 % naar B. Van de klanten van B gaat elk jaar 30 % naar A en blijft 70 % bij B. Nu heeft A 1000 klanten en B nog geen. Hoeveel klanten heeft A na twee jaar?",
        ["700"],
        r"Na één jaar: A heeft 800, B heeft 200. Na twee jaar: A heeft \(0{,}8 \cdot 800 + 0{,}3 \cdot 200 = 640 + 60 = 700\).",
    ),
    inv(
        r"Hoe groot is de afstand tussen de punten \(A(1, 2, -1)\) en \(B(4, -2, 11)\)?",
        ["13"],
        r"\(\overrightarrow{AB} = (3, -4, 12)\) en \(|AB| = \sqrt{9 + 16 + 144} = \sqrt{169} = 13\).",
    ),
    inv(
        r"Voor welke waarde van \(k\) staan \(\vec{u} = (2, -1, 3)\) en \(\vec{v} = (1, k, 2)\) loodrecht op elkaar?",
        ["8"],
        r"Loodrecht als het scalair product 0 is: \(2 - k + 6 = 0\), dus \(k = 8\).",
    ),
    mk(
        r"Welk punt ligt op de rechte \(\overrightarrow{OP} = (1, 0, 2) + t \cdot (2, 1, -1)\)?",
        [r"\((3, 1, 3)\)", r"\((5, 2, 0)\)", r"\((2, 1, -1)\)", r"\((5, 2, 4)\)"],
        1,
        r"Met \(t = 2\): \((1 + 4, 0 + 2, 2 - 2) = (5, 2, 0)\). Bij de andere punten geeft elke coördinaat een andere \(t\).",
    ),
    mk(
        r"Wat is een vergelijking van het vlak door \(A(1, 0, 0)\) met normaalvector \((2, -1, 3)\)?",
        [r"\(2x - y + 3z = 0\)", r"\(x - 2y + 3z = 1\)", r"\(2x - y + 3z = 2\)", r"\(2x + y + 3z = 1\)"],
        2,
        r"De normaalvector geeft \(2x - y + 3z = d\). Punt \(A\) invullen: \(d = 2\).",
    ),
    tabel(
        "Is dit een groep? Juist of fout?",
        [
            (r"\((\mathbb{Z}, +)\) is een groep.", J),
            (r"\((\mathbb{N}, +)\) is een groep.", F),
            (r"\((\mathbb{R}_{0}, \cdot)\) is een groep.", J),
            (r"\((\mathbb{Z}, \cdot)\) is een groep.", F),
        ],
        r"In \(\mathbb{N}\) heeft 3 geen tegengestelde, in \(\mathbb{Z}\) heeft 2 geen omgekeerde voor de vermenigvuldiging. In \(\mathbb{R}_{0}\) heeft elk getal een omgekeerde.",
    ),
    inv(
        "Een programma begint met s = 0. Daarna herhaalt het voor i = 1, 2, 3, 4 en 5 de opdracht s = s + i · i. Welke waarde heeft s op het einde?",
        ["55"],
        r"\(1 + 4 + 9 + 16 + 25 = 55\): de som van de eerste vijf kwadraten.",
    ),
    inv(
        r"Wat is de coëfficiënt van \(x^{3}\) in \((2x + 1)^{5}\)?",
        ["80"],
        r"Binomium van Newton: de term met \(x^{3}\) is \(\binom{5}{3}(2x)^{3} \cdot 1^{2} = 10 \cdot 8x^{3} = 80x^{3}\).",
    ),
]
