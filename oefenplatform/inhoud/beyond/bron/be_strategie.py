# -*- coding: utf-8 -*-
"""Bedrijfseconomie (economie-wiskunde), 🌍 Beyond doorstroom: het belang van
een bedrijfsstrategie en de invloed van actuele ontwikkelingen op
bedrijfsbeslissingen. Dit stuk van strategische planning zit bij
bedrijfswetenschappen en recht in het hoofdstuk over SWOT en stakeholders,
dat niet bij bedrijfseconomie hoort. Daarom een eigen hoofdstuk van twintig
vragen. Alle andere hoofdstukken van bedrijfseconomie zijn dezelfde als bij
bedrijfswetenschappen en recht (zelfde leerdoelen, Kim 29 november 2026)."""
from bwr_hulp import M, W, I

TITEL = "Het belang van een bedrijfsstrategie en actuele ontwikkelingen"

DEEL1 = [
    M("Wat beschrijft de missie van een onderneming?",
      ["waarom ze bestaat en wat ze doet", "hoeveel winst ze volgend jaar wil maken", "in welk land haar magazijn ligt", "hoeveel werknemers ze in dienst heeft"], 0,
      "De missie gaat over het bestaansrecht van de onderneming en blijft lang hetzelfde."),
    M("Wat beschrijft de visie van een onderneming?",
      ["waar ze in de toekomst wil staan", "wat ze vandaag verkoopt en aan wie", "wie vandaag haar leveranciers zijn", "hoeveel ze vorig jaar heeft verdiend"], 0,
      "De visie is een toekomstbeeld, bijvoorbeeld: in 2030 de meest duurzame bakkerij van de streek zijn."),
    M("Wat is de bedrijfsstrategie?",
      ["het plan om van de missie naar de visie te gaan", "de lijst met alle klanten en al hun bestellingen", "het organigram met alle afdelingen en chefs", "de jaarrekening van het voorbije boekjaar"], 0,
      "De strategie zegt welke doelen en acties de onderneming kiest om haar toekomstbeeld te halen."),
    W("De visie beschrijft hoe de onderneming er vandaag voor staat.", False,
      "De visie beschrijft de gewenste toekomst, niet de toestand van vandaag."),
    W("Een missie verandert meestal elk jaar.", False,
      "Een missie blijft lang hetzelfde. De doelen en acties van de strategie kunnen wel elk jaar veranderen."),
    M("Waarom is een bedrijfsstrategie belangrijk? Duid alle juiste antwoorden aan.",
      ["iedereen in de onderneming werkt in dezelfde richting", "geld, tijd en mensen gaan naar de juiste keuzes", "de onderneming hoeft dan geen boekhouding meer te voeren", "er zijn dan geen concurrenten meer op de markt"], [0, 1],
      "Een strategie geeft richting. Ze verandert niets aan de wettelijke boekhouding en ze haalt de concurrentie niet weg."),
    M("Welke aspecten bepalen de bedrijfsstrategie? Duid alle juiste antwoorden aan.",
      ["de doelgroep", "de concurrentie", "de middelen van de onderneming", "de kleur van de bureaustoelen"], [0, 1, 2],
      "Ook de producten en de omgeving spelen mee. De kleur van de stoelen niet."),
    W("Een goede strategie houdt rekening met wat er buiten de onderneming gebeurt.", True,
      "De omgeving verandert: prijzen, wetten, technologie, wat klanten willen. Een strategie die daar blind voor is, loopt vast."),
    W("Als een strategie eenmaal op papier staat, moet je ze nooit meer aanpassen.", False,
      "Bij nieuwe ontwikkelingen stuurt een onderneming haar doelen en acties bij. De missie blijft meestal wel hetzelfde."),
    M("Wat bedoelen we met een actuele ontwikkeling?",
      ["een verandering in de omgeving die nu speelt", "een nieuwe afdeling die het bedrijf zelf opricht", "een fout die de boekhouder in het journaal maakte", "het jaarlijkse personeelsfeest van de onderneming"], 0,
      "Actuele ontwikkelingen komen van buiten: stijgende prijzen, een nieuwe wet, een nieuwe technologie, een trend bij klanten."),
    M("De energieprijzen stijgen sterk. Welke beslissing is een logische reactie van een bakkerij?",
      ["investeren in zuinigere ovens", "de missie van de bakkerij volledig schrappen", "stoppen met het bijhouden van de voorraad", "alle prijzen van alle concurrenten overnemen"], 0,
      "Ook zonnepanelen zijn een goede keuze. Hogere energiekosten drukken de winst. Door zuiniger te werken of zelf stroom op te wekken, beperkt de bakkerij die kosten."),
    M("Een strengere wet op plastic verpakkingen komt eraan. Voor wie is dat een belangrijke actuele ontwikkeling?",
      ["een maker van plastic flessen", "een kapper die enkel haar knipt", "een advocatenkantoor in de stad", "een rijschool met drie lesauto's"], 0,
      "De maker moet misschien andere materialen kiezen of investeren in recyclage. Voor de anderen verandert er weinig."),
    M("Steeds meer mensen kopen online. Welke beslissing past bij die ontwikkeling voor een kledingwinkel?",
      ["een webshop starten naast de winkel", "de openingsuren van de winkel inkorten zonder meer", "de winkel een nieuwe naam geven", "stoppen met reclame maken"], 0,
      "De winkel volgt de klant: wie online koopt, moet de winkel ook online kunnen vinden."),
    W("De rente op leningen stijgt. Dat kan een onderneming doen twijfelen aan een grote investering met geleend geld.", True,
      "Een hogere rente maakt lenen duurder, dus een investering met vreemd vermogen brengt minder op."),
    W("Actuele ontwikkelingen hebben alleen invloed op grote ondernemingen, niet op kleine.", False,
      "Ook een kleine zaak merkt stijgende prijzen, nieuwe regels of ander koopgedrag, soms zelfs sneller."),
    M("Welke ontwikkelingen zijn technologisch? Duid alle juiste antwoorden aan.",
      ["artificiële intelligentie die klantvragen beantwoordt", "betalen met de smartphone", "een stijging van de btw op een product", "meer oudere mensen in de bevolking"], [0, 1],
      "Een btw-stijging is een wettelijke en fiscale verandering. Meer ouderen is een maatschappelijke ontwikkeling."),
    M("De bevolking vergrijst: er komen meer oudere mensen bij. Welke onderneming kan daar het meest op inspelen?",
      ["een thuiszorgdienst", "een winkel in babykleding", "een speelgoedwinkel", "een studentenkot-verhuurder"], 0,
      "Meer ouderen betekent meer vraag naar zorg aan huis."),
    W("Een actuele ontwikkeling kan voor de ene onderneming een kans zijn en voor de andere een bedreiging.", True,
      "Meer online kopen helpt een webshop, maar kan een winkel zonder website klanten kosten."),
    I("Vul het juiste woord in. Het toekomstbeeld van een onderneming noem je haar ...", ["visie", "de visie"],
      "De missie zegt waarom de onderneming bestaat, de visie waar ze naartoe wil."),
    M("Een leverancier uit het buitenland kan door een conflict niet meer leveren. Wat is een verstandige beslissing?",
      ["een tweede leverancier zoeken", "gewoon wachten en niets veranderen", "de verkoopprijs van alles halveren", "de boekhouding tijdelijk stopzetten"], 0,
      "Liefst een leverancier dichterbij. Door niet van één leverancier af te hangen, verkleint de onderneming het risico bij problemen in de wereld."),
]
