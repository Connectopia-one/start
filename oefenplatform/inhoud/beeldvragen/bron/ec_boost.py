"""Beelden bij gewone vragen van economie 🚀 Boost doorstroom.

Zelf getekend: schema's, grafieken, facturen en T-rekeningen. Wat gevraagd
wordt, staat er als vraagteken op; de uitkomst of het begrip staat er nooit op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
from teken import (Prent, mens, huis, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "economie-boost"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def assen(p, x0, y0, b, h, xt, yt):
    p.pijl(x0, y0, x0 + b, y0, DONKER, 4)
    p.pijl(x0, y0, x0, y0 - h, DONKER, 4)
    p.tekst(x0 + b - 6, y0 + 34, xt, 24, "end")
    p.tekst(x0 - 12, y0 - h + 4, yt, 24, "end")


def blok(p, x, y, b, h, t, vul=LICHTGRIJS, g=26):
    p.rect(x, y, b, h, vul, DONKER, 14, 3)
    regels = t.split("\n")
    for i, r in enumerate(regels):
        p.tekst(x + b / 2, y + h / 2 + 9 + (i - (len(regels) - 1) / 2) * (g + 6), r, g, vet=True)


def factuur(p, regels, x=170, y=30, b=460):
    """regels: lijst (links, rechts, vet)."""
    h = 70 + 52 * len(regels)
    p.rect(x, y, b, h, "#ffffff", DONKER, 10, 3)
    p.rect(x, y, b, 56, "#eef3e6", DONKER, 10, 3)
    p.tekst(x + 24, y + 38, "FACTUUR", 28, "start", GROEN, True)
    for i, (l, r, vet) in enumerate(regels):
        yy = y + 100 + i * 52
        if vet:
            p.lijn(x + 20, yy - 34, x + b - 20, yy - 34, DONKER, 2)
        p.tekst(x + 24, yy, l, 25, "start", vet=vet)
        if r == "?":
            vraag(p, x + b - 40, yy + 4, 40)
        else:
            p.tekst(x + b - 24, yy, r, 25, "end", vet=vet)


def trekening(p, x, y, titel, b=320, h=220):
    p.tekst(x + b / 2, y, titel, 28, vet=True)
    p.lijn(x, y + 18, x + b, y + 18, DONKER, 4)
    p.lijn(x + b / 2, y + 18, x + b / 2, y + h, DONKER, 4)
    p.tekst(x + 16, y + 52, "D", 26, "start", GRIJS, True)
    p.tekst(x + b - 16, y + 52, "C", 26, "end", GRIJS, True)


def fabriek(p, x, y, k=1.0):
    p.rect(x, y - 90 * k, 150 * k, 90 * k, "#d8d3c4", DONKER, 0, 3)
    p.veelhoek([(x, y - 90 * k), (x + 50 * k, y - 125 * k), (x + 50 * k, y - 90 * k), (x + 100 * k, y - 125 * k),
                (x + 100 * k, y - 90 * k), (x + 150 * k, y - 125 * k), (x + 150 * k, y - 90 * k)], "#c9c2b0", DONKER, 3)
    p.rect(x + 110 * k, y - 175 * k, 22 * k, 60 * k, "#a39d8a", DONKER, 0, 3)
    p.rect(x + 55 * k, y - 45 * k, 40 * k, 45 * k, BRUIN, DONKER, 0, 3)


def winkel(p, x, y, k=1.0, t="WINKEL"):
    p.rect(x, y - 110 * k, 170 * k, 110 * k, "#f3e3c3", DONKER, 0, 3)
    p.rect(x - 8 * k, y - 140 * k, 186 * k, 34 * k, ROOD, DONKER, 4, 3)
    p.tekst(x + 85 * k, y - 114 * k, t, int(22 * k), kleur="#ffffff", vet=True)
    p.rect(x + 20 * k, y - 80 * k, 60 * k, 50 * k, LICHTBLAUW, DONKER, 0, 3)
    p.rect(x + 105 * k, y - 75 * k, 44 * k, 75 * k, BRUIN, DONKER, 0, 3)


def vrachtwagen(p, x, y):
    p.rect(x, y - 80, 150, 80, "#e8e8e8", DONKER, 4, 3)
    p.rect(x + 150, y - 60, 60, 60, BLAUW, DONKER, 6, 3)
    p.rect(x + 165, y - 52, 32, 24, LICHTBLAUW, DONKER, 2, 2)
    for xx in (x + 35, x + 120, x + 185):
        p.cirkel(xx, y + 6, 16, DONKER, DONKER, 0)
        p.cirkel(xx, y + 6, 6, "#cccccc", "none", 0)


# ── De economische kringloop ────────────────────────────────────────────────
p = prent("kringloop-leeg", "Gezinnen en bedrijven met twee stromen die rondlopen, zonder uitleg bij de pijlen")
blok(p, 60, 190, 210, 110, "Gezinnen", "#f3e3c3")
blok(p, 530, 190, 210, 110, "Bedrijven", "#dbe8f5")
p.boogpijl("M200,180 C260,40 540,40 600,180", BLAUW, 6)
p.boogpijl("M600,320 C540,460 260,460 200,320", BLAUW, 6)
p.boogpijl("M250,150 C320,90 480,90 550,150", ORANJE, 6)
p.boogpijl("M550,350 C480,410 320,410 250,350", ORANJE, 6)
vraag(p, 400, 265, 56)

p = prent("inkomen-verdelen", "Een balk van 2 500 euro loon, met stukken voor belasting en sparen en een vraagteken voor wat overblijft")
p.tekst(400, 70, "loon: 2 500 euro", 32, vet=True)
p.rect(60, 120, 680, 90, "#eef3e6", DONKER, 8, 3)
p.rect(60, 120, 163, 90, "#f2c7c0", DONKER, 8, 3)
p.rect(223, 120, 82, 90, "#cfe3f5", DONKER, 0, 3)
p.tekst(141, 255, "belasting", 24, vet=True)
p.tekst(141, 285, "600 euro", 24)
p.tekst(264, 330, "sparen", 24, vet=True)
p.tekst(264, 360, "300 euro", 24)
p.lijn(264, 210, 264, 305, GRIJS, 2)
vraag(p, 522, 182, 56)
p.tekst(522, 260, "besteden", 26, vet=True)

# ── Productie en bbp ────────────────────────────────────────────────────────
p = prent("haven-winkel", "Een vrachtwagen rijdt goederen van een haven met containers naar een winkel")
p.rect(0, 420, 800, 80, "#d9d4c4", "none", 0, 0)
p.rect(0, 380, 150, 40, LICHTBLAUW, "none", 0, 0)
for i, k in enumerate((ROOD, BLAUW, GROEN, ORANJE)):
    p.rect(20 + (i % 2) * 70, 300 - (i // 2) * 40, 66, 38, k, DONKER, 2, 2)
p.lijn(30, 200, 30, 380, DONKER, 6)
p.lijn(30, 200, 150, 200, DONKER, 6)
p.lijn(140, 200, 140, 250, DONKER, 3)
p.tekst(85, 180, "haven", 26, vet=True)
vrachtwagen(p, 280, 410)
p.pijl(300, 300, 470, 300, GROEN, 6, 24)
winkel(p, 580, 420, 1.0)

p = prent("bbp-per-inwoner", "Een land met 600 miljard euro productie en 12 miljoen inwoners, en een vraagteken per inwoner")
p.rect(60, 80, 300, 160, "#eef3e6", GROEN, 16, 4)
p.tekst(210, 145, "bbp", 30, vet=True)
p.tekst(210, 195, "600 miljard euro", 28, vet=True)
for i in range(10):
    mens(p, 90 + i * 28, 420, 1.0)
p.tekst(210, 470, "12 miljoen inwoners", 26, vet=True)
p.pijl(400, 260, 520, 260, DONKER, 5, 22)
mens(p, 620, 330, 1.8, GROEN)
p.tekst(620, 400, "per inwoner", 26, vet=True)
vraag(p, 700, 230, 56)

# ── Groei, welvaart en welzijn ──────────────────────────────────────────────
p = prent("twee-landen-groei", "Twee staven: land A met 40 000 euro per inwoner, land B met 4 000 euro, en bij allebei +3 %")
assen(p, 120, 440, 600, 400, "", "")
p.tekst(140, 50, "bbp per inwoner", 24, "start")
p.rect(230, 120, 140, 320, LICHTBLAUW, DONKER, 0, 3)
p.rect(480, 405, 140, 35, "#f1d36b", DONKER, 0, 3)
p.tekst(300, 105, "40 000 euro", 26, vet=True)
p.tekst(550, 390, "4 000 euro", 26, vet=True)
p.tekst(300, 480, "land A", 26, vet=True)
p.tekst(550, 480, "land B", 26, vet=True)
p.tekst(300, 260, "+3 %", 34, kleur=GROEN, vet=True)
p.tekst(550, 330, "+3 %", 34, kleur=GROEN, vet=True)

# ── Nut en indifferentiecurven ──────────────────────────────────────────────
p = prent("indifferentie-A-B", "Twee bolle indifferentiecurven; punt A ligt op de hoogste, punt B op de laagste")
assen(p, 110, 450, 620, 420, "goed x", "goed y")
p.pad("M170,110 Q230,360 640,400", "none", BLAUW, 5)
p.pad("M260,70 Q330,280 700,320", "none", GROEN, 5)
p.cirkel(258, 296, 11, DONKER, DONKER, 0)
p.tekst(232, 290, "B", 30, vet=True)
p.cirkel(395, 238, 11, DONKER, DONKER, 0)
p.tekst(420, 230, "A", 30, vet=True)

# ── Budgetlijn ──────────────────────────────────────────────────────────────
p = prent("budgetlijn-snijpunt", "Een budgetlijn: 100 euro, x kost 10 euro, y kost 20 euro; vraagteken waar de lijn de y-as snijdt")
assen(p, 120, 450, 620, 410, "x", "y")
p.lijn(120, 200, 650, 450, BLAUW, 6)
p.cirkel(120, 200, 10, ROOD, ROOD, 0)
vraag(p, 80, 214, 48)
p.rect(440, 60, 300, 140, "#ffffff", GRIJS, 12, 2)
p.tekst(590, 100, "budget: 100 euro", 24, vet=True)
p.tekst(590, 138, "prijs x: 10 euro", 24)
p.tekst(590, 176, "prijs y: 20 euro", 24)

p = prent("budget-raakpunt", "Een budgetlijn die een indifferentiecurve in één punt raakt; bij dat punt staat een vraagteken")
assen(p, 110, 450, 620, 420, "goed x", "goed y")
p.lijn(110, 50, 510, 450, BLAUW, 5)
p.pad("M" + " L".join(f"{x},{450 - 40000 / (x - 110):.1f}" for x in range(210, 711, 10)), "none", GROEN, 5)
p.cirkel(310, 250, 12, ROOD, ROOD, 0)
vraag(p, 360, 235, 50)
p.tekst(640, 440, "budgetlijn", 24, "end", BLAUW, True)

# ── Productiefunctie ────────────────────────────────────────────────────────
p = prent("schaal-verdubbelen", "Links een serre met één machine en twee werkers, rechts twee machines en vier werkers; de opbrengst is een vraagteken")
for x0, n in ((40, 1), (420, 2)):
    p.rect(x0, 120, 340, 230, "#eef6ea", GROEN, 12, 3)
    for i in range(n):
        p.rect(x0 + 30 + i * 150, 170, 110, 70, GRIJS, DONKER, 8, 3)
        p.cirkel(x0 + 55 + i * 150, 250, 14, DONKER, DONKER, 0)
        p.cirkel(x0 + 115 + i * 150, 250, 14, DONKER, DONKER, 0)
    for i in range(2 * n):
        mens(p, x0 + 40 + i * 70, 340, 1.0, BLAUW)
p.tekst(210, 100, "nu", 28, vet=True)
p.tekst(590, 100, "alles × 2", 28, vet=True)
p.tekst(210, 400, "productie: 1 000", 26, vet=True)
p.tekst(590, 400, "productie:", 26, vet=True)
vraag(p, 590, 455, 52)

# ── Kosten en opbrengsten ───────────────────────────────────────────────────
p = prent("kosten-blokken", "Constante kosten 2 000 euro, 6 euro per stuk, 500 stuks; de totale kosten zijn een vraagteken")
blok(p, 40, 120, 220, 130, "constante\nkosten\n2 000 euro", "#f3e3c3", 26)
p.tekst(290, 200, "+", 48, vet=True)
blok(p, 320, 120, 220, 130, "6 euro\nper stuk\n× 500 stuks", "#dbe8f5", 26)
p.tekst(570, 200, "=", 48, vet=True)
blok(p, 600, 120, 160, 130, "TK", "#eef3e6", 30)
vraag(p, 680, 330, 60)

p = prent("kosten-opbrengsten-assen", "Eén grafiek met een stijgende rechte en een bolle kostencurve door elkaar, zonder namen")
assen(p, 110, 450, 620, 420, "hoeveelheid", "euro")
p.lijn(110, 450, 680, 110, BLAUW, 5)
p.pad("M110,300 C260,250 450,260 680,60", "none", ORANJE, 5)
vraag(p, 700, 250, 50)

# ── Optimum en winst ────────────────────────────────────────────────────────
p = prent("tabel-mk", "Een tabel met de marginale kost bij 5, 6 en 7 stuks, en de prijs van 10 euro")
p.rect(170, 60, 460, 260, "#ffffff", DONKER, 10, 3)
p.rect(170, 60, 460, 60, "#eef3e6", DONKER, 10, 3)
p.tekst(285, 100, "aantal", 26, vet=True)
p.tekst(515, 100, "MK", 26, vet=True)
p.lijn(400, 60, 400, 320, DONKER, 3)
for i, (a, m) in enumerate((("5", "8 euro"), ("6", "10 euro"), ("7", "13 euro"))):
    p.tekst(285, 168 + i * 60, a, 28)
    p.tekst(515, 168 + i * 60, m, 28)
p.tekst(400, 390, "prijs: 10 euro", 32, kleur=BLAUW, vet=True)
vraag(p, 400, 460, 52)

p = prent("winst-rechthoek", "Een grafiek met de prijs 15 euro, de gemiddelde kost 13 euro en 2 000 stuks; de winst is een vraagteken")
assen(p, 120, 450, 620, 420, "stuks", "euro")
p.lijn(120, 180, 700, 180, BLAUW, 5)
p.tekst(105, 188, "15", 26, "end", BLAUW, True)
p.lijn(120, 240, 470, 240, ORANJE, 4, True)
p.tekst(105, 248, "13", 26, "end", ORANJE, True)
p.pad("M220,120 Q470,360 720,120", "none", ORANJE, 5)
p.lijn(470, 180, 470, 450, GRIJS, 3, True)
p.tekst(470, 485, "2 000", 26, vet=True)
p.rect(120, 180, 350, 60, "#f6e7a6", "none", 0, 0, 'fill-opacity="0.8"')
vraag(p, 295, 225, 44)
p.tekst(700, 215, "prijs", 24, "end", BLAUW, True)
p.tekst(690, 100, "GK", 24, "end", ORANJE, True)

# ── Markt en overheid ───────────────────────────────────────────────────────
p = prent("vraag-aanbod-kruis", "Een dalende vraagcurve en een stijgende aanbodcurve die elkaar snijden; bij de prijs staat een vraagteken")
assen(p, 120, 450, 620, 420, "hoeveelheid", "prijs")
p.lijn(160, 90, 680, 420, BLAUW, 5)
p.lijn(160, 420, 680, 90, ORANJE, 5)
p.lijn(120, 255, 420, 255, GRIJS, 3, True)
p.lijn(420, 255, 420, 450, GRIJS, 3, True)
vraag(p, 80, 270, 48)
p.tekst(690, 445, "V", 30, "start", BLAUW, True)
p.tekst(690, 95, "A", 30, "start", ORANJE, True)

p = prent("maximumprijs", "Vraag en aanbod snijden bij 10 euro; een rode lijn op 7 euro is de maximumprijs")
assen(p, 120, 450, 620, 420, "hoeveelheid", "prijs")
p.lijn(160, 90, 680, 420, BLAUW, 5)
p.lijn(160, 420, 680, 90, ORANJE, 5)
p.lijn(120, 255, 420, 255, GRIJS, 3, True)
p.tekst(105, 263, "10", 26, "end", vet=True)
p.lijn(120, 340, 720, 340, ROOD, 5)
p.tekst(105, 348, "7", 26, "end", ROOD, True)
p.tekst(715, 330, "maximumprijs", 24, "end", ROOD, True)
vraag(p, 420, 400, 44)
p.tekst(690, 445, "V", 30, "start", BLAUW, True)
p.tekst(690, 95, "A", 30, "start", ORANJE, True)

# ── Internationale handel ───────────────────────────────────────────────────
p = prent("handelsbalans", "Een land met een pijl uitvoer van 320 miljard euro en een pijl invoer van 290 miljard euro")
p.ellips(400, 260, 150, 120, "#eef3e6", GROEN, 4)
p.tekst(400, 270, "land", 32, vet=True)
p.pijl(560, 200, 760, 140, GROEN, 8, 28)
p.tekst(660, 120, "uitvoer", 26, vet=True)
p.tekst(660, 230, "320 miljard", 26, vet=True)
p.pijl(40, 380, 250, 320, BLAUW, 8, 28)
p.tekst(130, 300, "invoer", 26, vet=True)
p.tekst(150, 430, "290 miljard", 26, vet=True)
p.tekst(400, 470, "handelsbalans:", 28, vet=True)
vraag(p, 540, 476, 46)

# ── Balans en resultatenrekening ────────────────────────────────────────────
p = prent("balans-leeg", "Een lege balans met een linker- en een rechterkant; een lening op tien jaar met een vraagteken")
p.tekst(400, 50, "BALANS", 32, vet=True)
p.lijn(80, 75, 720, 75, DONKER, 5)
p.lijn(400, 75, 400, 380, DONKER, 5)
for y in (140, 200, 260, 320):
    p.lijn(110, y, 370, y, LICHTGRIJS, 3)
    p.lijn(430, y, 690, y, LICHTGRIJS, 3)
p.rect(220, 400, 360, 70, "#f6e7a6", DONKER, 12, 3)
p.tekst(400, 446, "lening op 10 jaar", 28, vet=True)
vraag(p, 620, 450, 52)

p = prent("bedrijfsresultaat", "Twee staven: bedrijfsopbrengsten 500 000 euro en bedrijfskosten 440 000 euro, met een vraagteken ertussen")
assen(p, 120, 450, 600, 410, "", "euro")
p.rect(220, 90, 150, 360, "#cfe8c0", DONKER, 0, 3)
p.rect(460, 133, 150, 317, "#f2c7c0", DONKER, 0, 3)
p.tekst(295, 75, "500 000", 26, vet=True)
p.tekst(535, 118, "440 000", 26, vet=True)
p.tekst(295, 485, "opbrengsten", 24, vet=True)
p.tekst(535, 485, "kosten", 24, vet=True)
p.lijn(370, 90, 690, 90, GRIJS, 3, True)
p.lijn(650, 90, 650, 133, ROOD, 4)
vraag(p, 700, 128, 44)

# ── Dubbel boekhouden ───────────────────────────────────────────────────────
p = prent("t-rekening-vraag", "Een lege T-rekening met D en C, voor de aankoop van handelsgoederen op factuur")
trekening(p, 240, 70, "?")
p.rect(150, 340, 500, 110, "#eef3e6", DONKER, 14, 3)
p.tekst(400, 385, "aankoop handelsgoederen", 26, vet=True)
p.tekst(400, 425, "op factuur", 26, vet=True)

p = prent("factuur-btw", "Een factuur met 2 000 euro goederen en 21 % btw; het totaal is een vraagteken")
factuur(p, [("goederen", "2 000 euro", False), ("btw 21 %", "", False), ("Totaal", "?", True)])

p = prent("factuur-kortingen", "Een factuur met brutoprijs, handelskorting en financiële korting; de maatstaf van heffing is een vraagteken")
factuur(p, [("brutoprijs", "1 000 euro", False), ("handelskorting", "10 %", False),
            ("financiële korting", "2 %", False), ("Maatstaf van heffing", "?", True)], x=130, b=540)

p = prent("factuur-verpakking", "Een factuur met 500 euro goederen, 21 % btw en 60 euro terugstuurbare verpakking; het totaal is een vraagteken")
factuur(p, [("goederen", "500 euro", False), ("btw 21 %", "", False),
            ("verpakking (terug te sturen)", "60 euro", False), ("Totaal", "?", True)], x=110, b=580)

# ── Strategie en marketing ──────────────────────────────────────────────────
p = prent("swot-leeg", "Een leeg SWOT-raster met vier vakken S, W, O en T; een bakker met een geheim recept")
for i, l in enumerate("SWOT"):
    x, y = 300 + (i % 2) * 230, 40 + (i // 2) * 210
    p.rect(x, y, 220, 200, ("#dff0d8", "#f6dcd6", "#dbe8f5", "#f6e7a6")[i], DONKER, 10, 3)
    p.tekst(x + 110, y + 125, l, 72, vet=True, kleur=GRIJS)
p.rect(40, 150, 210, 170, "#ffffff", DONKER, 12, 3)
p.tekst(145, 210, "geheim", 28, vet=True)
p.tekst(145, 250, "recept", 28, vet=True)
vraag(p, 145, 300, 44)
p.pijl(255, 235, 292, 235, ROOD, 5, 18)

p = prent("enquete-cijfer", "Een formulier waarop een klant de service een cijfer van 1 tot 10 geeft")
p.rect(150, 40, 500, 420, "#ffffff", DONKER, 12, 3)
p.tekst(400, 95, "Hoe tevreden ben je", 28, vet=True)
p.tekst(400, 132, "over onze service?", 28, vet=True)
for i in range(10):
    x = 190 + i * 45
    p.rect(x, 190, 38, 38, "#ffffff" if i != 7 else LICHTGROEN, DONKER, 6, 3)
    p.tekst(x + 19, 260, str(i + 1), 22)
p.tekst(400, 340, "50 klanten", 30, kleur=BLAUW, vet=True)
vraag(p, 400, 420, 52)

p = prent("levenscyclus", "De curve van de verkoop van een product door de tijd, met vier fasen zonder namen; bij het steilste stuk staat een vraagteken")
assen(p, 110, 450, 640, 420, "tijd", "verkoop")
p.pad("M110,440 C220,440 250,410 300,300 C350,180 420,110 520,110 C600,110 650,160 720,300", "none", BLAUW, 6)
for x in (230, 380, 590):
    p.lijn(x, 450, x, 70, GRIJS, 2, True)
for x, t in ((170, "1"), (305, "2"), (485, "3"), (660, "4")):
    p.tekst(x, 485, t, 26, vet=True)
vraag(p, 262, 235, 50)


KOPPELING = [
    (T("De economische kringloop", 1), 10, "kringloop-leeg"),
    (T("De economische kringloop", 2), 13, "inkomen-verdelen"),
    (T("Productie, toegevoegde waarde en het bbp", 1), 13, "haven-winkel"),
    (T("Productie, toegevoegde waarde en het bbp", 2), 4, "bbp-per-inwoner"),
    (T("Economische groei, welvaart en welzijn", 1), 19, "twee-landen-groei"),
    (T("Nut, preferentie en de indifferentiecurve", 2), 6, "indifferentie-A-B"),
    (T("De budgetlijn en de optimale goederencombinatie", 1), 11, "budgetlijn-snijpunt"),
    (T("De budgetlijn en de optimale goederencombinatie", 2), 7, "budget-raakpunt"),
    (T("Productiefactoren, productiefunctie en meeropbrengsten", 2), 19, "schaal-verdubbelen"),
    (T("De kosten- en de opbrengstencurven", 1), 4, "kosten-blokken"),
    (T("De kosten- en de opbrengstencurven", 2), 18, "kosten-opbrengsten-assen"),
    (T("De optimale productiegrootte en winstmaximalisatie", 1), 7, "tabel-mk"),
    (T("De optimale productiegrootte en winstmaximalisatie", 2), 13, "winst-rechthoek"),
    (T("De markt met volkomen concurrentie en de overheid", 1), 3, "vraag-aanbod-kruis"),
    (T("De markt met volkomen concurrentie en de overheid", 2), 12, "maximumprijs"),
    (T("Internationale handel en handelsbelemmeringen", 1), 12, "handelsbalans"),
    (T("Internationale handel en handelsbelemmeringen", 1), 13, "aardrijkskunde-boost/foto-haven"),
    (T("De balans en de resultatenrekening", 1), 8, "balans-leeg"),
    (T("De balans en de resultatenrekening", 2), 7, "bedrijfsresultaat"),
    (T("Dubbel boekhouden: redeneerschema, journaal en grootboek", 1), 13, "t-rekening-vraag"),
    (T("Dubbel boekhouden: redeneerschema, journaal en grootboek", 2), 12, "factuur-btw"),
    (T("Facturen, kortingen en btw", 1), 19, "factuur-kortingen"),
    (T("Facturen, kortingen en btw", 2), 16, "factuur-verpakking"),
    (T("Bedrijfsstrategie: missie, visie, SWOT en stakeholders", 2), 7, "swot-leeg"),
    (T("Marktonderzoek, doelgroep en de marketingmix", 1), 19, "enquete-cijfer"),
    (T("Producten, merken, prijsstrategie en distributie", 2), 4, "levenscyclus"),
    # eigen beelden van Connectopia, gemaakt met AI (Kim, 1/12)
    (T("Productie, toegevoegde waarde en het bbp", 2), 17, "foto-storm-daken"),
    (T("Economische groei, welvaart en welzijn", 2), 5, "foto-smog-stad"),
    (T("De markt met volkomen concurrentie en de overheid", 1), 16, "foto-ijskraam-hittegolf"),
    (T("De arbeidsmarkt en de collectieve afspraken", 2), 9, "foto-cao-onderhandeling"),
    (T("Ondernemingsvormen en aansprakelijkheid", 1), 7, "foto-eenmanszaak-winkel"),
    (T("Producten, merken, prijsstrategie en distributie", 1), 18, "foto-yoghurt-rek"),
]

# eigen beelden van Connectopia, gemaakt met AI (Kim, 1/12)
FOTOS = {
    "foto-storm-daken": "Stormschade aan daken, dakwerkers herstellen ze",
    "foto-smog-stad": "Een drukke stad met smog in de lucht",
    "foto-ijskraam-hittegolf": "Een lange rij aan een ijskraam op een hete dag",
    "foto-cao-onderhandeling": "Vakbonden en werkgevers rond de tafel",
    "foto-eenmanszaak-winkel": "Een kleine zelfstandige bakkerij",
    "foto-yoghurt-rek": "Een winkelrek met veel soorten yoghurt van hetzelfde merk",
}
