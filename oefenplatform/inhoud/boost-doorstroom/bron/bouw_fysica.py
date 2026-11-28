# -*- coding: utf-8 -*-
"""Zet de themabestanden `fy_*.py` samen in ../fysica.json.

    python3 bron/bouw_fysica.py

Boost doorstroom, tweede graad. De vakfiche fysica van de doorstroomfinaliteit
geldt enkel voor de studierichting natuurwetenschappen: die richting legt haar
wetenschappen af in drie aparte examens, biologie, chemie en fysica, in plaats
van één examen natuurwetenschappen.

De verdeling van de thema's volgt de gewichten achteraan op de fiche:
grootheden, eenheden, beweging en krachten 35 % (vijf thema's), druk en
gaswetten 15 % (twee), en telkens 10 % voor energie, warmteleer, elektriciteit,
optica en wetenschappelijk onderzoek en STEM (elk één thema).

Drie afspraken van de fiche zijn hier overgenomen, omdat een handboek verder
gaat dan het examen. Eén: de tweede wet van Newton staat er niet, en F = m.a
hoort dus niet in een vraag; het verband tussen de resulterende kracht en de
snelheid blijft kwalitatief. Twee: er staan geen formules voor de eenparig
veranderlijke beweging, dus die vragen gaan over grafieken lezen en over de
gemiddelde versnelling als Δv/Δt. Drie: de vragen blijven binnen de constanten
die een kind op het examen krijgt — g = 9,81 N/kg, massadichtheid van water
1000 kg/m³, luchtdruk 1013 hPa, c van water 4186 J/(kg.K), R = 8,31 J/(mol.K)
en T₀ = 273,15 K — en de andere waarden staan altijd bij de opgave.

Eén doel van de fiche, veilig en duurzaam werken, wordt op het examen niet echt
uitgevoerd maar uitgelegd. De vragen daarover vragen dus ook naar het waarom van
een handeling, niet naar de handeling zelf.

Elk thema is een bestand met een lijst DEEL1 en een lijst DEEL2 van twintig
vragen. Dit script maakt daar twee hoofdstukken van, "<thema> — deel 1" en
"<thema> — deel 2", en schrijft het importbestand van nul af aan.

Dezelfde bewaking als bij de andere vakken: twintig vragen per deel, geen
woordelijke dubbels in het hele vak, minstens drie opties per meerkeuzevraag,
20 à 30 % vragen met meerdere juiste antwoorden, en geen raadbare patronen
(het juiste antwoord dat altijd de langste is, of waar dat te vaak waar is).
"""

import importlib
import json
import pathlib
import sys

HIER = pathlib.Path(__file__).parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER.parents[1]))

from notatie import sluitend, zichtbaar  # noqa: E402  (pad moet eerst klaarstaan)
DOEL = HIER.parent / "fysica.json"

# De volgorde volgt de fiche. Vijf thema's voor grootheden, beweging en
# krachten (35 %), twee voor druk en de gaswetten (15 %), en één voor elk van de
# vijf laatste koppen van 10 %: samen twaalf thema's.
THEMAS = [
    ("fy_grootheden", "Grootheden, eenheden en nauwkeurig meten"),
    ("fy_erb", "Eenparig rechtlijnige beweging"),
    ("fy_evrb", "Versnelde beweging, vrije val en verticale worp"),
    ("fy_krachten", "Krachten, krachtenbalans en zwaartekracht"),
    ("fy_evenwicht", "Archimedeskracht, moment en evenwicht"),
    ("fy_druk", "Druk bij vaste stoffen en in vloeistoffen"),
    ("fy_gassen", "Gassen, temperatuur en de gaswetten"),
    ("fy_energie", "Arbeid, energie, vermogen en rendement"),
    ("fy_warmte", "Warmte, faseovergangen en de warmtebalans"),
    ("fy_elektriciteit", "Elektrische stroom, spanning en weerstand"),
    ("fy_optica", "Licht: weerkaatsing, breking en lenzen"),
    ("fy_onderzoek", "Veilig werken, meten en onderzoek"),
]

def controleer(titel: str, nummer: int, vraag: dict):
    plek = f"{titel}: vraag {nummer}"
    soort = vraag["type"]
    if soort == "meerkeuze":
        opties = vraag["opties"]
        if len(opties) < 3:
            raise SystemExit(f"{plek} heeft maar {len(opties)} opties")
        if len(set(opties)) != len(opties):
            raise SystemExit(f"{plek} heeft twee gelijke opties")
        antwoord = vraag["antwoord"]
        nummers = antwoord if isinstance(antwoord, list) else [antwoord]
        if isinstance(antwoord, list) and len(set(nummers)) < 2:
            raise SystemExit(f"{plek} moet minstens twee juiste antwoorden hebben")
        if len(set(nummers)) != len(nummers):
            raise SystemExit(f"{plek} noemt hetzelfde antwoord twee keer")
        if any(not isinstance(a, int) or not 0 <= a < len(opties) for a in nummers):
            raise SystemExit(f"{plek} wijst een optie aan die niet bestaat")
    elif soort == "waarofniet":
        if not isinstance(vraag["antwoord"], bool):
            raise SystemExit(f"{plek} is waar of niet waar en heeft geen boolean")
    elif soort == "invultekst":
        antwoord = vraag["antwoord"]
        antwoorden = antwoord if isinstance(antwoord, list) else [antwoord]
        if not antwoorden:
            raise SystemExit(f"{plek} heeft geen ingevuld antwoord")
        for a in antwoorden:
            if not isinstance(a, str) or not a.strip():
                raise SystemExit(f"{plek} heeft geen ingevuld antwoord")
            if len(a.split()) > 3:
                raise SystemExit(f"{plek} heeft een te lang invulantwoord: {a!r}")
    else:
        raise SystemExit(f"{plek} heeft een onbekend type: {soort}")
    if not vraag.get("uitleg"):
        raise SystemExit(f"{plek} heeft geen uitleg")


