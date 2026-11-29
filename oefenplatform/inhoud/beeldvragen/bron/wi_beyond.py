"""Beelden bij gewone vragen van wiskunde gevorderd 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie of de grafiek uit de vraag; de
uitkomst staat er nooit op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import json
import math
from pathlib import Path
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "wiskunde-beyond"
BEST = "beyond/wiskunde-gevorderd.json"
PRENTEN = []
KOPPELING = []
_HOOFD = json.loads((Path(__file__).resolve().parents[2] / BEST).read_text(encoding="utf-8"))["hoofdstukken"]


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def k(begin, deel, nr, naam):
    for h in _HOOFD:
        if h["titel"].startswith(begin) and h["titel"].endswith(f"deel {deel}"):
            KOPPELING.append((h["titel"], nr, naam))
            return
    raise SystemExit(f"Geen hoofdstuk {begin} deel {deel}")


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def assenstelsel(p, ox, oy, xs, ys, xmin, xmax, ymin, ymax, labels=True):
    """Rooster met assen; geeft een functie (x, y) -> pixels terug."""
    for i in range(xmin, xmax + 1):
        p.lijn(ox + i * xs, oy - ymax * ys, ox + i * xs, oy - ymin * ys, "#e3e7dc", 1)
    for j in range(ymin, ymax + 1):
        p.lijn(ox + xmin * xs, oy - j * ys, ox + xmax * xs, oy - j * ys, "#e3e7dc", 1)
    p.pijl(ox + xmin * xs, oy, ox + xmax * xs + 20, oy, DONKER, 3)
    p.pijl(ox, oy - ymin * ys, ox, oy - ymax * ys - 20, DONKER, 3)
    p.tekst(ox + xmax * xs + 22, oy + 30, "x", 22, vet=True, schuin=True)
    p.tekst(ox - 16, oy - ymax * ys - 18, "y", 22, "end", vet=True, schuin=True)
    if labels:
        for i in range(xmin, xmax + 1):
            if i:
                p.tekst(ox + i * xs, oy + 24, str(i), 17, kleur=GRIJS)
        for j in range(ymin, ymax + 1):
            if j:
                p.tekst(ox - 10, oy - j * ys + 6, str(j), 17, "end", GRIJS)
    return lambda x, y: (ox + x * xs, oy - y * ys)


def kromme(p, f, pt, a, b, kl=BLAUW, n=200, dik=5):
    pts = " ".join("%.1f,%.1f" % pt(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1))
    p.svg(f'<polyline points="{pts}" fill="none" stroke="{kl}" stroke-width="{dik}" stroke-linejoin="round"/>')


# --- grafieken ---------------------------------------------------------------------
p = prent("sinus-3", "De grafiek van een sinusfunctie die schommelt tussen −3 en 3")
pt = assenstelsel(p, 80, 250, 52, 52, -1, 12, -4, 4)
kromme(p, lambda x: 3 * math.sin(x * math.pi / 3), pt, -1, 12)
k("Een functie aflezen van haar grafiek", 1, 7, "sinus-3")

p = prent("periode-4", "Een grafiek die zich telkens herhaalt: een zaagtand over het x-interval van 0 tot 12")
pt = assenstelsel(p, 70, 330, 52, 60, -1, 12, -1, 3)
kromme(p, lambda x: 2.5 * ((x % 4) / 4) if x >= 0 else 2.5 * (((x % 4)) / 4), pt, 0, 11.98, n=600)
k("Een functie aflezen van haar grafiek", 1, 11, "periode-4")

p = prent("dalparabool-top", "Een dalparabool met top in (3, −4)")
pt = assenstelsel(p, 200, 230, 50, 38, -3, 9, -5, 5)
kromme(p, lambda x: (x - 3) ** 2 - 4, pt, 0, 6)
x, y = pt(3, -4)
p.cirkel(x, y, 8, ROOD, DONKER, 2)
p.tekst(x + 16, y + 6, "(3, −4)", 22, "start", ROOD, True)
k("Tweedegraadsfuncties en transformaties", 1, 10, "dalparabool-top")

p = prent("raaklijn-x2-3", "De parabool y = x² met het punt in x = 3 en de raaklijn in dat punt")
pt = assenstelsel(p, 330, 440, 55, 38, -5, 6, -1, 10)
kromme(p, lambda x: x * x, pt, -3.1, 3.15)
kromme(p, lambda x: 6 * x - 9, pt, 1.7, 3.3, ORANJE, 2, 4)
x, y = pt(3, 9)
p.cirkel(x, y, 8, ROOD, DONKER, 2)
p.lijn(x, y, x, 440, GRIJS, 2, True)
p.tekst(x, 470, "3", 22, vet=True, kleur=ROOD)
k("Afgeleiden en het verloop van een functie", 1, 14, "raaklijn-x2-3")

p = prent("spaarpot-3-procent", "Een spaarpot met een kaartje: +3 % per jaar")
p.ellips(360, 300, 190, 130, "#f4b6c2", DONKER, 4)
p.cirkel(530, 270, 60, "#f4b6c2", DONKER, 4)
p.ellips(575, 285, 24, 18, "#f7cad3", DONKER, 3)
p.rect(320, 168, 90, 12, DONKER, DONKER, 3, 1)
for x in (250, 300, 420, 470):
    p.rect(x, 410, 34, 50, "#f4b6c2", DONKER, 6, 3)
p.cirkel(360, 120, 34, GEEL, ORANJE, 3)
p.tekst(360, 132, "€", 32, vet=True, kleur=ORANJE)
p.veelhoek([(560, 90), (740, 90), (760, 130), (740, 170), (560, 170)], "#ffffff", DONKER)
p.tekst(655, 142, "+3 % / jaar", 26, vet=True, kleur=GROEN)
k("Exponentiële en logaritmische functies", 2, 0, "spaarpot-3-procent")

p = prent("driehoek-twee-zijden-hoek", "Een driehoek waarvan twee zijden en de hoek ertussen gegeven zijn; de derde zijde is een vraagteken")
A, B, C = (150, 420), (650, 420), (300, 120)
p.veelhoek([A, B, C], "#eef3e6", DONKER, 4)
p.lijn(*A, *B, BLAUW, 7)
p.lijn(*A, *C, BLAUW, 7)
p.pad("M230,420 A80,80 0 0 0 186,350", "none", ROOD, 5)
p.tekst(260, 390, "α", 30, "middle", ROOD, True)
p.tekst(400, 465, "b", 30, vet=True, kleur=BLAUW, schuin=True)
p.tekst(195, 260, "c", 30, vet=True, kleur=BLAUW, schuin=True)
vraag(p, 510, 260)
k("Goniometrische functies en goniometrie", 1, 12, "driehoek-twee-zijden-hoek")

# --- tellen en kansen ---------------------------------------------------------------
p = prent("jury-3-uit-12", "Twaalf kandidaten op een rij; drie stoelen voor de jury zijn nog leeg")
for i in range(12):
    mens(p, 70 + i * 60, 250, 1.6, (BLAUW, GROEN, ORANJE, PAARS)[i % 4])
p.rect(200, 330, 400, 30, BRUIN, DONKER, 4, 3)
for x in (270, 400, 530):
    p.rect(x - 30, 380, 60, 70, LICHTGRIJS, DONKER, 6, 3)
    vraag(p, x, 425, 36)
p.tekst(400, 490, "jury", 26, vet=True)
k("Telproblemen en het binomium", 1, 18, "jury-3-uit-12")

p = prent("twee-munten", "Twee keer met een munt gooien")
for x, t in ((260, "1ste worp"), (540, "2de worp")):
    p.cirkel(x, 230, 110, "#e8c547", ORANJE, 6)
    p.cirkel(x, 230, 85, "none", ORANJE, 3)
    p.tekst(x, 250, "€", 64, vet=True, kleur=ORANJE)
    p.tekst(x, 400, t, 26, vet=True)
k("Kansrekenen en kansverdelingen", 1, 5, "twee-munten")

p = prent("kaartspel-52", "Een spel van 52 kaarten, gewaaierd; één kaart wordt getrokken met de achterkant naar boven")
for i in range(9):
    a = -40 + i * 10
    kl = ROOD if i % 2 else DONKER
    sym = "♥♠♦♣"[i % 4]
    p.svg(f'<g transform="rotate({a} 300 460)"><rect x="255" y="170" width="90" height="130" rx="10" fill="#ffffff" stroke="{DONKER}" stroke-width="3"/>'
          f'<text x="300" y="250" font-size="40" text-anchor="middle" fill="{kl}">{sym}</text></g>')
p.svg(f'<g transform="rotate(12 620 240)"><rect x="560" y="150" width="120" height="170" rx="12" fill="{BLAUW}" stroke="{DONKER}" stroke-width="3"/>'
      f'<rect x="575" y="165" width="90" height="140" rx="8" fill="none" stroke="#ffffff" stroke-width="3"/></g>')
p.tekst(300, 480, "52 kaarten", 26, vet=True)
vraag(p, 720, 140)
k("Kansrekenen en kansverdelingen", 1, 11, "kaartspel-52")

p = prent("klas-25-sport-voetbal", "Een klas van 25 leerlingen: 10 doen aan sport, en 4 van die 10 spelen voetbal")
p.rect(60, 50, 680, 400, "#f7f7f2", DONKER, 16, 3)
p.tekst(100, 95, "klas: 25", 26, "start", vet=True)
p.ellips(400, 270, 250, 150, LICHTBLAUW, BLAUW, 3)
p.tekst(260, 200, "sport: 10", 26, vet=True, kleur=BLAUW)
p.ellips(470, 300, 110, 80, LICHTGROEN, GROEN, 3)
p.tekst(470, 310, "voetbal: 4", 24, vet=True, kleur=GROEN)
k("Kansrekenen en kansverdelingen", 1, 17, "klas-25-sport-voetbal")

p = prent("twee-gausskrommen", "Twee normale verdelingen met hetzelfde gemiddelde μ; de ene is smaller en hoger dan de andere")
p.pijl(60, 430, 760, 430, DONKER, 3)
for s, kl in ((1.0, BLAUW), (2.0, ORANJE)):
    pts = " ".join("%.1f,%.1f" % (400 + x * 60, 430 - 330 / s * math.exp(-x * x / (2 * s * s))) for x in [i / 20 - 5.5 for i in range(221)])
    p.svg(f'<polyline points="{pts}" fill="none" stroke="{kl}" stroke-width="5"/>')
p.lijn(400, 430, 400, 80, GRIJS, 2, True)
p.tekst(400, 465, "μ", 30, vet=True, schuin=True)
k("Statistiek: normale verdeling en hypothesetoets", 1, 18, "twee-gausskrommen")

p = prent("online-stemming", "Een krantensite met een online stemming: lezers klikken ja of nee")
p.rect(150, 60, 500, 330, "#ffffff", DONKER, 14, 4)
p.rect(150, 60, 500, 50, "#eef3e6", DONKER, 14, 4)
p.tekst(400, 95, "DE KRANT", 26, vet=True, kleur=GROEN)
p.tekst(400, 170, "Stem mee!", 30, vet=True)
for i, (t, kl) in enumerate((("ja", GROEN), ("nee", ROOD))):
    p.rect(230 + i * 190, 220, 150, 70, kl, DONKER, 12, 3)
    p.tekst(305 + i * 190, 266, t, 30, vet=True, kleur="#ffffff")
p.pad("M330,400 L470,400 L500,450 L300,450 Z", LICHTGRIJS, DONKER, 3)
p.pad("M520,300 l20,60 l10,-18 l20,20 l10,-10 l-20,-20 l18,-8 Z", "#ffffff", DONKER, 3)
k("Statistiek: normale verdeling en hypothesetoets", 2, 5, "online-stemming")

p = prent("drone-3-oost-4-noord", "Een drone vliegt 3 m naar het oosten en dan 4 m naar het noorden; de verplaatsing is een vraagteken")
p.pijl(200, 400, 500, 400, BLAUW, 6)
p.pijl(500, 400, 500, 100, ORANJE, 6)
p.lijn(200, 400, 500, 100, ROOD, 3, True)
p.tekst(350, 440, "3 m oost", 26, vet=True, kleur=BLAUW)
p.tekst(520, 260, "4 m noord", 26, "start", ORANJE, True)
vraag(p, 320, 250)
for x, y in ((200, 400), (500, 100)):
    p.rect(x - 30, y - 10, 60, 20, DONKER, DONKER, 6, 1)
    p.lijn(x - 40, y - 18, x - 20, y - 18, GRIJS, 4)
    p.lijn(x + 20, y - 18, x + 40, y - 18, GRIJS, 4)
p.tekst(700, 90, "N", 30, vet=True)
p.pijl(700, 190, 700, 110, DONKER, 4)
k("Punten, vectoren en afstanden in de ruimte", 2, 18, "drone-3-oost-4-noord")
