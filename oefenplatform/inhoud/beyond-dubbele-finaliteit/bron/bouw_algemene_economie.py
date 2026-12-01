# -*- coding: utf-8 -*-
"""Algemene economie in 🌍 Beyond dubbele finaliteit (commerciële organisatie).

    python3 bron/bouw_algemene_economie.py

Vakfiche 2027_algemene_economie_3DU. Examen 120 minuten, digitaal, geen
giscorrectie. Gewichten: de economie als systeem 17,5 %, productmarkt 40 %,
conjunctuur 15 %, internationale handel 17,5 %, onderzoekscompetenties 10 %.

De leerstof is grotendeels dezelfde als bij Beyond doorstroom (bestanden
beyond/bron/eco3_*.py), maar lichter: de arbeidsmarkt, geld en beleggen,
inkomensongelijkheid, het inkomensevenwicht, inkomenselasticiteit,
speltheorie, de betalingsbalans, het begrotings- en conjunctuurbeleid,
de outputkloof, de ruilvergelijking van Fisher, stagflatie en de
verplaatsing van productie (offshoring ...) horen er niet bij. Die vragen
vallen hier weg. Nieuw zijn de handelsbelemmeringen
(eco2_handelsbelemmeringen.py) en enkele extra vragen (eco2_extra.py).

Schrijft drie bestanden:
    beyond-dubbele-finaliteit/economie.json        de gewone hoofdstukken
    pittig/beyond-df-economie-pittig.json          de pittige hoofdstukken
    uitdaging/beyond-df-economie-uitdaging.json    de uitdaging
"""
import copy
import importlib
import json
import pathlib
import sys

HIER = pathlib.Path(__file__).parent
INHOUD = HIER.parents[1]
DO = INHOUD / "beyond" / "bron"
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(DO))
sys.path.insert(0, str(INHOUD))

import bouw_economie as do  # noqa: E402  (de controles van Beyond doorstroom)
import eco2_extra as x  # noqa: E402
import eco2_pittig_aanvulling as aanvulling  # noqa: E402
import eco2_handelsbelemmeringen as hb  # noqa: E402

NIVEAU = "beyond-dubbele-finaliteit"


def zonder(lijst, weg):
    return [copy.deepcopy(v) for i, v in enumerate(lijst) if i not in set(weg)]


def mod(naam):
    return importlib.import_module(naam)


# (titel bij dubbele finaliteit, titel bij doorstroom of None, [delen])
# Elk deel is een lijst vragen. Eén deel = één hoofdstuk zonder "deel".
def themas():
    k, du, bbp, vr, aa = (mod(n) for n in ("eco3_kringloop", "eco3_duurzaam", "eco3_bbp", "eco3_vraag", "eco3_aanbod"))
    su, mo, ol, ig, mf = (mod(n) for n in ("eco3_surplus", "eco3_monopolie", "eco3_oligopolie", "eco3_ingrijpen", "eco3_marktfalen"))
    co, inf, ha, wi, on = (mod(n) for n in ("eco3_conjunctuur", "eco3_inflatie", "eco3_handel", "eco3_wissel", "eco3_onderzoek"))
    return [
        ("De economische kringloop en de macro-economische identiteiten", None, [k.DEEL1, k.DEEL2]),
        ("Alternatieve economische modellen, MVO en de SDG's", None, [du.DEEL1, du.DEEL2]),
        ("Het bbp, economische groei en welvaartsindicatoren", None,
         [bbp.DEEL1 + x.BBP_DEEL1, zonder(bbp.DEEL2, [5, 6, 7]) + x.BBP_DEEL2]),
        ("De vraagcurve en de prijselasticiteit van de vraag", None, [vr.DEEL1, vr.DEEL2]),
        ("De aanbodcurve en de elasticiteit van het aanbod",
         "Inkomenselasticiteit, de aanbodcurve en de elasticiteit van het aanbod",
         [zonder(aa.DEEL1, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 17, 18, 19]) + x.AANBOD, aa.DEEL2]),
        ("Consumenten- en producentensurplus en het welvaartsoptimum", None, [su.DEEL1, su.DEEL2]),
        ("Marktvormen en het monopolie", None, [mo.DEEL1, mo.DEEL2]),
        ("Monopolistische concurrentie en oligopolie",
         "Monopolistische concurrentie, oligopolie en speltheorie",
         [ol.DEEL1 + zonder(ol.DEEL2, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 15, 16, 19])]),
        ("Prijsregulering, quota, belastingen en subsidies", None, [ig.DEEL1, ig.DEEL2]),
        ("Marktmacht, marktfalen, externe effecten en publieke goederen", None, [mf.DEEL1, mf.DEEL2]),
        ("De conjunctuur en conjunctuurindicatoren",
         "De conjunctuur, conjunctuurindicatoren en de begroting",
         [zonder(co.DEEL1, [1, 2, 3, 4, 17, 19]) + zonder(co.DEEL2, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 13, 18, 19])]),
        ("Inflatie, deflatie en prijsstabiliteit", None,
         [zonder(inf.DEEL1, [1, 17]) + x.INFLATIE_DEEL1, zonder(inf.DEEL2, [0, 1, 2, 14, 17]) + x.INFLATIE_DEEL2]),
        ("Internationale handel en samenwerkingsverbanden", None,
         [zonder(ha.DEEL1, [14, 15, 16, 17]) + x.HANDEL_DEEL1, zonder(ha.DEEL2, [8, 9, 10]) + x.HANDEL_DEEL2]),
        ("Handelsbelemmeringen en de argumenten van de overheid", "nieuw", [hb.DEEL1, hb.DEEL2]),
        ("De wisselkoers en de wisselmarkt", "De wisselmarkt en de betalingsbalans",
         [wi.DEEL1 + zonder(wi.DEEL2, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 18, 19])]),
        ("Economisch onderzoek: onderzoeksvraag, methode en besluit", None,
         [on.DEEL1 + x.ONDERZOEK_DEEL1, on.DEEL2 + x.ONDERZOEK_DEEL2]),
    ]


