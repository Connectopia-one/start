# -*- coding: utf-8 -*-
"""Leerbundel en oefenbundel bij het eigen hoofdstuk van bedrijfseconomie
(🌍 Beyond doorstroom, economie-wiskunde): het belang van een
bedrijfsstrategie en actuele ontwikkelingen.

Vakfiche 2027_bedrijfseconomie_3DO. Alle andere hoofdstukken van
bedrijfseconomie zijn dezelfde als bij bedrijfswetenschappen en recht (zelfde
leerdoelen) en gebruiken ook die bundels; zie
maak_bedrijfswetenschappen_en_recht_beyond.py. Vragen:
../../beyond/bron/be_strategie.py.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import bundel

VAK = "Bedrijfseconomie"
BEYOND = "🌍 Beyond doorstroom — 5de en 6de middelbaar"
tabel = bundel.tabel
SLUG = "het-belang-van-een-bedrijfsstrategie-en-actuele-ontwikkelingen-beyond-doorstroom"

BUNDELS = {
    SLUG: dict(
        vak=VAK, niveau=BEYOND,
        titel="Het belang van een bedrijfsstrategie en actuele ontwikkelingen",
        onder="Waarom een onderneming een strategie nodig heeft, en hoe wat er in de wereld gebeurt haar beslissingen verandert.",
        secties=[
            dict(kop="Missie, visie en strategie", blokken=[
                ("kader", tabel(["begrip", "betekenis", "voorbeeld"],
                                [["missie", "waarom de onderneming bestaat en wat ze doet; blijft lang hetzelfde", "'Wij bakken elke dag vers brood met lokale granen.'"],
                                 ["visie", "waar ze in de toekomst wil staan: een toekomstbeeld, niet hoe ze er vandaag voor staat", "'In 2030 zijn wij de meest duurzame bakkerij van de streek.'"],
                                 ["strategie", "het plan om van de missie naar de visie te gaan", "doelen en acties, die wel elk jaar kunnen veranderen"]])),
            ]),
            dict(kop="Waarom een strategie belangrijk is", blokken=[
                ("p", "Een strategie geeft <strong>richting</strong>. Iedereen in de onderneming werkt dan naar hetzelfde doel, en geld, tijd en mensen gaan naar de keuzes die er het meest toe doen. "
                      "Zonder strategie neemt elke afdeling losse beslissingen, die elkaar soms tegenwerken."),
                ("p", "De strategie hangt af van de <strong>doelgroep</strong>, de <strong>concurrentie</strong>, de <strong>producten</strong>, de <strong>middelen</strong> van de onderneming en de <strong>omgeving</strong>. "
                      "Omdat de omgeving verandert, stuurt een onderneming haar doelen en acties geregeld bij. De missie blijft meestal wel hetzelfde."),
            ]),
            dict(kop="Actuele ontwikkelingen", blokken=[
                ("p", "Een <strong>actuele ontwikkeling</strong> is een verandering in de omgeving die nu speelt. De onderneming kan ze niet zelf tegenhouden, maar wel beslissen hoe ze erop reageert. "
                      "Wat voor de ene onderneming een kans is, kan voor de andere een bedreiging zijn. Ook kleine ondernemingen merken die veranderingen."),
                ("kader", tabel(["soort", "voorbeeld", "mogelijke beslissing"],
                                [["economisch", "de energieprijzen stijgen sterk", "investeren in zuinigere ovens of zonnepanelen"],
                                 ["economisch", "de rente op leningen stijgt", "een grote investering met geleend geld uitstellen of herbekijken"],
                                 ["wettelijk", "een strengere wet op plastic verpakkingen", "andere materialen kiezen, investeren in recyclage"],
                                 ["technologisch", "artificiële intelligentie, betalen met de smartphone", "een chatbot voor klantvragen, nieuwe betaalmogelijkheden"],
                                 ["maatschappelijk", "steeds meer mensen kopen online", "naast de winkel een webshop starten"],
                                 ["maatschappelijk", "de bevolking vergrijst", "een thuiszorgdienst breidt uit"],
                                 ["internationaal", "een leverancier in het buitenland kan door een conflict niet leveren", "een tweede leverancier zoeken, liefst dichterbij"]])),
            ]),
        ],
        onthoud=[
            "Missie = waarom we bestaan; visie = toekomstbeeld; strategie = de weg ertussen.",
            "Een strategie geeft richting en zet geld, tijd en mensen in op de juiste keuzes.",
            "Doelgroep, concurrentie, producten, middelen en omgeving bepalen de strategie.",
            "Actuele ontwikkelingen komen van buiten: prijzen, rente, wetten, technologie, trends, de wereld.",
            "Dezelfde ontwikkeling kan voor de ene een kans zijn en voor de andere een bedreiging.",
        ],
    ),
}

OEFENBUNDELS = {
    "oefenbundel-" + SLUG: dict(
        vak=VAK, niveau=BEYOND,
        titel="Het belang van een bedrijfsstrategie en actuele ontwikkelingen",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.",
        hoe=["Schrijf met potlood, dan kan je gerust iets uitgommen en opnieuw proberen.",
             "Leg bij een open vraag altijd uit waarom, niet alleen wat.",
             "Het antwoordblad zit achteraan. Scheur het eraf voor je begint."],
        reeksen=[
            dict(kop="Missie, visie of strategie?", opdracht="Vul in.",
                 oefeningen=[
                     ("rij", [("'Wij herstellen fietsen snel en betaalbaar voor iedereen in de buurt.'", "missie"),
                              ("'In 2030 zijn wij de bekendste fietsenhersteller van de provincie.'", "visie"),
                              ("'Volgend jaar openen we een tweede atelier en starten we een herstelabonnement.'", "strategie")], "Vul in.", "170px"),
                 ]),
            dict(kop="Welke soort ontwikkeling?", opdracht="Economisch, wettelijk, technologisch, maatschappelijk of internationaal?",
                 oefeningen=[
                     ("rij", [("de prijs van graan stijgt sterk", "economisch"), ("een nieuwe wet verbiedt plastic rietjes", "wettelijk"),
                              ("klanten betalen steeds vaker met hun smartwatch", "technologisch"), ("jongeren eten minder vlees", "maatschappelijk"),
                              ("een haven in Azië ligt weken stil", "internationaal")], "Vul in.", "170px"),
                 ]),
            dict(kop="Wat zou jij beslissen?", opdracht="Antwoord in een of twee zinnen.",
                 oefeningen=[
                     ("open", "Een ijssalon merkt dat de zomers warmer en langer worden. Welke beslissing past daarbij?", "Bijvoorbeeld: langer open blijven in het najaar of een groter terras inrichten.", 2),
                     ("open", "Een transportbedrijf ziet de dieselprijs sterk stijgen. Noem twee mogelijke beslissingen.", "Bijvoorbeeld: zuinigere of elektrische vrachtwagens kopen, ritten beter plannen, de prijzen aanpassen.", 2),
                     ("open", "Leg uit waarom dezelfde ontwikkeling voor de ene onderneming een kans en voor de andere een bedreiging kan zijn. Geef een voorbeeld.", "Meer online kopen helpt een webshop, maar kan een winkel zonder website klanten kosten.", 2),
                 ]),
            dict(kop="Juist of fout?", opdracht="Kruis aan.",
                 oefeningen=[
                     ("waar", "Een missie verandert meestal elk jaar.", False),
                     ("waar", "Een strategie houdt rekening met de omgeving.", True),
                     ("waar", "Kleine ondernemingen merken niets van actuele ontwikkelingen.", False),
                     ("waar", "Een strategie zorgt dat iedereen in de onderneming in dezelfde richting werkt.", True),
                 ]),
        ],
    ),
}
