# -*- coding: utf-8 -*-
"""Bedrijfseconomie en boekhouden in 🌍 Beyond dubbele finaliteit
(commerciële organisatie).

    python3 bron/bouw_bedrijfseconomie_en_boekhouden.py

Vakfiche 2027_bedrijfseconomieenboekhouden_3DU. Examen 120 minuten,
digitaal, geen giscorrectie, MAR en formularium erbij. Fiscaliteit en
boekhouden 50 %, strategische planning 35 %, financieel beleid 15 %.

Een groot deel van de leerstof staat ook in bedrijfswetenschappen en recht
van Beyond doorstroom (beyond/bron/bwr_*.py). Die hoofdstukken komen
hierheen, zonder wat niet in deze vakfiche staat: de lonen, de
voorzieningen, het nettobedrijfskapitaal en het permanent vermogen, de
kerncijfers buiten current ratio, quick ratio, solvabiliteit en de
rendabiliteit van het eigen vermogen, het ondernemingsplan, financiering en
investeringsprojecten, recht, logistiek, HRM en databanken. Het hoofdstuk
over de bedrijfsstrategie komt uit bedrijfseconomie (beyond/bron/be_strategie.py).
Nieuw: dubieuze debiteuren en vier marketinghoofdstukken (bebk_*.py).

Schrijft:
    beyond-dubbele-finaliteit/bedrijfseconomie-en-boekhouden.json
    pittig/beyond-df-bedrijfseconomie-en-boekhouden-pittig.json
    uitdaging/beyond-df-bedrijfseconomie-en-boekhouden-uitdaging.json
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

import bouw_economie as do  # noqa: E402  (de controles)
import bebk_extra as x  # noqa: E402
import bebk_klant as kl  # noqa: E402
import bebk_mix as mx  # noqa: E402
import be_strategie as be  # noqa: E402
import bebk_pittig_aanvulling as aanvulling  # noqa: E402

NIVEAU = "beyond-dubbele-finaliteit"
NAAM = "bedrijfseconomie-en-boekhouden"


def zonder(lijst, weg):
    return [copy.deepcopy(v) for i, v in enumerate(lijst) if i not in set(weg)]


def met(lijst, houd):
    return [copy.deepcopy(lijst[i]) for i in houd]


def dubbel(lijst, andere):
    """De nummers van vragen die letterlijk ook in een ander hoofdstuk staan."""
    tekst = lambda v: " ".join(v["vraag"].lower().split())
    al = {tekst(v) for v in andere}
    return [i for i, v in enumerate(lijst) if tekst(v) in al]


def herverdeel(vragen):
    """Twee delen die even groot zijn."""
    helft = (len(vragen) + 1) // 2
    return [vragen[:helft], vragen[helft:]]


def mod(naam):
    return importlib.import_module(naam)


def themas():
    """(titel, titel bij doorstroom of None, [delen], pittig: None = overnemen,
    ("weg", [...]) of ("houd", [...]) of een lijst nieuwe vragen, extra pittig)"""
    vo, pb, vb, aa, ve = (mod(n) for n in ("bwr_vormen", "bwr_personenbelasting", "bwr_venb", "bwr_aankopen", "bwr_verkopen"))
    lo, inv, ba, li, so = (mod(n) for n in ("bwr_lonen", "bwr_inventaris", "bwr_balans", "bwr_liquiditeit", "bwr_solvabiliteit"))
    st, bmc, ma, ko = (mod(n) for n in ("bwr_strategie", "bwr_bmc", "bwr_marketing", "bwr_kostprijs"))
    return [
        # Fiscaliteit en boekhouden
        ("Ondernemingsvormen vergelijken", None, [vo.DEEL1, vo.DEEL2], None, []),
        ("De personenbelasting", None, [pb.DEEL1, pb.DEEL2], None, []),
        ("De vennootschapsbelasting en de voorafbetalingen", None, [vb.DEEL1, vb.DEEL2], None, []),
        ("Aankopen boeken: facturen, kortingen, kosten en btw", None, [aa.DEEL1, aa.DEEL2], None, []),
        ("Verkopen, betalingen en geldbewegingen boeken", None, [ve.DEEL1, ve.DEEL2], None, []),
        ("Investeringen, leningen en btw boeken", "Investeringen, leningen, lonen en btw boeken",
         [met(lo.DEEL1, [0, 1, 2, 3, 4, 14, 15, 16, 17, 19]) + met(lo.DEEL2, [7, 8, 9, 10, 15, 16, 18, 19]) + x.LENING_EXTRA],
         ("houd", [8, 9, 10, 11, 12, 13, 15, 16, 23, 26, 27]), []),
        ("Eindejaarsverrichtingen en de saldibalans", None,
         [zonder(inv.DEEL1, [8, 9]) + x.DUBIEUS1, zonder(inv.DEEL2, [16]) + x.DUBIEUS2],
         ("weg", [11, 12, 14, 18, 24]), x.DUBIEUS_PITTIG),
        # Strategische planning
        ("SWOT, stakeholders, missie en visie", "SWOT, stakeholders en het ondernemingsplan",
         herverdeel(zonder(st.DEEL1, [13, 14, 15] + dubbel(st.DEEL1, be.DEEL1)) + zonder(st.DEEL2, [10, 11, 14] + dubbel(st.DEEL2, be.DEEL1)) + x.STRATEGIE_EXTRA),
         ("weg", [10, 12, 13, 19, 22, 27]), []),
        (be.TITEL, "eigen", [be.DEEL1], [], []),
        ("Het Business Model Canvas en de BCG-matrix", None, [bmc.DEEL1, bmc.DEEL2], None, []),
        ("Marketingstrategie en de marketingmix", None, [ma.DEEL1, ma.DEEL2], None, []),
        (kl.MARKT_TITEL, "nieuw", [kl.MARKT1, kl.MARKT2], kl.MARKT_PITTIG, []),
        (kl.VERKOOP_TITEL, "nieuw", [kl.VERKOOP1, kl.VERKOOP2], kl.VERKOOP_PITTIG, []),
        (mx.PRIJS_TITEL, "nieuw", [mx.PRIJS1, mx.PRIJS2], mx.PRIJS_PITTIG, []),
        (mx.PROMO_TITEL, "nieuw", [mx.PROMO1, mx.PROMO2], mx.PROMO_PITTIG, []),
        # Financieel beleid
        ("De balans voor financiële analyse", None,
         [zonder(ba.DEEL1, [2, 11, 12, 13, 14]), zonder(ba.DEEL2, [0, 7, 10, 11, 17])],
         ("houd", [1, 4, 8, 10, 11, 12, 16, 17, 20, 21, 24]), []),
        ("Kerncijfers: liquiditeit", None,
         [met(li.DEEL1, [0, 1, 2, 3, 4, 5, 6, 19]) + met(li.DEEL2, [0, 2, 3, 9, 11, 13, 14, 18]) + x.LIQ_EXTRA],
         ("houd", [4, 9, 10, 11, 12, 13, 22, 26]), x.KERN_PITTIG_LIQ),
        ("Kerncijfers: solvabiliteit en rendabiliteit", None,
         [met(so.DEEL1, [0, 1, 2, 7, 8, 11, 12, 19]) + met(so.DEEL2, [0, 2, 3, 8, 9, 10, 12]) + x.SOLV_EXTRA],
         ("houd", [7, 9, 20, 21, 23]), x.KERN_PITTIG_SOLV),
        ("Kostprijsberekening en break-even", None, [ko.DEEL1, ko.DEEL2], None, []),
    ]


UITDAGING_WEG = [17, 20, 21, 26, 27, 28, 31, 32, 35, 36, 39]


def schrijf(pad, hoofdstukken):
    pad.write_text(json.dumps({"hoofdstukken": hoofdstukken}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def tel(hs):
    return sum(sum(len(v["vragen"]) if "casus" in v else 1 for v in h["vragen"]) for h in hs)


def main():
    bwr_pittig = {h["titel"].removesuffix(" — pittig"): h for h in
                  json.loads((INHOUD / "pittig/beyond-bedrijfswetenschappen-pittig.json").read_text())["hoofdstukken"]}
    gewoon, pittig, gezien = [], [], {}
    for titel, oud, delen, pk, pextra in themas():
        for n, vragen in enumerate(delen, 1):
            naam = f"{titel} — deel {n}" if len(delen) > 1 else titel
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
        if isinstance(pk, list):
            pv = copy.deepcopy(pk)
        else:
            bron = bwr_pittig[oud if oud not in (None, "nieuw", "eigen") else titel]["vragen"]
            if pk is None:
                pv = copy.deepcopy(bron)
            elif pk[0] == "weg":
                pv = zonder(bron, pk[1])
            else:
                pv = met(bron, pk[1])
        pv += copy.deepcopy(pextra)
        # Kim, 1 december 2026: elk pittig hoofdstuk krijgt 30 vragen. Wat er
        # te weinig was, vult bebk_pittig_aanvulling.py aan.
        pv += copy.deepcopy(aanvulling.AANVULLING.get(titel, []))
        if pv:
            pittig.append({"titel": f"{titel} — pittig", "niveau": NIVEAU, "gratis": False, "vragen": pv})
    for m in do.evenwicht_waar(gewoon):
        raise SystemExit(m)
    gewoon[0]["gratis"] = True

    uit = json.loads((INHOUD / "uitdaging/beyond-bwr-uitdaging.json").read_text())["hoofdstukken"][0]
    uitdaging = [{"titel": uit["titel"], "niveau": NIVEAU, "gratis": False, "vragen": zonder(uit["vragen"], UITDAGING_WEG)}]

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