# Pittig: welke vragen van het pittige hoofdstuk van doorstroom wegvallen.
PITTIG_WEG = {
    "Het bbp, economische groei en welvaartsindicatoren": [15, 17],
    "Inkomenselasticiteit, de aanbodcurve en de elasticiteit van het aanbod": [15, 16, 17, 18, 19, 20, 21],
    "Monopolistische concurrentie, oligopolie en speltheorie": [0, 1, 2, 3, 4, 13, 14, 15, 16, 24, 25, 26],
    "Internationale handel en samenwerkingsverbanden": [6, 16, 17, 24, 25],
    "De wisselmarkt en de betalingsbalans": [11, 12, 13, 14, 15, 23, 24, 26],
    "De conjunctuur, conjunctuurindicatoren en de begroting": [8, 14, 15, 16, 19, 20, 21, 22],
    "Inflatie, deflatie en prijsstabiliteit": [5, 9, 19, 25],
}

# Uitdaging: vragen over leerstof die niet bij dubbele finaliteit hoort.
UITDAGING_WEG = [17, 23, 24, 25, 26, 27, 28, 30, 32, 38]


def schrijf(pad, hoofdstukken):
    pad.write_text(json.dumps({"hoofdstukken": hoofdstukken}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    gewoon, pittig = [], []
    do_pittig = {h["titel"].removesuffix(" — pittig"): h for h in
                 json.loads((INHOUD / "pittig/beyond-economie-pittig.json").read_text())["hoofdstukken"]}
    gezien = {}
    for titel, oud, delen in themas():
        for n, vragen in enumerate(delen, 1):
            naam = f"{titel} — deel {n}" if len(delen) > 1 else titel
            if not 16 <= len(vragen) <= 24:
                raise SystemExit(f"{naam} heeft {len(vragen)} vragen")
            for i, v in enumerate(vragen, 1):
                do.controleer(naam, i, v)
                tekst = " ".join(v["vraag"].lower().split())
                if tekst in gezien:
                    raise SystemExit(f"Dubbele vraag in {gezien[tekst]} en {naam}: {v['vraag']}")
                gezien[tekst] = naam
            for m in do.gokpatronen(naam, vragen):
                raise SystemExit(m)
            gewoon.append({"titel": naam, "niveau": NIVEAU, "gratis": False, "vragen": copy.deepcopy(vragen)})
        # pittig
        if oud == "nieuw":
            pv = copy.deepcopy(x.PITTIG)
        else:
            bron = do_pittig[oud or titel]
            pv = zonder(bron["vragen"], PITTIG_WEG.get(oud or titel, []))
        # Kim, 1 december 2026: elk pittig hoofdstuk krijgt 30 vragen. Wat er
        # bij het overnemen wegviel, vult eco2_pittig_aanvulling.py aan.
        pv += copy.deepcopy(aanvulling.AANVULLING.get(titel, []))
        pittig.append({"titel": f"{titel} — pittig", "niveau": NIVEAU, "gratis": False, "vragen": pv})
    for m in do.evenwicht_waar(gewoon):
        raise SystemExit(m)
    gewoon[0]["gratis"] = True

    uit = json.loads((INHOUD / "uitdaging/beyond-economie-uitdaging.json").read_text())["hoofdstukken"][0]
    uv = zonder(uit["vragen"], UITDAGING_WEG) + copy.deepcopy(x.UITDAGING)
    uitdaging = [{"titel": uit["titel"], "niveau": NIVEAU, "gratis": False, "vragen": uv}]

    schrijf(HIER.parent / "economie.json", gewoon)
    schrijf(INHOUD / "pittig/beyond-df-economie-pittig.json", pittig)
    schrijf(INHOUD / "uitdaging/beyond-df-economie-uitdaging.json", uitdaging)
    tel = lambda hs: sum(sum(len(v["vragen"]) if "casus" in v else 1 for v in h["vragen"]) for h in hs)
    for h in gewoon:
        print(f"  {len(h['vragen']):2}  {h['titel']}")
    for h in pittig:
        print(f"  {tel([h]):2}  {h['titel']}")
    print(f"{len(gewoon)} gewone hoofdstukken, {tel(gewoon)} vragen; {len(pittig)} pittige, {tel(pittig)} vragen; uitdaging {tel(uitdaging)}")


if __name__ == "__main__":
    main()
