"""Beelden bij gewone vragen van economie 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; het begrip of de
uitkomst staat er nooit op (een rood vraagteken staat waar het antwoord komt).
"""
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from ec_boost import vraag, blok, fabriek, winkel, vrachtwagen
from zoek import koppelaar

MAP = "economie-beyond"
BEST = "beyond/economie.json"
PRENTEN = []
KOPPELING = []
kv = koppelaar(BEST, KOPPELING)


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


kv("Een gezin werkt bij een bedrijf en krijgt loon", "economie-boost/kringloop-leeg")

p = prent("gezin-50000", "Het inkomen van een gezin als een balk: 50 000 euro, waarvan 15 000 belastingen en 30 000 consumptie; de rest is een vraagteken")
p.tekst(400, 70, "inkomen gezin: 50 000 euro", 32, vet=True)
p.rect(60, 150, 680, 110, "#ffffff", DONKER, 0, 4)
p.rect(60, 150, 204, 110, "#f4c7c3", DONKER, 0, 3)
p.rect(264, 150, 408, 110, LICHTBLAUW, DONKER, 0, 3)
p.rect(672, 150, 68, 110, "#ffffff", ROOD, 0, 4, 'stroke-dasharray="8 6"')
p.tekst(162, 215, "15 000", 30, vet=True)
p.tekst(468, 215, "30 000", 30, vet=True)
vraag(p, 706, 222, 50)
p.tekst(162, 310, "belastingen", 26, vet=True)
p.tekst(468, 310, "consumptie", 26, vet=True)
p.tekst(706, 310, "sparen", 26, vet=True, kleur=ROOD)
kv("Een gezin verdient 50 000 euro", "gezin-50000")

p = prent("machine-uit-duitsland", "Een vrachtwagen brengt een machine van een fabriek in Duitsland naar een Belgisch bedrijf")
p.rect(0, 430, 800, 70, "#cfcfcf", "none", 0, 0)
fabriek(p, 30, 420, 1.1)
p.tekst(115, 470, "Duitsland", 26, vet=True)
fabriek(p, 600, 420, 1.1)
p.tekst(685, 470, "België", 26, vet=True)
vrachtwagen(p, 300, 410)
p.rect(320, 290, 90, 50, GRIJS, DONKER, 6, 3)
p.cirkel(365, 315, 14, LICHTGRIJS, DONKER, 2)
p.pijl(300, 120, 520, 120, ORANJE, 6)
p.tekst(410, 95, "machine", 26, vet=True, kleur=ORANJE)
kv("Een Belgisch bedrijf koopt een machine in Duitsland", "machine-uit-duitsland")

p = prent("bakker-brood-bloem", "Een bakkerij: brood verkocht voor 50 000 euro, bloem en grondstoffen gekocht voor 20 000 euro")
winkel(p, 300, 400, 1.2, "BAKKER")
for x in (90, 150):
    p.rect(x, 300, 50, 80, "#f3e3c3", BRUIN, 4, 3)
    p.tekst(x + 25, 350, "bloem", 14, vet=True)
p.pijl(210, 340, 290, 340, DONKER, 4)
p.tekst(130, 270, "gekocht:", 24, vet=True)
p.tekst(130, 240, "20 000 €", 28, vet=True, kleur=ROOD)
for x in (560, 620, 680):
    p.ellips(x, 350, 30, 18, "#d9a25b", BRUIN, 3)
p.pijl(520, 340, 540, 340, DONKER, 4)
p.tekst(620, 270, "verkocht:", 24, vet=True)
p.tekst(620, 240, "50 000 €", 28, vet=True, kleur=GROEN)
p.lijn(0, 400, 800, 400, DONKER, 3)
p.tekst(400, 465, "toegevoegde waarde:", 28, vet=True)
vraag(p, 585, 470, 44)
kv("Een bakker verkoopt brood voor 50 000 euro", "bakker-brood-bloem")