def gokpatronen(titel: str, vragen: list) -> list:
    """Kan je scoren zonder de leerstof te kennen?"""
    meldingen = []
    mk = [v for v in vragen if v["type"] == "meerkeuze"]
    langst = 0
    for v in mk:
        antw = v["antwoord"] if isinstance(v["antwoord"], list) else [v["antwoord"]]
        lengtes = [len(zichtbaar(o)) for o in v["opties"]]
        # "Geen van deze antwoorden" is bijna altijd de langste optie, en die
        # lengte zegt niets over de inhoud. Zulke opties blijven hier buiten.
        vrij = [i for i, o in enumerate(v["opties"]) if not sluitend(o)]
        juist = [i for i in antw if i in vrij]
        anders = [lengtes[i] for i in vrij if i not in antw]
        if juist and anders and min(lengtes[i] for i in juist) > max(anders) + 5:
            langst += 1
    if mk and langst > 0.4 * len(mk):
        meldingen.append(
            f"{titel}: bij {langst} van de {len(mk)} meerkeuzevragen is het juiste "
            f"antwoord duidelijk de langste optie. Maak de andere opties langer."
        )
    return meldingen


def evenwicht_waar(hoofdstukken: list) -> list:
    """Waar en niet waar moeten elkaar per hoofdstuk in evenwicht houden.

    Per hóófdstuk, niet per thema. Een kind maakt één hoofdstuk in één keer,
    dus daar moet het gokken niet lonen. `inhoud/controleer_patronen.py` kijkt
    op diezelfde manier; stonden die twee niet gelijk, dan kwam een scheef
    hoofdstuk hier door en pas veel later daar boven water.
    """
    meldingen = []
    per_thema = {}
    for h in hoofdstukken:
        for v in h["vragen"]:
            if v["type"] == "waarofniet":
                per_thema.setdefault(h["titel"], []).append(v["antwoord"])
    for thema, antwoorden in per_thema.items():
        waar = sum(1 for a in antwoorden if a)
        if not (0.35 <= waar / len(antwoorden) <= 0.65):
            meldingen.append(
                f"{thema}: {waar} van de {len(antwoorden)} waar/niet-waar-vragen is waar. "
                f"Dat is te scheef om niet te kunnen gokken."
            )
    return meldingen


def hoofdstukken_van(modulenaam: str, thema: str) -> list:
    mod = importlib.import_module(modulenaam)
    uit = []
    for nummer, vragen in ((1, mod.DEEL1), (2, mod.DEEL2)):
        titel = f"{thema} — deel {nummer}"
        if len(vragen) != 20:
            raise SystemExit(f"{titel} heeft {len(vragen)} vragen, verwacht 20")
        for i, vraag in enumerate(vragen, start=1):
            controleer(titel, i, vraag)
        uit.append(
            {"titel": titel, "niveau": "boost-doorstroom", "gratis": False, "vragen": vragen}
        )
    return uit


def main():
    hoofdstukken = []
    for modulenaam, thema in THEMAS:
        if not (HIER / f"{modulenaam}.py").exists():
            print(f"  {thema}: nog niet geschreven, overgeslagen")
            continue
        nieuw = hoofdstukken_van(modulenaam, thema)
        hoofdstukken += nieuw
        print(f"  {thema}: {sum(len(h['vragen']) for h in nieuw)} vragen")

    gezien = {}
    meerkeuze = meerdere = 0
    for h in hoofdstukken:
        for v in h["vragen"]:
            tekst = " ".join(v["vraag"].lower().split())
            if tekst in gezien:
                raise SystemExit(
                    f"Deze vraag staat twee keer, in {gezien[tekst]} en in {h['titel']}:\n  {v['vraag']}"
                )
            gezien[tekst] = h["titel"]
            if v["type"] == "meerkeuze":
                meerkeuze += 1
                if isinstance(v["antwoord"], list):
                    meerdere += 1

    for h in hoofdstukken:
        for melding in gokpatronen(h["titel"], h["vragen"]):
            raise SystemExit(melding)
    for melding in evenwicht_waar(hoofdstukken):
        raise SystemExit(melding)

    if meerkeuze:
        deel = meerdere / meerkeuze
        if not 0.20 <= deel <= 0.30:
            raise SystemExit(
                f"{meerdere} van de {meerkeuze} meerkeuzevragen is {deel:.0%}; mikken op 20 à 30 %"
            )
        print(
            f"\n{meerdere} van de {meerkeuze} meerkeuzevragen ({deel:.0%}) hebben meerdere juiste antwoorden."
        )

    # Beelden bij een paar vragen per hoofdstuk (inhoud/beeldvragen/).
    from beeldvragen.koppeling import voeg_beelden_toe
    met_beeld = voeg_beelden_toe("boost-doorstroom/fysica.json", hoofdstukken)
    print(f"{met_beeld} vragen met een beeld")

    DOEL.write_text(
        json.dumps({"hoofdstukken": hoofdstukken}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    totaal = sum(len(h["vragen"]) for h in hoofdstukken)
    print(f"{len(hoofdstukken)} hoofdstukken, {totaal} vragen in {DOEL.name}")


if __name__ == "__main__":
    main()
