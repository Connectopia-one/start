"""Kleine tekenhulp voor de beelden bij gewone vragen.

De beelden staan in de app boven de vraag, hoogstens 256 pixels hoog. Een
tekening van 800 x 500 wordt dus ongeveer half zo groot getoond: daarom
zijn de letters hier groot (minstens 24) en de lijnen dik.
Witte achtergrond, de kleuren van het oefenplatform.
"""
import math

B, H = 800, 500
DONKER, GROEN, LICHTGROEN = "#24331b", "#2f4a22", "#a8c98a"
BLAUW, LICHTBLAUW, ORANJE, ROOD, GEEL, PAARS = (
    "#3b6fa0", "#bcd6ee", "#b5651d", "#b03a2e", "#e8c547", "#7a4b8c")
GRIJS, LICHTGRIJS, BRUIN, ZAND = "#8a8470", "#e6e2d6", "#7a5230", "#e9d7a8"
FONT = 'font-family="Arial, Helvetica, sans-serif"'


def _esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Prent:
    def __init__(self, naam, wat, b=B, h=H):
        self.naam, self.wat, self.b, self.h = naam, wat, b, h
        self.s = []

    def svg(self, x):
        self.s.append(x)
        return self

    def tekst(self, x, y, t, g=26, anker="middle", kleur=DONKER, vet=False, schuin=False):
        e = (' font-weight="bold"' if vet else "") + (' font-style="italic"' if schuin else "")
        return self.svg(f'<text x="{x}" y="{y}" font-size="{g}" text-anchor="{anker}" fill="{kleur}"{e}>{_esc(t)}</text>')

    def rect(self, x, y, b, h, vul=LICHTGRIJS, rand=DONKER, r=0, dik=3, extra=""):
        return self.svg(f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="{r}" fill="{vul}" stroke="{rand}" stroke-width="{dik}" {extra}/>')

    def cirkel(self, x, y, r, vul=LICHTGRIJS, rand=DONKER, dik=3, extra=""):
        return self.svg(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{vul}" stroke="{rand}" stroke-width="{dik}" {extra}/>')

    def ellips(self, x, y, rx, ry, vul=LICHTGRIJS, rand=DONKER, dik=3, extra=""):
        return self.svg(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{vul}" stroke="{rand}" stroke-width="{dik}" {extra}/>')

    def lijn(self, x1, y1, x2, y2, kleur=DONKER, dik=3, stippel=False):
        s = ' stroke-dasharray="10 8"' if stippel else ""
        return self.svg(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{kleur}" stroke-width="{dik}" stroke-linecap="round"{s}/>')

    def pad(self, d, vul="none", rand=DONKER, dik=3, extra=""):
        return self.svg(f'<path d="{d}" fill="{vul}" stroke="{rand}" stroke-width="{dik}" stroke-linejoin="round" {extra}/>')

    def veelhoek(self, punten, vul=LICHTGRIJS, rand=DONKER, dik=3):
        p = " ".join(f"{x},{y}" for x, y in punten)
        return self.svg(f'<polygon points="{p}" fill="{vul}" stroke="{rand}" stroke-width="{dik}" stroke-linejoin="round"/>')

    def pijl(self, x1, y1, x2, y2, kleur=DONKER, dik=4, kop=18, stippel=False):
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - kop * 0.8 * math.cos(a), y2 - kop * 0.8 * math.sin(a)
        self.lijn(x1, y1, bx, by, kleur, dik, stippel)
        p1 = (x2 - kop * math.cos(a - 0.45), y2 - kop * math.sin(a - 0.45))
        p2 = (x2 - kop * math.cos(a + 0.45), y2 - kop * math.sin(a + 0.45))
        return self.svg(f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{kleur}"/>')

    def boogpijl(self, d, kleur=DONKER, dik=4):
        """Gebogen pijl langs een pad; de kop komt aan het einde."""
        return self.svg(f'<path d="{d}" fill="none" stroke="{kleur}" stroke-width="{dik}" marker-end="url(#kop{kleur[1:]})"/>')

    def bron(self, t):
        return self.tekst(self.b - 10, self.h - 10, t, 16, "end", GRIJS)

    def tekening(self):
        kleuren = {DONKER, ROOD, BLAUW, ORANJE, GROEN, GRIJS, PAARS}
        defs = "".join(
            f'<marker id="kop{k[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{k}"/></marker>'
            for k in sorted(kleuren))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.b} {self.h}" width="{self.b}" height="{self.h}" {FONT}>\n'
                f'<defs>{defs}</defs>\n<rect width="{self.b}" height="{self.h}" fill="#ffffff"/>\n'
                + "\n".join(self.s) + "\n</svg>\n")


# kleine bouwstenen die vaak terugkomen ---------------------------------------

def mens(p, x, y, k=1.0, kleur=DONKER):
    """Een eenvoudig mannetje met de voeten op (x, y)."""
    p.cirkel(x, y - 46 * k, 9 * k, kleur, kleur, 1)
    p.lijn(x, y - 37 * k, x, y - 16 * k, kleur, 4 * k)
    p.lijn(x, y - 16 * k, x - 8 * k, y, kleur, 4 * k)
    p.lijn(x, y - 16 * k, x + 8 * k, y, kleur, 4 * k)
    p.lijn(x - 11 * k, y - 30 * k, x + 11 * k, y - 30 * k, kleur, 4 * k)


def huis(p, x, y, b=50, vul="#f3e3c3", dak=ROOD):
    """Huisje met de linkeronderhoek op (x, y)."""
    p.rect(x, y - b * 0.7, b, b * 0.7, vul, DONKER, 0, 2)
    p.veelhoek([(x - 5, y - b * 0.7), (x + b / 2, y - b * 1.2), (x + b + 5, y - b * 0.7)], dak, DONKER, 2)


def boom(p, x, y, k=1.0):
    p.rect(x - 5 * k, y - 25 * k, 10 * k, 25 * k, BRUIN, BRUIN, 0, 1)
    p.cirkel(x, y - 42 * k, 22 * k, "#6e9a4c", GROEN, 2)


def flat(p, x, y, b=60, h=140, vul="#d8d3c4"):
    p.rect(x, y - h, b, h, vul, DONKER, 0, 2)
    for r in range(int(h // 30)):
        for c in range(int(b // 22)):
            p.rect(x + 8 + c * 20, y - h + 10 + r * 30, 10, 14, "#ffffff", DONKER, 0, 1)


def molecuul(p, atomen, bindingen=()):
    """atomen: lijst (x, y, letter, kleur, straal); bindingen: (i, j, aantal)."""
    for i, j, n in bindingen:
        x1, y1, _, _, _ = atomen[i]
        x2, y2, _, _, _ = atomen[j]
        a = math.atan2(y2 - y1, x2 - x1)
        for k in range(n):
            d = (k - (n - 1) / 2) * 9
            dx, dy = -math.sin(a) * d, math.cos(a) * d
            p.lijn(x1 + dx, y1 + dy, x2 + dx, y2 + dy, DONKER, 4)
    for x, y, t, kleur, r in atomen:
        p.cirkel(x, y, r, kleur, DONKER, 2)
        p.tekst(x, y + r * 0.38, t, int(r * 1.05), kleur=("#ffffff" if kleur in (DONKER, ROOD, BLAUW, GRIJS, GROEN) else DONKER), vet=True)


KLEUR_ATOOM = {"H": "#ffffff", "O": ROOD, "C": GRIJS, "N": BLAUW, "Cl": "#7fb069", "Na": PAARS, "S": GEEL}
