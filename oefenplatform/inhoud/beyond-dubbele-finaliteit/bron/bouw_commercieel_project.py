# -*- coding: utf-8 -*-
"""Commercieel project in 🌍 Beyond dubbele finaliteit (commerciële
organisatie).

    python3 bron/bouw_commercieel_project.py

Vakfiche 2027_commercieel_project_3DU. Examen 180 minuten in een
gesimuleerde kantooromgeving met Odoo Enterprise en Microsoft Office. Het
ERP-pakket Odoo telt voor 60 %, documenten en data verwerken voor 40 %.

Op het platform oefen je de kennis achter die opdrachten. Het werken in
Odoo zelf oefen je in een gratis proefversie (zie inhoud/vaknoten.ts).

De hoofdstukken over Word, Excel en PowerPoint uit samenleving en economie
(Beyond doorstroom) komen ook hier, met hun pittige vragen. Daarbovenop twee
hoofdstukken voor wat deze vakfiche meer vraagt (cp_office.py).

Schrijft:
    beyond-dubbele-finaliteit/commercieel-project.json
    pittig/beyond-df-commercieel-project-pittig.json
    uitdaging/beyond-df-commercieel-project-uitdaging.json
"""
import copy
import json
import pathlib
import sys

HIER = pathlib.Path(__file__).resolve().parent
INHOUD = HIER.parents[1]
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(INHOUD / "beyond" / "bron"))

import bouw_economie as do  # noqa: E402  (de controles)
import cp_crm as crm  # noqa: E402
import cp_erp as erp  # noqa: E402
import cp_office as off  # noqa: E402
import cp_tevreden as kt  # noqa: E402
import cp_pittig as pt  # noqa: E402

NIVEAU = "beyond-dubbele-finaliteit"
NAAM = "commercieel-project"


def se(titel):
    """De twee delen en het pittige hoofdstuk van samenleving en economie."""
    gewoon = json.loads((INHOUD / "beyond/samenleving-en-economie.json").read_text())["hoofdstukken"]
    pittig = json.loads((INHOUD / "pittig/beyond-samenleving-en-economie-pittig.json").read_text())["hoofdstukken"]
    delen = [h["vragen"] for h in gewoon if h["titel"].startswith(titel + " — deel")]
    pv = [h["vragen"] for h in pittig if h["titel"] == f"{titel} — pittig"]
    assert len(delen) == 2 and len(pv) == 1, titel
    return delen, pv[0]


def themas():
    word, word_p = se("Tekstverwerking met Word")
    excel, excel_p = se("Het rekenblad Excel")
    ppt, ppt_p = se("Presenteren met PowerPoint")
    return [
        (erp.ERP_TITEL, [erp.ERP1, erp.ERP2], pt.ERP),
        (erp.DOC_TITEL, [erp.DOC1, erp.DOC2], pt.DOC),
        (crm.CRM_TITEL, [crm.CRM1, crm.CRM2], pt.CRM),
        (crm.DEB_TITEL, [crm.DEB1, crm.DEB2], pt.DEB),
        (kt.KT_TITEL, [kt.KT1, kt.KT2], pt.KT),
        ("Tekstverwerking met Word", word, word_p),
        (off.WORD_TITEL, [off.WORD1, off.WORD2], pt.WORD),
        ("Het rekenblad Excel", excel, excel_p),
        (off.EXCEL_TITEL, [off.EXCEL1, off.EXCEL2], pt.EXCEL),
        ("Presenteren met PowerPoint", ppt, ppt_p),
    ]


def schrijf(pad, hoofdstukken):
    pad.write_text(json.dumps({"hoofdstukken": hoofdstukken}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def tel(hs):
    return sum(sum(len(v["vragen"]) if "casus" in v else 1 for v in h["vragen"]) for h in hs)


def main():
    gewoon, pittig, gezien = [], [], {}
    for titel, delen, pv in themas():
        for n, vragen in enumerate(delen, 1):
            naam = f"{titel} — deel {n}"
            if not 15 <= len(vragen) <= 24:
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
        if pv:
            pittig.append({"titel": f"{titel} — pittig", "niveau": NIVEAU, "gratis": False, "vragen": copy.deepcopy(pv)})
    for m in do.evenwicht_waar(gewoon):
        raise SystemExit(m)
    gewoon[0]["gratis"] = True
    uitdaging = [{"titel": pt.UITDAGING_TITEL, "niveau": NIVEAU, "gratis": False, "vragen": copy.deepcopy(pt.UITDAGING)}]

    schrijf(HIER.parent / f"{NAAM}.json", gewoon)
    schrijf(INHOUD / f"pittig/beyond-df-{NAAM}-pittig.json", pittig)
    schrijf(INHOUD / f"uitdaging/beyond-df-{NAAM}-uitdaging.json", uitdaging)
    for h in gewoon:
        print(f"  {len(h['vragen']):2}  {h['titel']}")
    for h in pittig:
        print(f"  {tel([h]):2}  {h['titel']}")
    print(f"{len(gewoon)} gewone hoofdstukken, {tel(gewoon)} vragen; {len(pittig)} pittige, {tel(pittig)} vragen; uitdaging {tel(uitdaging)}")


if __name__ == "__main__":
    main()