p = prent("an-bram-charlotte", "Drie kopers bij een prijs van 4 euro: An wil 3 stuks, Bram 5 en Charlotte 2")
p.tekst(400, 60, "prijs: 4 euro per stuk", 32, vet=True)
for i, (n, q) in enumerate((("An", 3), ("Bram", 5), ("Charlotte", 2))):
    x = 100 + i * 210
    mens(p, x, 420, 2.4)
    p.tekst(x, 470, n, 26, vet=True)
    for j in range(q):
        p.rect(x + 50, 380 - j * 46, 60, 40, "#f6d7a7", BRUIN, 6, 3)
    p.tekst(x + 80, 380 - q * 46 - 10, str(q), 26, vet=True, kleur=BLAUW)
p.tekst(730, 300, "samen:", 26, vet=True)
vraag(p, 730, 360, 54)
kv("Bij een prijs van 4 euro vraagt An", "an-bram-charlotte")

p = prent("appels-vorst", "Een appelboomgaard met bevroren bloesems en ijspegels na een strenge vorst")
p.rect(0, 0, 800, 500, "#eef3f8", "none", 0, 0)
p.rect(0, 420, 800, 80, "#ffffff", "none", 0, 0)
for x in (150, 400, 650):
    p.rect(x - 12, 290, 24, 130, BRUIN, DONKER, 0, 3)
    p.cirkel(x, 230, 100, "#8fb27a", GROEN, 3)
    for dx, dy in ((-50, -30), (30, -60), (40, 20), (-20, 40), (60, -10)):
        p.cirkel(x + dx, 230 + dy, 9, "#ffffff", LICHTBLAUW, 3)
for x in range(40, 800, 70):
    p.veelhoek([(x, 0), (x + 12, 0), (x + 6, 40)], "#d6ecff", BLAUW, 2)
p.tekst(400, 480, "−8 °C", 30, vet=True, kleur=BLAUW)
kv("Een strenge vorst vernielt een groot deel van de appeloogst", "appels-vorst")

p = prent("concertticket-15-9", "Een concertticket kost 9 euro; de koper had er tot 15 euro voor willen betalen")
p.rect(80, 150, 380, 180, "#fff3c4", ORANJE, 14, 4)
p.tekst(270, 215, "CONCERT", 40, vet=True, kleur=ORANJE)
p.tekst(270, 285, "prijs: 9 €", 34, vet=True)
mens(p, 620, 440, 3)
p.ellips(640, 110, 130, 60, "#ffffff", DONKER, 3)
p.tekst(640, 105, "ik wou tot", 24, vet=True)
p.tekst(640, 138, "15 € betalen", 24, vet=True)
p.tekst(270, 420, "surplus:", 28, vet=True)
vraag(p, 380, 425, 48)
kv("Een consument wil maximaal 15 euro betalen", "concertticket-15-9")

p = prent("straat-restaurants", "Een straat vol verschillende restaurants: pizza, sushi, frituur, Indisch en vegetarisch")
p.lijn(0, 430, 800, 430, DONKER, 4)
for i, (t, kl) in enumerate((("PIZZA", ROOD), ("SUSHI", BLAUW), ("FRITUUR", ORANJE), ("CURRY", PAARS), ("VEGGIE", GROEN))):
    x = 20 + i * 156
    p.rect(x, 230, 140, 200, "#f3e3c3", DONKER, 0, 3)
    p.rect(x - 4, 200, 148, 40, kl, DONKER, 4, 3)
    p.tekst(x + 70, 228, t, 20, vet=True, kleur="#ffffff")
    p.rect(x + 15, 270, 50, 50, LICHTBLAUW, DONKER, 0, 2)
    p.rect(x + 85, 330, 40, 100, BRUIN, DONKER, 0, 2)
p.tekst(400, 120, "... en nog honderden andere", 30, vet=True)
kv("Een stad heeft honderden restaurants", "straat-restaurants")

p = prent("twee-tankstations", "Twee tankstations naast elkaar, elk met een prijsbord")
p.lijn(0, 440, 800, 440, DONKER, 4)
for x, kl, pr in ((60, ROOD, "1,80"), (440, BLAUW, "1,80")):
    p.rect(x, 150, 300, 30, kl, DONKER, 4, 3)
    p.rect(x + 20, 180, 16, 260, LICHTGRIJS, DONKER, 0, 2)
    p.rect(x + 264, 180, 16, 260, LICHTGRIJS, DONKER, 0, 2)
    p.rect(x + 110, 300, 70, 140, "#ffffff", kl, 8, 4)
    p.rect(x + 122, 315, 46, 30, LICHTBLAUW, DONKER, 2, 2)
    p.rect(x + 200, 40, 90, 70, "#ffffff", DONKER, 6, 3)
    p.tekst(x + 245, 88, pr, 30, vet=True)
