# -*- coding: utf-8 -*-
"""Zet de themabestanden `fr_*.py` samen in ../frans.json.

    python3 bron/bouw_frans.py

🌍 Beyond, derde graad. Er zijn voor Frans twee vakfiches, Frans 1 en Frans 2,
en ze gelden allebei voor dezelfde vier doorstroomrichtingen: humane
wetenschappen, Latijn-wiskunde (met extra wetenschappen),
wiskunde-wetenschappen en economie-wiskunde. Dat staat bovenaan op de fiches
zelf. Het ERK-niveau is B1+, een stap hoger dan de B1 van Boost.

Eén vak voor twee fiches, net als bij Boost. Frans 1 is een digitaal examen van
120 minuten, half lezen en half luisteren. Frans 2 bestaat uit een
spreekopdracht die je thuis opneemt, twee schrijfopdrachten op het digitale
examen en een gesprek van tien minuten; schrijven en schriftelijke interactie
wegen daar elk 29 %, literatuurbeleving 4 %. De woordvelden en de
grammaticalijst achter allebei de examens zijn zo goed als dezelfde.

**Wat hier níét in zit:** luisteren, spreken en het gesprek. Die vragen geluid
en een gesprekspartner, en dat kan een platform met tekstvragen niet nabootsen.
Wat hier wél staat — lezen, schrijven, schriftelijke interactie,
literatuurbeleving, en de woordenschat en grammatica die je daarbij nodig hebt
— draagt allebei de examens.

Elke leesvraag staat op een echt Frans tekstje. Een vraag over lezen zonder
tekst is geen leesvraag.

Werkt zoals de andere bouwscripts: elk thema is een bestand met een lijst DEEL1
en een lijst DEEL2 van twintig vragen, en wordt hier twee hoofdstukken,
"<thema> — deel 1" en "<thema> — deel 2".
"""
import importlib
import json
import pathlib
import re
import sys

HIER = pathlib.Path(__file__).parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER.parents[1]))

from notatie import sluitend, zichtbaar  # noqa: E402  (pad moet eerst klaarstaan)
DOEL = HIER.parent / "frans.json"

# De volgorde loopt van de vaardigheden naar het materiaal: eerst lezen en
# schrijven, dan de cultuur en de literatuur die de fiches uitdrukkelijk
# vragen, dan de woordvelden, en ten slotte de grammatica, in de volgorde van
# de lijst zelf.
THEMAS = [
    ("fr_lezen", "Een Franse tekst analyseren"),
    ("fr_tekstsoorten", "Tekstsoorten en de bedoeling van een tekst"),
    ("fr_cultuur", "De Franstalige wereld: omgangsvormen en gewoontes"),
    ("fr_literatuur", "Literaire teksten en literatuurbeleving"),
    ("fr_schrijven", "Schrijven en schriftelijke interactie"),
    ("fr_dagelijks", "Woordvelden: de mens, gezondheid, eten en wonen"),
    ("fr_samenleving", "Woordvelden: school, werk, reizen en de samenleving"),
    ("fr_naamwoorden", "Naamwoorden, lidwoorden en determinanten"),
    ("fr_voornaamwoorden", "Voornaamwoorden: COD, COI, y en en"),
    ("fr_adjectieven", "Bijvoeglijke naamwoorden, bijwoorden en de trappen"),
    ("fr_verleden", "De verleden tijden en de accord van het deelwoord"),
    ("fr_wijzen", "Futur, conditionnel, subjonctif en de gérondif"),
    ("fr_zinsbouw", "Zinsbouw, indirecte rede en de passieve zin"),
    ("fr_stijlfiguren", "Literaire teksten analyseren: genres, stijlfiguren en vertelperspectief"),
    # 28 november 2026, na de enquête van een tester die Frans geeft: meer
    # grammatica en meer leesopdrachten. Achteraan, zodat de hoofdstukken die al
    # in de databank staan hun plaats houden.
    ("fr_grammatica", "Grammatica toepassen: zinnen aanvullen en verbeteren"),
    ("fr_leesteksten", "Begrijpend lezen: langere Franse teksten"),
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
        hoofdstuk = {"titel": titel, "niveau": "beyond-doorstroom", "gratis": False}
        if hasattr(mod, f"TEKST{nummer}"):
            hoofdstuk.update(leestekst_van(titel, getattr(mod, f"TEKST{nummer}"),
                                           getattr(mod, f"WOORDEN{nummer}")))
        hoofdstuk["vragen"] = vragen
        uit.append(hoofdstuk)
    return uit


def leestekst_van(titel: str, bron: str, woorden: list) -> dict:
    """Een lange tekst die bovenaan het hoofdstuk blijft staan, zoals bij
    begrijpend lezen in Start en Spark. Woorden tussen sterretjes moeten in de
    woordenlijst staan, en omgekeerd. Een alinea wordt één regel."""
    stukken = [re.sub(r"\s+", " ", s).strip() for s in re.split(r"\n\s*\n", bron)]
    tekst = "\n\n".join(s for s in stukken if s)
    gemarkeerd = {w.lower() for w in re.findall(r"\*([^*\n]+)\*", tekst)}
    lijst = {w.lower() for w, _ in woorden}
    if gemarkeerd != lijst:
        raise SystemExit(f"{titel}: sterretjes en woordenlijst verschillen: {gemarkeerd ^ lijst}")
    return {
        "leestekst": tekst.replace("*", ""),
        "woordenlijst": [{"woord": w, "uitleg": u} for w, u in woorden],
    }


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

    DOEL.write_text(
        json.dumps({"hoofdstukken": hoofdstukken}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    totaal = sum(len(h["vragen"]) for h in hoofdstukken)
    print(f"{len(hoofdstukken)} hoofdstukken, {totaal} vragen in {DOEL.name}")


if __name__ == "__main__":
    main()
