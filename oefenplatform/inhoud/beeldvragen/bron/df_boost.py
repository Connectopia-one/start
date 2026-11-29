"""Beelden bij gewone vragen van 🚀 Boost dubbele finaliteit.

Veel vragen in dubbele finaliteit zijn letterlijk dezelfde als in doorstroom.
Die krijgen hetzelfde beeld (hergebruik met "map/naam"). Gemaakt door de
vraagteksten van beide niveaus te vergelijken; nieuwe eigen beelden komen
onderaan.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam, importbestand).
"""
MAP = "boost-df"
PRENTEN = []

KOPPELING = [
    ('Waar ligt het, en hoe weet je dat? — deel 1', 5, 'aardrijkskunde-boost/poolcirkels', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar ligt het, en hoe weet je dat? — deel 1', 19, 'aardrijkskunde-boost/kwadranten', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar ligt het, en hoe weet je dat? — deel 2', 0, 'aardrijkskunde-boost/mercator-raster', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar ligt het, en hoe weet je dat? — deel 2', 9, 'aardrijkskunde-boost/twee-ritten', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar wonen de mensen? — deel 1', 5, 'aardrijkskunde-boost/foto-sahara', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar wonen de mensen? — deel 1', 6, 'aardrijkskunde-boost/nijlvallei', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar wonen de mensen? — deel 1', 10, 'aardrijkskunde-boost/twee-spreidingen', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar wonen de mensen? — deel 1', 13, 'aardrijkskunde-boost/foto-toendra', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar wonen de mensen? — deel 1', 15, 'aardrijkskunde-boost/foto-nijldelta', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Waar wonen de mensen? — deel 1', 17, 'aardrijkskunde-boost/foto-nijl-nacht', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Hoe een bevolking verandert — deel 1', 8, 'aardrijkskunde-boost/histogram-brede-basis', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Hoe een bevolking verandert — deel 1', 10, 'aardrijkskunde-boost/histogram-inkeping', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Stad en platteland — deel 1', 3, 'aardrijkskunde-boost/stad-naar-dorp', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Stad en platteland — deel 1', 19, 'aardrijkskunde-boost/bedrijf-snelweg', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Stad en platteland — deel 2', 15, 'aardrijkskunde-boost/temperatuur-stad', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Stad en platteland — deel 2', 18, 'aardrijkskunde-boost/gemeente-1970-nu', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Grondstoffen, energie en industrie — deel 1', 0, 'aardrijkskunde-boost/groeve-en-mijn', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Grondstoffen, energie en industrie — deel 1', 1, 'aardrijkskunde-boost/foto-dagbouw', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Grondstoffen, energie en industrie — deel 1', 6, 'aardrijkskunde-boost/foto-windmolens-zee', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Grondstoffen, energie en industrie — deel 1', 8, 'aardrijkskunde-boost/foto-zonnepark', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Grondstoffen, energie en industrie — deel 1', 15, 'aardrijkskunde-boost/stuwdam', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Grondstoffen, energie en industrie — deel 2', 3, 'aardrijkskunde-boost/haven-chemie', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Grondstoffen, energie en industrie — deel 2', 11, 'aardrijkskunde-boost/kledingketen', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Grondstoffen, energie en industrie — deel 2', 19, 'aardrijkskunde-boost/foto-haven', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Landbouw, handel en toerisme — deel 1', 2, 'aardrijkskunde-boost/intensief-extensief', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Landbouw, handel en toerisme — deel 1', 3, 'aardrijkskunde-boost/foto-rijstterrassen', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Landbouw, handel en toerisme — deel 1', 7, 'aardrijkskunde-boost/foto-serres-almeria', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Landbouw, handel en toerisme — deel 1', 14, 'aardrijkskunde-boost/foto-ontbossing', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Landbouw, handel en toerisme — deel 2', 4, 'aardrijkskunde-boost/wintersport-hoogte', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Landbouw, handel en toerisme — deel 2', 16, 'aardrijkskunde-boost/distributie-snelweg', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Mondialisering — deel 1', 3, 'aardrijkskunde-boost/gsm-keten', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Mondialisering — deel 1', 7, 'aardrijkskunde-boost/container', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Mondialisering — deel 2', 8, 'aardrijkskunde-boost/verpleegkundigen', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Mondialisering — deel 2', 13, 'aardrijkskunde-boost/lege-streek', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Duurzaam omgaan met de ruimte — deel 1', 13, 'aardrijkskunde-boost/akker-wordt-terrein', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Duurzaam omgaan met de ruimte — deel 1', 16, 'aardrijkskunde-boost/compact-of-verspreid', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Duurzaam omgaan met de ruimte — deel 2', 0, 'aardrijkskunde-boost/versnippering', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Duurzaam omgaan met de ruimte — deel 2', 14, 'aardrijkskunde-boost/verharding-regen', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Het versterkte broeikaseffect — deel 1', 12, 'aardrijkskunde-boost/broeikas-schema', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Het versterkte broeikaseffect — deel 2', 3, 'aardrijkskunde-boost/foto-gletsjer-smelt', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Het versterkte broeikaseffect — deel 2', 4, 'aardrijkskunde-boost/landijs-zeeijs', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Het versterkte broeikaseffect — deel 2', 8, 'aardrijkskunde-boost/foto-orkaan', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Het versterkte broeikaseffect — deel 2', 17, 'aardrijkskunde-boost/co2-grafiek', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Een geografisch onderzoek voeren — deel 1', 10, 'aardrijkskunde-boost/systeemdenkschema', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Een geografisch onderzoek voeren — deel 2', 6, 'aardrijkskunde-boost/kaartlagen', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Een geografisch onderzoek voeren — deel 2', 8, 'aardrijkskunde-boost/overstroming-wijk', 'boost-dubbele-finaliteit/aardrijkskunde.json'),
    ('Het historisch referentiekader — deel 1', 1, 'geschiedenis-boost/tijdbalk-periodes', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Het historisch referentiekader — deel 1', 12, 'geschiedenis-boost/vier-domeinen', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Het historisch referentiekader — deel 2', 1, 'geschiedenis-boost/ruraal-stedelijk', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Het historisch referentiekader — deel 2', 7, 'geschiedenis-boost/tijdbalk-476', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Van Rome naar de Franken — deel 1', 13, 'geschiedenis-boost/erfrecht-verdeling', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Van Rome naar de Franken — deel 2', 11, 'geschiedenis-boost/verdun-drie-delen', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Standen, domein en stad — deel 1', 13, 'geschiedenis-boost/drieslagstelsel', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Standen, domein en stad — deel 1', 19, 'geschiedenis-boost/drie-standen-prent', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Standen, domein en stad — deel 2', 1, 'geschiedenis-boost/stad-aan-rivier', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Standen, domein en stad — deel 2', 12, 'geschiedenis-boost/belfort-en-kerk', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Geloof, kunst en macht in de middeleeuwen — deel 1', 13, 'geschiedenis-boost/bogen-rond-spits', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Geloof, kunst en macht in de middeleeuwen — deel 2', 11, 'geschiedenis-boost/zijderoute', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ("De 'Nieuwe' Wereld en de driehoekshandel — deel 1", 2, 'geschiedenis-boost/astrolabium', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ("De 'Nieuwe' Wereld en de driehoekshandel — deel 2", 0, 'geschiedenis-boost/driehoekshandel', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ("De 'Nieuwe' Wereld en de driehoekshandel — deel 2", 2, 'geschiedenis-boost/driehoekshandel-oversteek', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Humanisme, Reformatie, renaissance en barok — deel 1', 3, 'geschiedenis-boost/drukpers', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Humanisme, Reformatie, renaissance en barok — deel 1', 8, 'geschiedenis-boost/kerkdeur-stellingen', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Humanisme, Reformatie, renaissance en barok — deel 2', 2, 'geschiedenis-boost/perspectief', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Vorsten, opstand en de Verlichting — deel 1', 2, 'geschiedenis-boost/zonne-embleem', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Vorsten, opstand en de Verlichting — deel 2', 2, 'geschiedenis-boost/drie-machten', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Amerika, Frankrijk en de industriële omwenteling — deel 1', 8, 'geschiedenis-boost/burcht-parijs', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Amerika, Frankrijk en de industriële omwenteling — deel 2', 2, 'geschiedenis-boost/stoommachine', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Het Ottomaanse Rijk en samenlevingen vergelijken — deel 1', 17, 'geschiedenis-boost/moskee-koepels', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Het Ottomaanse Rijk en samenlevingen vergelijken — deel 2', 17, 'geschiedenis-boost/anachronisme', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Redeneren met historische bronnen — deel 1', 3, 'geschiedenis-boost/bron-oud-nieuw', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Redeneren met historische bronnen — deel 1', 13, 'geschiedenis-boost/scherven-en-munt', 'boost-dubbele-finaliteit/geschiedenis.json'),
    ('Micro-organismen, het microbioom en bewaring — deel 2', 0, 'biologie-boost/gist-deeg', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Voortplanting en de hormonale regeling — deel 1', 4, 'biologie-boost/cyclus-28-dagen', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Voortplanting en de hormonale regeling — deel 1', 17, 'biologie-boost/vrouwelijke-organen', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Mengsels en zuivere stoffen — deel 1', 0, 'chemie-boost/deeltjes-stof-mengsel', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Mengsels en zuivere stoffen — deel 1', 4, 'chemie-boost/suspensie-sap', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Mengsels en zuivere stoffen — deel 2', 10, 'natuurwetenschappen-boost/chromatografie', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Chemische formules en chemische reacties — deel 1', 12, 'chemie-boost/grafiet-diamant', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Chemische formules en chemische reacties — deel 2', 0, 'chemie-boost/balans-gesloten-fles', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Chemische formules en chemische reacties — deel 2', 11, 'chemie-boost/balans-gesloten-fles', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Chemische formules en chemische reacties — deel 2', 13, 'chemie-boost/energiediagram-as', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('De bouw van het atoom en het periodiek systeem — deel 1', 0, 'chemie-boost/atoommodel', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('De bouw van het atoom en het periodiek systeem — deel 1', 7, 'chemie-boost/kern-stadion', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('De bouw van het atoom en het periodiek systeem — deel 2', 18, 'chemie-boost/pse-kolom', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Energieomzettingen, vermogen en rendement — deel 1', 7, 'fysica-boost/bal-valt-muur', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Warmte, faseovergangen en inwendige energie — deel 2', 4, 'fysica-boost/fasen-driehoek', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Warmte, faseovergangen en inwendige energie — deel 2', 10, 'fysica-boost/opwarmingscurve', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Kracht als vector en bewegingstoestand — deel 1', 12, 'fysica-boost/boek-op-tafel', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Kracht als vector en bewegingstoestand — deel 1', 13, 'fysica-boost/parachutist', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Kracht als vector en bewegingstoestand — deel 2', 7, 'natuurwetenschappen-boost/krachten-90-graden', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Druk in het dagelijkse leven — deel 1', 3, 'fysica-boost/sneeuwschoenen', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Druk in het dagelijkse leven — deel 1', 15, 'fysica-boost/blok-twee-zijden', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Druk in het dagelijkse leven — deel 2', 0, 'fysica-boost/gas-deeltjes-vat', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Druk in het dagelijkse leven — deel 2', 15, 'natuurwetenschappen-boost/ballon-koelkast', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Elektriciteit, de wet van Ohm en veiligheid — deel 1', 3, 'natuurwetenschappen-boost/kring-12-volt', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Elektriciteit, de wet van Ohm en veiligheid — deel 2', 19, 'natuurwetenschappen-boost/stekkerdoos-vol', 'boost-dubbele-finaliteit/natuurwetenschappen.json'),
    ('Een opgave aanpakken: van context naar wiskunde — deel 1', 11, 'wiskunde-boost/ladder-muur', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Een opgave aanpakken: van context naar wiskunde — deel 2', 6, 'wiskunde-boost/toren-kijkhoek', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Ordenen, afronden en intervallen — deel 1', 12, 'wiskunde-boost/weegschaal-2-5', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Ordenen, afronden en intervallen — deel 2', 10, 'wiskunde-boost/aarde-zon', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Rechten, vlakken en gelijkvormigheid — deel 1', 12, 'wiskunde-boost/balk', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Rechten, vlakken en gelijkvormigheid — deel 2', 4, 'wiskunde-boost/kaart-8cm', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Pythagoras en de rechthoekige driehoek — deel 1', 5, 'wiskunde-boost/ladder-5-3', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Pythagoras en de rechthoekige driehoek — deel 2', 3, 'wiskunde-boost/boom-kijkhoek', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Functies en de rechte — deel 1', 10, 'wiskunde-boost/tabel-4-7-10', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Functies en de rechte — deel 2', 8, 'wiskunde-boost/fietser-5km', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Telproblemen met boom- en venndiagram — deel 1', 9, 'wiskunde-boost/menu-3-4-2', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Telproblemen met boom- en venndiagram — deel 2', 4, 'wiskunde-boost/venn-25-sport', 'boost-dubbele-finaliteit/wiskunde.json'),
    ('Statistiek: voorstellingen, centrum en spreiding — deel 1', 3, 'wiskunde-spark/klas-fiets', 'boost-dubbele-finaliteit/wiskunde.json'),
]

# --- eigen tekeningen voor de vakken die enkel in dubbele finaliteit bestaan ----
import json
import math
from pathlib import Path
from teken import (Prent, mens, huis, boom, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from ec_boost import vraag, blok, factuur, trekening

_INHOUD = Path(__file__).resolve().parents[2]
TE = "boost-dubbele-finaliteit/toegepaste-economie.json"
EBW = "boost-dubbele-finaliteit/economie-en-bedrijfswetenschappen.json"
GZW = "boost-dubbele-finaliteit/gezondheid-zorg-en-welzijn.json"
OPH = "boost-dubbele-finaliteit/ontwikkeling-en-pedagogisch-handelen.json"


def _titel(best, begin, deel):
    for h in json.loads((_INHOUD / best).read_text(encoding="utf-8"))["hoofdstukken"]:
        if h["titel"].startswith(begin) and h["titel"].endswith(f"deel {deel}"):
            return h["titel"]
    raise SystemExit(f"Geen hoofdstuk {begin} deel {deel} in {best}")


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def k(best, begin, deel, nr, naam):
    KOPPELING.append((_titel(best, begin, deel), nr, naam, best))


# ===== toegepaste economie ======================================================
p = prent("balans-80-30", "Een balans: links bezit 80 000 euro, rechts schulden 30 000 euro en een vraagteken bij het eigen vermogen")
p.tekst(400, 50, "BALANS", 32, vet=True)
p.lijn(120, 70, 680, 70, DONKER, 4)
p.lijn(400, 70, 400, 420, DONKER, 4)
p.tekst(260, 110, "Bezit", 28, vet=True, kleur=GRIJS)
p.tekst(540, 110, "Vermogen", 28, vet=True, kleur=GRIJS)
p.tekst(260, 200, "80 000 euro", 30, vet=True)
p.tekst(540, 190, "Schulden", 26)
p.tekst(540, 230, "30 000 euro", 30, vet=True)
p.tekst(540, 300, "Eigen vermogen", 26)
vraag(p, 540, 355)
k(TE, "De balans en de resultatenrekening", 1, 16, "balans-80-30")

p = prent("opbrengsten-kosten", "Twee staven: opbrengsten 120 000 euro en kosten 95 000 euro, met een vraagteken bij het resultaat")
p.lijn(120, 430, 680, 430, DONKER, 4)
for x, h, t, kl, w in ((200, 330, "Opbrengsten", GROEN, "120 000"), (420, 261, "Kosten", ORANJE, "95 000")):
    p.rect(x, 430 - h, 140, h, kl, DONKER, 0, 3)
    p.tekst(x + 70, 470, t, 26, vet=True)
    p.tekst(x + 70, 420 - h, w, 26, vet=True)
p.tekst(680, 260, "Resultaat", 26, vet=True)
vraag(p, 680, 320)
k(TE, "De balans en de resultatenrekening", 2, 10, "opbrengsten-kosten")

p = prent("factuur-1000-korting", "Een factuur met 1 000 euro goederen, 10 procent handelskorting en een vraagteken bij wat overblijft")
factuur(p, [("Goederen", "1 000,00", False), ("Handelskorting 10 %", "?", False), ("Netto", "?", True)], y=80)
k(TE, "Aankopen: documenten, kortingen en btw", 2, 3, "factuur-1000-korting")

p = prent("factuur-vervoer", "Een factuur met 500 euro goederen en 50 euro vervoer; de btw-lijn heeft een vraagteken")
factuur(p, [("Goederen", "500,00", False), ("Vervoer", "50,00", False), ("Btw 21 %", "?", False), ("Totaal", "?", True)], y=60)
k(TE, "Aankopen: documenten, kortingen en btw", 2, 16, "factuur-vervoer")

p = prent("factuur-twee-tarieven", "Een factuur met 600 euro aan 6 procent en 400 euro aan 21 procent btw; de btw is een vraagteken")
factuur(p, [("Goederen aan 6 %", "600,00", False), ("Goederen aan 21 %", "400,00", False), ("Btw samen", "?", True)], y=80)
k(TE, "Verkopen en de verkoopfactuur", 2, 10, "factuur-twee-tarieven")

p = prent("bakker-btw", "Molen, bakker en klant: de bakker betaalt 6 euro btw op bloem en rekent 18 euro btw op brood; wat hij doorstort is een vraagteken")
blok(p, 30, 170, 190, 110, "Molen")
blok(p, 305, 170, 190, 110, "Bakker", "#f3e3c3")
blok(p, 580, 170, 190, 110, "Klant")
p.pijl(220, 225, 300, 225, DONKER, 4)
p.pijl(495, 225, 575, 225, DONKER, 4)
p.tekst(262, 150, "bloem", 22)
p.tekst(262, 320, "btw 6 euro", 22, vet=True, kleur=BLAUW)
p.tekst(537, 150, "brood", 22)
p.tekst(537, 320, "btw 18 euro", 22, vet=True, kleur=BLAUW)
p.pijl(400, 285, 400, 390, ROOD, 4)
blok(p, 300, 395, 200, 70, "Staat", "#eef3e6")
vraag(p, 450, 360, 40)
k(TE, "De btw en de btw-aangifte", 1, 15, "bakker-btw")

p = prent("btw-saldo", "Twee vakken van een btw-aangifte: verschuldigd 4 200 euro, aftrekbaar 2 800 euro, saldo vraagteken")
p.rect(150, 60, 500, 380, "#ffffff", DONKER, 8, 3)
p.tekst(400, 110, "Btw-aangifte", 30, vet=True, kleur=GROEN)
for i, (t, w) in enumerate((("Verschuldigde btw", "4 200"), ("Aftrekbare btw", "2 800"), ("Saldo", "?"))):
    y = 190 + i * 85
    p.tekst(180, y, t, 26, "start", vet=(i == 2))
    p.rect(470, y - 38, 150, 56, "#f7f7f2", DONKER, 4, 2)
    if w == "?":
        vraag(p, 545, y + 6, 40)
    else:
        p.tekst(605, y, w, 26, "end", vet=True)
k(TE, "De btw en de btw-aangifte", 2, 10, "btw-saldo")

p = prent("kas-t-rekening", "T-rekening Kas met 5 000 euro in debet en 3 200 euro in credit; het saldo is een vraagteken")
trekening(p, 220, 70, "Kas", 360, 300)
p.tekst(310, 190, "5 000", 30, vet=True)
p.tekst(490, 190, "3 200", 30, vet=True)
p.tekst(400, 440, "Saldo:", 28, "end", vet=True)
vraag(p, 450, 445)
k(TE, "Van proefbalans tot eindbalans", 1, 16, "kas-t-rekening")

p = prent("machine-5-jaar", "Een machine met een prijskaartje van 20 000 euro en vijf kalenderbladen voor vijf jaar")
p.rect(90, 200, 280, 200, "#c9d3dc", DONKER, 10, 3)
p.rect(120, 230, 120, 80, LICHTBLAUW, DONKER, 4, 3)
p.cirkel(310, 270, 30, LICHTGRIJS, DONKER, 3)
p.rect(110, 400, 40, 30, DONKER, DONKER, 0, 1)
p.rect(310, 400, 40, 30, DONKER, DONKER, 0, 1)
p.lijn(60, 430, 400, 430, DONKER, 3)
p.veelhoek([(260, 120), (380, 120), (400, 145), (380, 170), (260, 170)], "#fff3c4", DONKER)
p.tekst(320, 155, "20 000 €", 24, vet=True)
p.lijn(330, 170, 300, 200, DONKER, 2)
for i in range(5):
    x = 440 + (i % 3) * 110
    y = 120 + (i // 3) * 150
    p.rect(x, y, 90, 100, "#ffffff", DONKER, 6, 3)
    p.rect(x, y, 90, 26, ROOD, DONKER, 6, 3)
    p.tekst(x + 45, y + 78, f"jaar {i + 1}", 22, vet=True)
k(TE, "Van proefbalans tot eindbalans", 2, 2, "machine-5-jaar")

p = prent("rekenblad-cel", "Een stukje rekenblad met kolommen A tot E en rijen 1 tot 6; één cel is groen gekleurd")
x0, y0, cb, ch = 150, 60, 110, 56
p.rect(x0, y0, 50, ch, LICHTGRIJS, GRIJS, 0, 2)
for c in range(5):
    p.rect(x0 + 50 + c * cb, y0, cb, ch, LICHTGRIJS, GRIJS, 0, 2)
    p.tekst(x0 + 50 + c * cb + cb / 2, y0 + 37, "ABCDE"[c], 26, vet=True)
for r in range(6):
    y = y0 + ch + r * ch
    p.rect(x0, y, 50, ch, LICHTGRIJS, GRIJS, 0, 2)
    p.tekst(x0 + 25, y + 37, str(r + 1), 24, vet=True)
    for c in range(5):
        vul = LICHTGROEN if (c, r) == (1, 2) else "#ffffff"
        p.rect(x0 + 50 + c * cb, y, cb, ch, vul, GRIJS, 0, 2)
p.rect(x0 + 50 + cb, y0 + ch * 3, cb, ch, "none", GROEN, 0, 5)
k(TE, "Het rekenblad: cellen, bereiken en opmaak", 1, 1, "rekenblad-cel")

# ===== economie en bedrijfswetenschappen ========================================
p = prent("organogram-stippel", "Een organogram: directeur bovenaan, drie afdelingen eronder, en een vakje opzij verbonden met een stippellijn")
blok(p, 300, 40, 200, 70, "Directeur", "#eef3e6", 24)
p.lijn(400, 110, 400, 250, DONKER, 4)
p.lijn(150, 250, 650, 250, DONKER, 4)
for x, t in ((60, "Aankoop"), (310, "Productie"), (560, "Verkoop")):
    p.lijn(x + 90, 250, x + 90, 300, DONKER, 4)
    blok(p, x, 300, 180, 70, t, LICHTGRIJS, 24)
p.lijn(400, 165, 560, 165, DONKER, 4)
p.svg('<line x1="400" y1="165" x2="560" y2="165" stroke="#ffffff" stroke-width="5" stroke-dasharray="14 12"/>')
blok(p, 560, 130, 200, 70, "Juridisch advies", "#fff3c4", 22)
k(EBW, "De organisatiestructuur van een onderneming", 2, 3, "organogram-stippel")

p = prent("pakje-japan", "Een klein pakje met een etiket 'dringend' en een gestippelde pijl van België naar Japan")
p.ellips(400, 260, 360, 200, LICHTBLAUW, "none", 0)
p.pad("M110,170 Q170,110 260,140 Q300,200 250,260 Q180,300 130,250 Z", LICHTGROEN, DONKER, 2)
p.pad("M560,180 Q600,140 640,170 Q660,230 620,280 Q590,250 575,220 Z", LICHTGROEN, DONKER, 2)
p.cirkel(205, 200, 10, ROOD, DONKER, 2)
p.tekst(205, 180, "België", 22, vet=True)
p.cirkel(615, 215, 10, ROOD, DONKER, 2)
p.tekst(640, 310, "Japan", 22, vet=True)
p.boogpijl("M215,195 Q410,40 605,205", ROOD, 5)
p.rect(330, 330, 140, 100, ZAND, BRUIN, 6, 3)
p.lijn(400, 330, 400, 430, BRUIN, 3)
p.rect(345, 345, 110, 34, "#ffffff", ROOD, 4, 2)
p.tekst(400, 370, "DRINGEND", 18, vet=True, kleur=ROOD)
k(EBW, "Transport, expeditie en logistiek", 1, 9, "pakje-japan")

p = prent("werkplaats-vol", "Een kleine werkplaats met één machine waar al zes werkers rond staan, en een zevende komt binnen")
p.rect(60, 120, 560, 320, "#f3eee0", DONKER, 0, 3)
p.rect(250, 280, 180, 110, "#c9d3dc", DONKER, 8, 3)
p.cirkel(340, 335, 28, LICHTGRIJS, DONKER, 3)
for x in (130, 190, 470, 530, 220, 460):
    mens(p, x, 430 if x not in (220, 460) else 270, 1.4)
p.rect(620, 300, 20, 140, "#ffffff", "none", 0, 0)
mens(p, 700, 440, 1.6, ORANJE)
p.pijl(690, 330, 640, 330, ORANJE, 4)
vraag(p, 720, 250)
k(EBW, "De productiefactoren en de productie", 2, 15, "werkplaats-vol")

p = prent("vier-glazen-water", "Na het sporten: vier glazen water op een rij, genummerd 1 tot 4")
p.lijn(80, 400, 720, 400, DONKER, 3)
for i in range(4):
    x = 130 + i * 150
    p.veelhoek([(x, 220), (x + 100, 220), (x + 88, 400), (x + 12, 400)], "#eef6fb", DONKER, 3)
    p.veelhoek([(x + 6, 260), (x + 94, 260), (x + 88, 398), (x + 12, 398)], LICHTBLAUW, "none", 0)
    p.tekst(x + 50, 450, f"{i + 1}", 32, vet=True)
p.tekst(400, 140, "na het sporten", 30, vet=True, kleur=GRIJS)
k(EBW, "Nut, voorkeuren en de vraag van de consument", 1, 2, "vier-glazen-water")

# ===== gezondheid, zorg en welzijn ===============================================
p = prent("rolstoel-trap", "Een kind in een rolstoel staat voor een trap naar de deur van een school")
p.lijn(30, 440, 770, 440, DONKER, 3)
p.rect(420, 80, 330, 260, "#f0d9c0", DONKER, 0, 3)
p.rect(420, 50, 330, 34, ROOD, DONKER, 0, 3)
p.tekst(585, 76, "SCHOOL", 24, kleur="#ffffff", vet=True)
p.rect(560, 230, 70, 110, BRUIN, DONKER, 0, 3)
for i in range(4):
    p.rect(480 + i * 0, 340 + i * 25, 230 + i * 50, 25, LICHTGRIJS, DONKER, 0, 2)
p.cirkel(220, 395, 45, "none", DONKER, 5)
p.cirkel(280, 425, 15, "none", DONKER, 4)
p.lijn(180, 340, 280, 340, DONKER, 5)
p.lijn(180, 280, 180, 350, DONKER, 5)
p.lijn(280, 340, 290, 410, DONKER, 4)
p.cirkel(215, 255, 16, BLAUW, BLAUW, 1)
p.lijn(215, 271, 215, 330, BLAUW, 6)
p.lijn(215, 330, 270, 330, BLAUW, 6)
p.lijn(270, 330, 275, 380, BLAUW, 6)
p.lijn(215, 295, 255, 315, BLAUW, 5)
k(GZW, "Gezondheid in kaart: Gordon en het ICF", 2, 9, "rolstoel-trap")

p = prent("pupil-licht-donker", "Twee ogen: links in het donker met een grote pupil, rechts in fel licht met een kleine pupil")
for x, r, lucht, zon in ((220, 46, "#3a3f4a", False), (580, 16, "#fff6cf", True)):
    p.rect(x - 170, 80, 340, 340, lucht, DONKER, 16, 3)
    p.ellips(x, 250, 130, 75, "#ffffff", DONKER, 4)
    p.cirkel(x, 250, 60, "#6e9a4c", DONKER, 3)
    p.cirkel(x, 250, r, "#111111", "#111111", 1)
    if zon:
        p.cirkel(x + 120, 130, 30, GEEL, ORANJE, 3)
p.tekst(220, 460, "donker", 28, vet=True)
p.tekst(580, 460, "fel licht", 28, vet=True)
k(GZW, "Het oog en het oor", 1, 8, "pupil-licht-donker")

p = prent("koelkast-thermometers", "Een open koelkast met drie plaatsen waar een thermometer met een vraagteken hangt")
p.rect(250, 30, 300, 440, "#f4f7f9", DONKER, 14, 4)
for y in (150, 260, 350):
    p.lijn(260, y, 540, y, GRIJS, 4)
p.rect(270, 360, 260, 90, LICHTBLAUW, GRIJS, 6, 2)
for y in (110, 220, 320):
    p.rect(470, y - 50, 22, 70, "#ffffff", DONKER, 10, 2)
    p.cirkel(481, y + 25, 13, ROOD, DONKER, 2)
    vraag(p, 600, y + 10, 40)
p.rect(290, 195, 60, 55, "#f3e3c3", DONKER, 4, 2)
p.rect(370, 95, 50, 55, LICHTGROEN, DONKER, 4, 2)
k(GZW, "Voedsel bewaren", 2, 0, "koelkast-thermometers")

p = prent("onderhoudsetiket", "Een onderhoudsetiket met vijf symbolen; één symbool is doorstreept")
p.rect(130, 120, 540, 200, "#ffffff", DONKER, 10, 3)
# wastobbe
p.pad("M170,190 L260,190 L250,260 L180,260 Z", "#ffffff", DONKER, 4)
p.tekst(215, 245, "40", 22, vet=True)
# driehoek
p.veelhoek([(300, 260), (350, 180), (400, 260)], "#ffffff", DONKER, 4)
# strijkijzer doorstreept
p.pad("M440,255 L540,255 L530,215 Q500,195 460,205 Z", "#ffffff", DONKER, 4)
p.lijn(440, 180, 545, 270, ROOD, 6)
p.lijn(545, 180, 440, 270, ROOD, 6)
# droogtrommel
p.rect(575, 185, 75, 75, "#ffffff", DONKER, 4, 4)
p.cirkel(612, 222, 25, "#ffffff", DONKER, 4)
p.tekst(400, 380, "onderhoudsetiket van een trui", 26, vet=True, kleur=GRIJS)
k(GZW, "Linnenzorg: sorteren, wassen en strijken", 1, 9, "onderhoudsetiket")

p = prent("vaccinatie", "Een verpleegkundige geeft een kind een prik in de bovenarm")
p.lijn(60, 440, 740, 440, DONKER, 3)
mens(p, 300, 440, 2.4, BLAUW)
mens(p, 560, 440, 3.4, GROEN)
p.rect(340, 360, 120, 18, "#d8e6ee", DONKER, 4, 3)
p.lijn(318, 369, 340, 369, DONKER, 2)
p.rect(460, 364, 40, 10, GRIJS, GRIJS, 2, 1)
p.lijn(500, 369, 525, 340, GROEN, 5)
p.tekst(400, 120, "vaccin tegen mazelen", 28, vet=True)
k(GZW, "Gezondheid bevorderen: preventie, voeding en beweging", 1, 5, "vaccinatie")

# ===== ontwikkeling en pedagogisch handelen =======================================
p = prent("sporter-geen-club", "Iemand met een sporttas op straat bij een wegwijzer: 'sportclub 30 km'")
p.lijn(30, 440, 770, 440, DONKER, 3)
for x in (40, 120):
    huis(p, x, 440, 70)
mens(p, 330, 440, 2.6)
p.rect(345, 340, 60, 40, BLAUW, DONKER, 6, 2)
p.lijn(560, 440, 560, 200, DONKER, 6)
p.veelhoek([(470, 190), (720, 190), (750, 230), (720, 270), (470, 270)], "#ffffff", DONKER)
p.tekst(605, 222, "sportclub", 26, vet=True)
p.tekst(605, 258, "30 km", 26, vet=True, kleur=ROOD)
k(OPH, "Wat bepaalt onze gezondheid", 2, 4, "sporter-geen-club")

p = prent("meetlat-10cm", "Een kind tegen een meetlat aan de muur met twee streepjes: vorig jaar en nu, tien centimeter hoger")
p.rect(330, 40, 60, 400, "#fff3c4", DONKER, 0, 3)
for i in range(0, 400, 20):
    p.lijn(330, 40 + i, 345 + (10 if i % 100 == 0 else 0), 40 + i, DONKER, 2)
mens(p, 470, 440, 5.2, BLAUW)
p.lijn(300, 200, 420, 200, ROOD, 4)
p.tekst(290, 208, "vorig jaar", 22, "end", ROOD, True)
p.lijn(300, 160, 420, 160, GROEN, 4)
p.tekst(290, 168, "nu", 22, "end", GROEN, True)
k(OPH, "Ontwikkeling: de basisbegrippen", 1, 4, "meetlat-10cm")

p = prent("eerste-stapjes", "Een baby zet zijn eerste stapjes, met kleine voetafdrukken erachter")
p.lijn(40, 440, 760, 440, DONKER, 3)
for i, x in enumerate((90, 160, 230, 300)):
    p.ellips(x, 430 - (i % 2) * 6, 16, 8, LICHTGRIJS, GRIJS, 2)
p.cirkel(470, 250, 42, "#f3d9c0", DONKER, 3)
p.ellips(470, 340, 48, 60, LICHTBLAUW, DONKER, 3)
p.lijn(450, 395, 430, 440, DONKER, 8)
p.lijn(490, 395, 510, 440, DONKER, 8)
p.lijn(425, 320, 380, 290, DONKER, 7)
p.lijn(515, 320, 560, 290, DONKER, 7)
k(OPH, "Ontwikkeling: de basisbegrippen", 1, 5, "eerste-stapjes")

p = prent("koekjestrommel", "Een kind kijkt naar een koekjestrommel op tafel en houdt zijn handen thuis; een volwassene kijkt streng")
p.rect(300, 300, 260, 18, BRUIN, DONKER, 2, 2)
p.lijn(320, 318, 320, 440, BRUIN, 7)
p.lijn(540, 318, 540, 440, BRUIN, 7)
p.lijn(30, 440, 770, 440, DONKER, 3)
p.rect(390, 230, 80, 70, "#c9d3dc", DONKER, 8, 3)
p.ellips(430, 230, 40, 10, "#c9d3dc", DONKER, 3)
mens(p, 220, 440, 2.4, ORANJE)
mens(p, 650, 440, 3.6)
p.lijn(610, 330, 590, 290, DONKER, 5)
k(OPH, "Kohlberg en Erikson", 1, 4, "koekjestrommel")

p = prent("woonzorgcentrum", "Een oudere dame met een koffer en een wandelstok voor de deur van een woonzorgcentrum")
p.lijn(30, 440, 770, 440, DONKER, 3)
p.rect(330, 110, 420, 330, "#e3ead6", DONKER, 0, 3)
for r in range(3):
    for c in range(5):
        p.rect(350 + c * 80, 130 + r * 70, 45, 40, LICHTBLAUW, DONKER, 0, 2)
p.rect(500, 360, 70, 80, BRUIN, DONKER, 0, 3)
mens(p, 200, 440, 3.0, PAARS)
p.lijn(235, 360, 245, 440, BRUIN, 5)
p.rect(120, 380, 60, 60, ROOD, DONKER, 6, 3)
p.lijn(140, 380, 160, 380, DONKER, 4)
k(OPH, "De volwassene en de oudere", 2, 11, "woonzorgcentrum")
