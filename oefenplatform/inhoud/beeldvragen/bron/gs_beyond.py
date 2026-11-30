"""Beelden bij gewone vragen van geschiedenis 🌌 Beyond doorstroom.

Enkel bronnen uit het publiek domein of met vrije licentie, dezelfde als bij
de pittige vragen van geschiedenis Beyond (zie
public/examenvormen/geschiedenis-beyond/BRONNEN.txt). De bronregel staat onder
elke foto en verklapt nooit het antwoord.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import json
from pathlib import Path

MAP = "geschiedenis-beyond"
BEST = "beyond/geschiedenis.json"
PRENTEN = []
KOPPELING = []
_HOOFD = json.loads((Path(__file__).resolve().parents[2] / BEST).read_text(encoding="utf-8"))["hoofdstukken"]


def kv(begin, naam):
    """Koppel het beeld aan de (enige) vraag die met deze woorden begint."""
    hits = [(h["titel"], i) for h in _HOOFD for i, v in enumerate(h["vragen"]) if v["vraag"].startswith(begin)]
    if len(hits) != 1:
        raise SystemExit(f"{len(hits)} vragen voor: {begin}")
    KOPPELING.append((*hits[0], naam))


FOTOS = {
    "foto-stalin-affiche": "Sovjetaffiche met Stalin tussen arbeiders (Klutsis, 1935)",
    "foto-europa-1815": "Kaart van Europa na 1815 met drie ingekleurde staten (A, B, C)",
    "foto-septemberdagen": "Schilderij van de straatgevechten op de Grote Markt van Brussel in 1830",
    "foto-rubber-spotprent": "Britse spotprent uit 1906: een slang van rubber rond een Congolese man",
    "foto-wervingsaffiche": "Britse wervingsaffiche uit 1915",
    "foto-koude-oorlog-kaart": "Kaart van Europa tijdens de Koude Oorlog met NAVO en Warschaupact",
    "foto-kazerne": "Een grote witte kazerne in Mechelen, van bovenaf gezien",
    "foto-cr-affiche": "Kleurrijke Chinese staatsaffiche uit 1968",
    "foto-verdelingsplan": "Kaart van het VN-verdelingsplan voor Palestina (1947)",
    "foto-oslo-1993": "Rabin en Arafat schudden elkaar de hand bij het Witte Huis, Clinton in het midden",
    "foto-slavenschip": "Bovenaanzicht van het slavenschip Brookes, vol getekende mensen",
    "foto-eugenetica-logo": "Logo van het eugeneticacongres van 1921: een boom met wortels",
    "foto-friedrich": "Schilderij van een wandelaar boven een zee van nevel",
    "foto-monet": "Schilderij van een haven bij zonsopgang in losse toetsen",
    "foto-munch": "Schilderij van een figuur met de handen tegen het hoofd onder een rode lucht",
    "foto-delacroix": "Delacroix, De Vrijheid leidt het volk",
    "foto-arenleesters": "Millet, De arenleesters",
    "foto-justitiepaleis": "Het Justitiepaleis in Brussel",
}

kv("Een propaganda-affiche van Stalin kan je", "foto-stalin-affiche")
kv("De vorsten in Wenen hielden bij het tekenen", "foto-europa-1815")
kv("Welke stappen zette de Belgische revolutie na de septemberdagen", "foto-septemberdagen")
kv("Hoe werkte het rubberregime", "foto-rubber-spotprent")
kv("Een affiche van een regering uit 1915", "foto-wervingsaffiche")
kv("In welk jaar werd de Berlijnse Muur gebouwd", "foto-koude-oorlog-kaart")
kv("Vanuit welke Belgische kazerne", "foto-kazerne")
kv("Een staatsaffiche uit de Culturele Revolutie", "foto-cr-affiche")
kv("Zowel de Joodse leiders als de Arabische landen", "foto-verdelingsplan")
kv("Waarom liep het vredesproces van Oslo vast", "foto-oslo-1993")
kv("In welk jaar verbood Groot-Brittannië de slavenhandel", "foto-slavenschip")
kv("Hoe stelde de eugenetica zich voor op het logo", "foto-eugenetica-logo")
kv("Het nationalisme van de 19de eeuw vond veel inspiratie", "foto-friedrich")
kv("De naam impressionisme komt van", "foto-monet")
kv("Impressionisme en expressionisme zijn twee namen", "foto-munch")
kv("In welke vorm staan de figuren bij Delacroix", "foto-delacroix")
kv("Wat maakt de schikking van De arenleesters", "foto-arenleesters")
kv("Wat wilde de jonge Belgische staat tonen met het reusachtige Justitiepaleis", "foto-justitiepaleis")