kv("Twee tankstations staan naast elkaar", "twee-tankstations")

p = prent("matrix-hoog-laag", "Een tabel met de winst van bedrijf A en bedrijf B bij een hoge of lage prijs")
p.tekst(470, 50, "bedrijf B", 28, vet=True, kleur=BLAUW)
p.tekst(80, 280, "bedrijf A", 28, vet=True, kleur=ROOD)
for j, t in enumerate(("hoog", "laag")):
    p.tekst(380 + j * 200, 100, t, 26, vet=True, kleur=BLAUW)
    p.tekst(220, 200 + j * 150, t, 26, vet=True, kleur=ROOD)
cel = {(0, 0): ("10", "10"), (0, 1): ("2", "15"), (1, 0): ("15", "2"), (1, 1): ("5", "5")}
for (i, j), (a, b) in cel.items():
    x, y = 280 + j * 200, 120 + i * 150
    p.rect(x, y, 200, 150, "#ffffff", DONKER, 0, 3)
    p.tekst(x + 60, y + 90, "A " + a, 28, vet=True, kleur=ROOD)
    p.tekst(x + 145, y + 90, "B " + b, 28, vet=True, kleur=BLAUW)
_T = "Monopolistische concurrentie, oligopolie en speltheorie — deel 2"
KOPPELING += [(_T, 3, "matrix-hoog-laag"), (_T, 6, "matrix-hoog-laag")]

p = prent("zelfscankassa", "Een rij zelfscankassa's in een winkel; de gewone kassa is leeg en dicht")
p.lijn(0, 440, 800, 440, DONKER, 3)
for i in range(3):
    x = 60 + i * 170
    p.rect(x - 40, 260, 100, 180, LICHTGRIJS, DONKER, 8, 3)
    p.rect(x - 30, 200, 80, 60, "#1f2a44", DONKER, 6, 3)
    p.rect(x - 20, 210, 60, 40, LICHTBLAUW, "none", 2, 0)
    p.rect(x - 30, 280, 80, 16, ROOD, "none", 2, 0)
    mens(p, x + 95, 440, 2.0, GRIJS)
p.rect(600, 300, 170, 140, "#d8d3c4", DONKER, 4, 3)
p.rect(620, 260, 60, 40, GRIJS, DONKER, 4, 2)
p.rect(610, 180, 150, 50, "#ffffff", ROOD, 6, 3)
p.tekst(685, 214, "GESLOTEN", 24, vet=True, kleur=ROOD)
kv("Een fabriek vervangt kassiers door zelfscankassa", "zelfscankassa")

p = prent("geldautomaat-50", "Iemand haalt een briefje van 50 euro uit een geldautomaat")
p.rect(250, 60, 300, 380, LICHTGRIJS, DONKER, 12, 4)
p.rect(290, 100, 220, 120, "#1f2a44", DONKER, 6, 3)
p.tekst(400, 170, "50 €", 40, vet=True, kleur="#ffffff")
for r in range(3):
    for c in range(3):
        p.rect(320 + c * 55, 245 + r * 40, 45, 30, "#ffffff", DONKER, 4, 2)
p.rect(300, 380, 200, 14, DONKER, DONKER, 4, 1)
p.rect(340, 390, 120, 60, "#a8c98a", GROEN, 4, 3)
p.tekst(400, 430, "50", 26, vet=True, kleur=GROEN)
mens(p, 660, 450, 3)
kv("Je haalt 50 euro af aan de automaat", "geldautomaat-50")

