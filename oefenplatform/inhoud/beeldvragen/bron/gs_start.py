"""Beelden bij gewone vragen van geschiedenis 🌱 Start (5de en 6de leerjaar).

Zelf getekend: tijdlijnen. start/geschiedenis.json heeft geen bouwscript dat het
hele bestand opnieuw maakt; zet_beelden.py hangt de beelden er rechtstreeks aan.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
from teken import Prent, DONKER, GROEN, BLAUW, LICHTBLAUW, ROOD, GEEL, GRIJS, ORANJE

MAP = "geschiedenis-start"
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


p = prent("tijdlijn-1789", "Een tijdlijn van 1600 tot 1900 met het jaar 1789 aangeduid")
p.pijl(40, 260, 770, 260, DONKER, 5)
for i, j in enumerate((1600, 1700, 1800, 1900)):
    x = 100 + i * 200
    p.lijn(x, 230, x, 290, DONKER, 4)
    p.tekst(x, 330, f"{j}", 32, vet=True)
    if i < 3:
        for k in range(1, 10):
            p.lijn(x + k * 20, 250, x + k * 20, 270, GRIJS, 2)
x89 = 100 + 200 + 89 * 2
p.cirkel(x89, 260, 12, ROOD, DONKER, 2)
p.tekst(x89, 210, "1789", 34, vet=True, kleur=ROOD)
p.tekst(400, 430, "In welke eeuw?", 30, vet=True, kleur=ROOD)

p = prent("tijdlijn-50-voor-na", "Een tijdlijn rond het begin van onze jaartelling met 50 v.Chr. en 50 n.Chr.")
p.pijl(40, 260, 770, 260, DONKER, 5)
p.lijn(400, 220, 400, 300, GROEN, 5)
p.tekst(400, 205, "geboorte van Christus", 24, vet=True, kleur=GROEN)
for x, t in ((180, "50 v.Chr."), (620, "50 n.Chr.")):
    p.cirkel(x, 260, 12, ROOD, DONKER, 2)
    p.tekst(x, 320, t, 30, vet=True, kleur=ROOD)
p.pad("M180,350 Q400,470 620,350", dik=4, rand=ORANJE, extra='stroke-dasharray="10 8"')
p.tekst(400, 455, "?", 48, vet=True, kleur=ROOD)


# Eigen beelden van Connectopia, gemaakt met AI (Kim, 29/11); originelen in de projectmap
# beelden-gewone-hoofdstukken/eigen-beelden/start, bron in ../fotobronnen-geschiedenis-start.json.
FOTOS = {
    "foto-nijl": "Een brede rivier door de woestijn met groene oevers, palmbomen en zeilbootjes",
    "foto-lakenmarkt": "Een middeleeuwse markt op een stadsplein met kooplui die rollen gekleurde stof verkopen",
    "foto-carnavalsstoet": "Een kleurrijke carnavalsstoet met praalwagen en muzikanten in een oude stad",
    "foto-archeoloog": "Een archeoloog aan het werk in een opgraving (Commons)",
    "foto-aquaduct": "Het Romeinse aquaduct Pont du Gard (Commons)",
    "foto-parthenon": "Het Parthenon in Athene (Commons)",
    "foto-monnik": "Middeleeuwse miniatuur van een kopiist die een boek overschrijft (Commons)",
    "foto-burcht": "Getekende burcht met torens, slotgracht en ophaalbrug (eigen beeld)",
}

KOPPELING = [
    ("Tijd en tijdlijn", 3, "tijdlijn-1789"),
    ("Tijd en tijdlijn", 11, "tijdlijn-50-voor-na"),
    ("Van de prehistorie tot de Romeinen", 13, "foto-nijl"),
    ("Van de middeleeuwen tot nu", 26, "foto-lakenmarkt"),
    ("Nog meer voor het 6de leerjaar", 38, "foto-carnavalsstoet", "start/geschiedenis-extra-6de.json"),
    ("Tijd en tijdlijn", 7, "foto-archeoloog"),
    ("Van de prehistorie tot de Romeinen", 4, "foto-aquaduct"),
    ("Van de prehistorie tot de Romeinen", 18, "foto-parthenon"),
    ("Van de middeleeuwen tot nu", 1, "foto-monnik"),
    ("Van de middeleeuwen tot nu", 22, "foto-burcht"),
]
