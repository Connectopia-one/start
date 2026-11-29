# -*- coding: utf-8 -*-
"""Leerbundel en oefenbundel bij het eigen hoofdstuk van algemene economie in
🌍 Beyond dubbele finaliteit (commerciële organisatie): handelsbelemmeringen
en de argumenten van de overheid.

Vakfiche 2027_algemene_economie_3DU. De andere hoofdstukken van dit vak zijn
een lichtere versie van die van Beyond doorstroom en gebruiken die bundels
(zie maak_economie_beyond.py en lib/leerbundel.ts). Vragen:
../../beyond-dubbele-finaliteit/bron/eco2_handelsbelemmeringen.py.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import bundel
from maak_economie_beyond import grafiek

VAK = "Economie"
DF = "🌍 Beyond dubbele finaliteit — 5de en 6de middelbaar"
tabel = bundel.tabel
SLUG = "handelsbelemmeringen-en-de-argumenten-van-de-overheid-beyond-dubbele-finaliteit"
TITEL = "Handelsbelemmeringen en de argumenten van de overheid"


def invoerrecht():
    return grafiek(
        lijnen=[(1, 9, 8.6, 1.4, "v", "V"), (1, 1, 9, 9, "a", "A"),
                (0, 2, 9, 2, "g", "Pw"), (0, 3, 9, 3, "g", "Pw+t")],
        vlakken=[([(3, 2), (7, 2), (7, 3), (3, 3)], "v", "C"),
                 ([(2, 2), (3, 2), (3, 3)], "a", ""),
                 ([(7, 2), (8, 2), (7, 3)], "a", "")],
        punten=[(2, 2, ""), (8, 2, ""), (3, 3, ""), (7, 3, "")],
    )


BUNDELS = {
    SLUG: dict(
        vak=VAK, niveau=DF, titel=TITEL,
        onder="Waarom een overheid de internationale handel soms afremt, met welke middelen, en wat dat doet met de markt.",
        secties=[
            dict(kop="Protectionisme", blokken=[
                ("p", "Bij <strong>vrijhandel</strong> kopen en verkopen landen zonder hindernissen aan elkaar. "
                      "Soms schermt een overheid haar markt toch af tegen buitenlandse concurrentie. Dat heet <strong>protectionisme</strong>. "
                      "Ze doet dat met <strong>handelsbelemmeringen</strong>."),
            ]),
            dict(kop="Waarom belemmert een overheid de handel?", blokken=[
                ("kader", tabel(["argument", "wat de overheid wil", "voorbeeld"],
                                [["vergeldingsargument", "terugslaan als een ander land de handel belemmert", "het ene land belast staal, het andere antwoordt met een heffing op wijn"],
                                 ["zelfvoorzieningsargument", "niet afhankelijk zijn van het buitenland voor wat je in een crisis nodig hebt", "zelf voedsel, energie, medicijnen of mondmaskers kunnen maken"],
                                 ["tewerkstellingsargument", "banen in het eigen land beschermen", "goedkope ingevoerde kleding beperken om eigen fabrieken open te houden"],
                                 ["duurzaamheidsargument", "milieu en klimaat beschermen", "een CO2-heffing op staal uit landen zonder klimaatbeleid, geen producten van ontbossing"],
                                 ["gezondheidsargument", "de gezondheid van de consument beschermen", "geen rundvlees met groeihormonen, geen speelgoed met giftige verf"]])),
                ("weetje", "Een vergeldingsmaatregel lokt vaak een nieuwe uit. Zo ontstaat een <strong>handelsoorlog</strong>, waarin beide landen minder verkopen."),
            ]),
            dict(kop="Tarifaire en niet-tarifaire belemmeringen", blokken=[
                ("p", "<strong>Tarifaire</strong> belemmeringen werken via de prijs: een heffing of een subsidie. "
                      "<strong>Niet-tarifaire</strong> belemmeringen beperken de hoeveelheid zelf of maken invoeren moeilijker, zonder heffing."),
                ("kader", tabel(["soort", "belemmering", "wat het is"],
                                [["tarifair", "invoerrecht of douanerecht", "een belasting op goederen die het land binnenkomen; levert de overheid inkomsten op"],
                                 ["tarifair", "productsubsidie", "de overheid betaalt een deel van de kosten van de eigen producenten, zodat ze goedkoper kunnen verkopen"],
                                 ["tarifair", "exportsubsidie", "de overheid betaalt een bedrag per uitgevoerd product, zodat het in het buitenland goedkoper wordt"],
                                 ["niet-tarifair", "importquotum", "een maximale hoeveelheid die het land mag binnenkomen"],
                                 ["niet-tarifair", "exportquotum", "een maximale hoeveelheid die het land mag uitvoeren"],
                                 ["niet-tarifair", "administratieve en technische vereisten", "normen, keuringen, certificaten, etiketten en papierwerk"],
                                 ["niet-tarifair", "embargo", "een verbod op handel met een land of in bepaalde goederen, vaak om politieke redenen"]])),
            ]),
            dict(kop="Een invoerrecht in de grafiek", blokken=[
                ("fig", invoerrecht(), "V en A zijn de binnenlandse vraag en het binnenlandse aanbod. Pw is de wereldprijs, Pw + t de prijs met invoerrecht."),
                ("p", "Bij de <strong>wereldprijs Pw</strong> vragen de consumenten veel en bieden de eigen producenten weinig aan. "
                      "Het verschil tussen vraag en binnenlands aanbod is de <strong>invoer</strong>."),
                ("p", "Komt er een <strong>invoerrecht t</strong>, dan stijgt de binnenlandse prijs tot Pw + t. Gevolgen in het <strong>importerende land</strong>:"),
                ("kader", tabel(["wie", "wat er gebeurt"],
                                [["consumenten", "betalen meer en kopen minder: het consumentensurplus daalt"],
                                 ["binnenlandse producenten", "verkopen meer tegen een hogere prijs: het producentensurplus stijgt"],
                                 ["overheid", "ontvangt het invoerrecht: t maal de nieuwe invoer (rechthoek C)"],
                                 ["invoer", "daalt"],
                                 ["samenleving", "verliest: twee driehoekjes (oranje) wint niemand. Dat is het welvaartsverlies"]])),
                ("p", "Rekenvoorbeeld: Qv = 100 − P, Qa = P − 20, wereldprijs 40. Dan is Qv = 60, Qa = 20 en de invoer 40. "
                      "Met een invoerrecht van 10 wordt de prijs 50: Qv = 50, Qa = 30, de invoer 20 en de overheid ontvangt 10 · 20 = 200."),
                ("p", "Een <strong>importquotum</strong> kan de prijs evenveel doen stijgen. Het verschil: de overheid krijgt dan niets. "
                      "Het bedrag van rechthoek C gaat naar wie mag invoeren."),
            ]),
            dict(kop="En in het exporterende land?", blokken=[
                ("p", "Een invoerrecht in het importerende land doet de vraag naar de export dalen. In het <strong>exporterende land</strong> blijft er meer over op de eigen markt: "
                      "de prijs zakt en de producenten verliezen. Een <strong>embargo</strong> laat een hele afzetmarkt wegvallen."),
                ("p", "Een <strong>exportsubsidie</strong> werkt andersom: uitvoeren levert meer op, de export stijgt, en op de eigen markt wordt het product schaarser en duurder. "
                      "Een <strong>exportquotum</strong> houdt meer op de eigen markt, zodat de binnenlandse prijs daalt."),
            ]),
            dict(kop="Protectionisme afbouwen", blokken=[
                ("p", "Landen bouwen handelsbelemmeringen af in <strong>samenwerkingsverbanden</strong>: een vrijhandelszone, een douane-unie, een gemeenschappelijke markt, een economische unie en een monetaire unie. "
                      "Wereldwijd onderhandelt de <strong>Wereldhandelsorganisatie (WTO)</strong> over lagere invoerrechten en beslecht ze handelsconflicten."),
            ]),
        ],
        onthoud=[
            "Vijf argumenten: vergelding, zelfvoorziening, tewerkstelling, duurzaamheid, gezondheid.",
            "Tarifair = via de prijs (invoerrecht, product- en exportsubsidie). Niet-tarifair = quota, vereisten, embargo.",
            "Invoerrecht: prijs omhoog, eigen aanbod omhoog, vraag en invoer omlaag.",
            "Consumenten verliezen meer dan producenten en overheid winnen: welvaartsverlies.",
            "Quotum: zelfde prijsstijging, maar geen inkomsten voor de overheid.",
            "Samenwerkingsverbanden en de WTO bouwen protectionisme af.",
        ],
    ),
}

OEFENBUNDELS = {
    "oefenbundel-" + SLUG: dict(
        vak=VAK, niveau=DF, titel=TITEL,
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.",
        hoe=["Schrijf met potlood, dan kan je gerust iets uitgommen en opnieuw proberen.",
             "Teken bij een grafiekvraag eerst de wereldprijs en dan de prijs met invoerrecht.",
             "Het antwoordblad zit achteraan. Scheur het eraf voor je begint."],
        reeksen=[
            dict(kop="Welk argument?", opdracht="Vergelding, zelfvoorziening, tewerkstelling, duurzaamheid of gezondheid?",
                 oefeningen=[
                     ("rij", [("'Als zij onze kaas belasten, belasten wij hun whisky.'", "vergelding"),
                              ("'We moeten zelf genoeg graan kunnen telen als de grenzen dichtgaan.'", "zelfvoorziening"),
                              ("'Goedkoop ingevoerd staal kost banen in onze fabrieken.'", "tewerkstelling"),
                              ("'Geen soja die op gekapt regenwoud gekweekt is.'", "duurzaamheid"),
                              ("'Geen kip die in chloor gewassen is.'", "gezondheid")], "Vul in.", "170px"),
                 ]),
            dict(kop="Tarifair of niet-tarifair?", opdracht="Vul in.",
                 oefeningen=[
                     ("rij", [("een douanerecht van 12 % op schoenen", "tarifair"), ("een maximum van 5 000 ton ingevoerde suiker", "niet-tarifair"),
                              ("een subsidie per uitgevoerde ton graan", "tarifair"), ("een verbod op wapenhandel met een land", "niet-tarifair"),
                              ("verplichte certificaten voor ingevoerd speelgoed", "niet-tarifair")], "Vul in.", "170px"),
                 ]),
            dict(kop="Rekenen met een invoerrecht", opdracht="Qv = 100 − P en Qa = P − 20. De wereldprijs is 40.",
                 oefeningen=[
                     ("open", "Hoeveel bedragen de vraag, het binnenlandse aanbod en de invoer bij de wereldprijs?", "Qv = 60, Qa = 20, invoer = 40.", 2),
                     ("open", "De overheid heft een invoerrecht van 10. Bereken de nieuwe vraag, het nieuwe aanbod en de invoer.", "Prijs 50: Qv = 50, Qa = 30, invoer = 20.", 2),
                     ("open", "Hoeveel ontvangt de overheid? En hoe groot is het welvaartsverlies?", "10 · 20 = 200. Welvaartsverlies: twee driehoekjes van 10 · 10 / 2 = 50, samen 100.", 2),
                 ]),
            dict(kop="Juist of fout?", opdracht="Kruis aan.",
                 oefeningen=[
                     ("waar", "Een invoerrecht doet het binnenlandse aanbod stijgen.", True),
                     ("waar", "Een importquotum levert de overheid inkomsten op.", False),
                     ("waar", "Een exportsubsidie maakt producten goedkoper in het buitenland.", True),
                     ("waar", "Een embargo is een belasting op ingevoerde goederen.", False),
                 ]),
            dict(kop="Leg uit", opdracht="Antwoord in twee of drie zinnen.",
                 oefeningen=[
                     ("open", "Waarom kan een invoerrecht op Chinees staal banen kosten in een Belgische autofabriek?", "Staal wordt duurder voor de autofabriek, dus haar auto's worden duurder. En China kan terugslaan met heffingen op Belgische producten.", 3),
                 ]),
        ],
    ),
}