p = prent("toerist-hotel-brugge", "Een toerist met een koffer en een Nederlandse vlag betaalt aan de balie van een hotel in Brugge")
p.rect(330, 90, 440, 350, "#f3e3c3", DONKER, 0, 4)
p.veelhoek([(330, 90), (400, 20), (470, 90)], ROOD, DONKER, 3)
p.veelhoek([(470, 90), (540, 20), (610, 90)], ROOD, DONKER, 3)
p.veelhoek([(610, 90), (690, 20), (770, 90)], ROOD, DONKER, 3)
p.rect(400, 140, 300, 50, "#ffffff", DONKER, 6, 3)
p.tekst(550, 175, "HOTEL BRUGGE", 28, vet=True)
p.rect(460, 330, 220, 110, BRUIN, DONKER, 4, 3)
mens(p, 180, 440, 3)
p.rect(220, 360, 60, 80, BLAUW, DONKER, 8, 3)
for i, kl in enumerate((ROOD, "#ffffff", BLAUW)):
    p.rect(110, 120 + i * 22, 66, 22, kl, DONKER, 0, 2)
p.lijn(110, 120, 110, 260, DONKER, 4)
kv("Een Nederlandse toerist betaalt een hotel in Brugge", "toerist-hotel-brugge")

p = prent("factuur-5500-dollar", "Een factuur van 5 500 dollar en een koersbord: 1 euro = 1,10 dollar")
p.rect(80, 60, 330, 380, "#ffffff", DONKER, 6, 4)
p.tekst(245, 120, "FACTUUR", 34, vet=True)
for i in range(3):
    p.lijn(120, 170 + i * 40, 370, 170 + i * 40, LICHTGRIJS, 4)
p.tekst(245, 340, "5 500 $", 44, vet=True, kleur=ROOD)
p.rect(480, 120, 270, 110, "#1f2a44", DONKER, 8, 3)
p.tekst(615, 190, "1 € = 1,10 $", 34, vet=True, kleur=GEEL)
p.tekst(615, 320, "in euro:", 30, vet=True)
vraag(p, 615, 390, 56)
kv("1 euro = 1,10 dollar. Een Belgische importeur", "factuur-5500-dollar")

p = prent("koersbord-eur-usd", "Een koersbord: gisteren 1 euro = 1,10 dollar, vandaag 1 euro = 1,20 dollar")
p.rect(130, 80, 540, 320, "#1f2a44", DONKER, 12, 4)
p.tekst(400, 140, "EUR / USD", 36, vet=True, kleur="#ffffff")
p.tekst(260, 230, "eerst", 26, vet=True, kleur=LICHTGRIJS)
p.tekst(260, 300, "1,10", 54, vet=True, kleur=GEEL)
p.tekst(540, 230, "nu", 26, vet=True, kleur=LICHTGRIJS)
p.tekst(540, 300, "1,20", 54, vet=True, kleur=GEEL)
p.pijl(345, 280, 455, 280, "#ffffff", 5)
p.tekst(400, 460, "wat gebeurde er met de euro?", 28, vet=True)
kv("De koers EUR/USD gaat van 1,10 naar 1,20", "koersbord-eur-usd")

# --- ook voor economie Boost (vierde element: ander importbestand) --------------
kb = koppelaar("boost-doorstroom/economie.json", KOPPELING, ander=True)
p = prent("autofabriek", "Een autofabriek: arbeiders werken aan auto's op een lopende band")
p.rect(0, 0, 800, 500, "#eceae4", "none", 0, 0)
p.rect(0, 400, 800, 100, LICHTGRIJS, "none", 0, 0)
for x in range(0, 800, 100):
    p.lijn(x, 0, x + 50, 60, GRIJS, 3)
p.rect(20, 340, 760, 40, GRIJS, DONKER, 16, 3)
for x in range(50, 780, 60):
    p.cirkel(x, 360, 10, "#ffffff", DONKER, 2)
for i, kl in enumerate((ROOD, BLAUW, "#ffffff")):
    x = 60 + i * 250
    p.rect(x, 270, 190, 60, kl, DONKER, 16, 3)
    p.pad(f"M{x + 40},270 L{x + 70},225 L{x + 140},225 L{x + 165},270 Z", LICHTBLAUW if kl != "#ffffff" else "none", DONKER, 3)
    p.cirkel(x + 45, 335, 18, DONKER, DONKER, 1)
    p.cirkel(x + 150, 335, 18, DONKER, DONKER, 1)
for x in (250, 500, 740):
    mens(p, x, 470, 2.0, BLAUW)
    p.cirkel(x, 470 - 92, 11, GEEL, DONKER, 2)
kb("De verkoop van auto's stijgt sterk", "autofabriek")
