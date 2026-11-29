# -*- coding: utf-8 -*-
"""Leerbundels en oefenbundels bij de vier eigen marketinghoofdstukken van
bedrijfseconomie en boekhouden in 🌍 Beyond dubbele finaliteit (commerciële
organisatie). Vakfiche 2027_bedrijfseconomieenboekhouden_3DU.

De andere hoofdstukken van dit vak komen uit bedrijfswetenschappen en recht
(Beyond doorstroom) en gebruiken die bundels; zie lib/leerbundel.ts.
Vragen: ../../beyond-dubbele-finaliteit/bron/bebk_klant.py en bebk_mix.py.

Bronnen wetgeving: Wetboek van economisch recht, boek VI (FOD Economie);
VLAIO, "Solden en uitverkopen"; Raad van State, arresten van 20 mei 2026.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import bundel

VAK = "Bedrijfseconomie en boekhouden"
DF = "🌍 Beyond dubbele finaliteit — 5de en 6de middelbaar"
tabel = bundel.tabel
EIND = "-beyond-dubbele-finaliteit"

MARKT = "marktonderzoek-doelgroep-en-de-customer-journey" + EIND
VERKOOP = "verkoopstrategie-klantenbinding-en-kpi-s" + EIND
PRIJS = "prijsstrategieen-distributie-en-detailhandel" + EIND
PROMO = "promotie-sociale-media-en-de-wet-op-de-handelspraktijken" + EIND

HOE = ["Schrijf met potlood, dan kan je gerust iets uitgommen en opnieuw proberen.",
       "Leg bij een open vraag altijd uit waarom, niet alleen wat.",
       "Het antwoordblad zit achteraan. Scheur het eraf voor je begint."]

BUNDELS = {
    MARKT: dict(
        vak=VAK, niveau=DF, titel="Marktonderzoek, doelgroep en de customer journey",
        onder="Wie zijn je klanten, wat willen ze, en welke weg leggen ze af van de eerste kennismaking tot trouwe klant?",
        secties=[
            dict(kop="Marktonderzoek", blokken=[
                ("p", "Met een <strong>marktonderzoek</strong> verzamelt een onderneming informatie over klanten, concurrenten en de markt, zodat ze betere beslissingen neemt."),
                ("kader", tabel(["vorm", "wat", "voorbeeld"],
                                [["primair (fieldresearch)", "zelf nieuwe gegevens verzamelen", "enquête, interview, observatie, test"],
                                 ["secundair (deskresearch)", "bestaande gegevens gebruiken", "Statbel, sectorrapporten, jaarverslagen"],
                                 ["kwantitatief", "cijfers over een grote groep", "enquête bij 1 000 mensen met gesloten vragen"],
                                 ["kwalitatief", "diepgaand, waarom, bij een kleine groep", "focusgroep, diepte-interview"]])),
                ("weetje", "Secundair onderzoek is goedkoper en sneller. Primair onderzoek kost meer, maar past precies bij jouw vraag."),
            ]),
            dict(kop="Segmentatie en doelgroep", blokken=[
                ("p", "Bij <strong>marktsegmentatie</strong> deel je de markt op in groepen klanten met gelijkaardige kenmerken: leeftijd, geslacht, woonplaats, levensstijl, interesses, koopgedrag. "
                      "Het segment waarop je je richt, is je <strong>doelgroep</strong>. Zo stem je de marketingmix af en verspil je minder geld."),
                ("p", "Een <strong>buyer persona</strong> is een verzonnen maar realistisch portret van een typische klant, met naam, leeftijd, wensen en gewoontes."),
                ("kader", tabel(["vorm", "verkoper", "koper", "voorbeeld"],
                                [["B2B", "onderneming", "onderneming", "groothandel levert aan restaurants"],
                                 ["B2C", "onderneming", "consument", "webwinkel verkoopt sneakers"],
                                 ["C2B", "consument", "onderneming", "fotograaf verkoopt een foto aan een reclamebureau"],
                                 ["C2C", "consument", "consument", "tweedehandsfiets via een app"]])),
            ]),
            dict(kop="SEO en SEA", blokken=[
                ("kader", tabel(["", "wat", "kost"],
                                [["SEO, search engine optimization", "je website verbeteren zodat ze hoger staat in de gewone zoekresultaten", "geen betaling per klik, wel werk"],
                                 ["SEA, search engine advertising", "betaalde advertenties in de zoekmachine", "je betaalt per klik of vertoning"]])),
            ]),
            dict(kop="De customer journey", blokken=[
                ("kader", tabel(["fase", "wat de klant doet", "voorbeeld van een touchpoint"],
                                [["bewustwording", "merkt een behoefte en leert het merk kennen", "advertentie, affiche, video van een influencer"],
                                 ["overweging", "vergelijkt en weegt af", "reviews, vergelijkingssite, website"],
                                 ["aankoop", "bestelt en betaalt", "kassa, betaalpagina van de webshop"],
                                 ["service", "krijgt hulp na de aankoop", "handleiding, chat, herstelling, mail met tips"],
                                 ["loyaliteit", "komt terug en raadt aan", "klantenkaart, nieuwsbrief, verjaardagsbon"]])),
                ("p", "Een <strong>touchpoint</strong> is elk contactmoment tussen klant en merk. Wie de journey in kaart brengt, ziet waar klanten twijfelen of afhaken."),
            ]),
        ],
        onthoud=[
            "Primair = zelf verzamelen, secundair = bestaande gegevens.",
            "Kwantitatief = cijfers over veel mensen, kwalitatief = waarom, bij weinig mensen.",
            "Segmenteren → doelgroep kiezen → buyer persona uitwerken.",
            "SEO = gewone zoekresultaten, SEA = betaalde advertenties.",
            "Customer journey: bewustwording, overweging, aankoop, service, loyaliteit.",
        ],
    ),
    VERKOOP: dict(
        vak=VAK, niveau=DF, titel="Verkoopstrategie, klantenbinding en KPI's",
        onder="Hoe een onderneming klanten wint, houdt en meet of haar aanpak werkt.",
        secties=[
            dict(kop="Marketingstrategie en verkoopstrategie", blokken=[
                ("p", "De <strong>marketingstrategie</strong> bepaalt wie je wil bereiken en met welke marketingmix. De <strong>verkoopstrategie</strong> zet dat om in echte verkopen en vaste klanten. "
                      "Vijf thema's verbinden ze: klantbeleving, klantenbinding, klantenwerving, marketingacties en duurzame marketing."),
            ]),
            dict(kop="Klantbeleving en klantenbinding", blokken=[
                ("p", "<strong>Klantbeleving</strong> is het geheel van ervaringen van een klant met de onderneming, bij elk touchpoint. "
                      "Succesfactoren: vriendelijk en deskundig personeel, een vlotte aankoop, snelle hulp bij problemen, een goed afgehandelde klacht."),
                ("p", "<strong>Klantenbinding</strong> houdt bestaande klanten trouw. Dat is meestal goedkoper dan nieuwe klanten werven. "
                      "Strategieën: klantenkaart en spaarpunten, persoonlijke aandacht, nazorg, een nieuwsbrief met voordelen."),
            ]),
            dict(kop="Klantenwerving", blokken=[
                ("kader", tabel(["techniek", "voorbeelden"],
                                [["fysiek", "stand op een beurs, persoonlijke verkoop, bedrijfsbezoek"],
                                 ["online", "sociale media, zoekmachines, e-mail met welkomstcode"],
                                 ["multichannel", "winkel, webshop en app naast elkaar, bijvoorbeeld online bestellen en in de winkel ophalen"]])),
            ]),
            dict(kop="Marketingacties en duurzame marketing", blokken=[
                ("p", "Een succesvolle <strong>marketingactie</strong> heeft een duidelijk doel en een duidelijke doelgroep, één samenhangende boodschap, en wordt achteraf gemeten. "
                      "Soorten: tijdelijke korting, wedstrijd, gratis staaltje, actie met een goed doel."),
                ("p", "<strong>Duurzame marketing</strong> houdt rekening met mens en milieu en communiceert daar eerlijk over. Een product groen noemen zonder bewijs is <strong>greenwashing</strong>."),
            ]),
            dict(kop="KPI's", blokken=[
                ("p", "Een <strong>KPI</strong> (kritische prestatie-indicator) is een meetbaar cijfer dat toont of een doel bereikt wordt. Zo kan je bijsturen."),
                ("kader", tabel(["afdeling", "voorbeelden van KPI's"],
                                [["verkoop", "omzet, aantal verkochte stuks, gemiddeld bedrag per bestelling, conversieratio"],
                                 ["marketing", "klikratio, bereik van een post, nieuwe abonnees op de nieuwsbrief"],
                                 ["klantenservice", "antwoordtijd, aantal opgeloste vragen, klanttevredenheid"],
                                 ["productie", "percentage afgekeurde stukken, aantal stuks per uur"]])),
                ("p", "Conversieratio = bestellingen / bezoekers · 100. Klikratio = klikken / vertoningen · 100."),
            ]),
        ],
        onthoud=[
            "Marketing trekt klanten aan, de verkoopstrategie zet dat om in verkopen en trouwe klanten.",
            "Werving = nieuwe klanten, binding = bestaande klanten houden.",
            "Multichannel = meerdere kanalen naast elkaar.",
            "Duurzame marketing is eerlijk; greenwashing misleidt.",
            "Een KPI is meetbaar en dient om bij te sturen.",
        ],
    ),
    PRIJS: dict(
        vak=VAK, niveau=DF, titel="Prijsstrategieën, distributie en detailhandel",
        onder="Welke prijs vraag je, en langs welke weg komt je product bij de klant?",
        secties=[
            dict(kop="Prijsstrategieën", blokken=[
                ("kader", tabel(["strategie", "wat", "voorbeeld"],
                                [["afroomprijs", "eerst hoog voor wie het meteen wil, later lager", "nieuwe spelconsole"],
                                 ["penetratieprijs", "laag starten om snel veel klanten te winnen", "nieuwe streamingdienst"],
                                 ["cost-plus pricing", "kostprijs plus een opslag", "kostprijs 40 euro + 50 % = 60 euro"],
                                 ["consumer-based pricing", "wat de klant wil betalen", "prijs na een klantenbevraging"],
                                 ["competitor-based pricing", "volgens de prijs van de concurrent", "net onder de kapper in de straat"],
                                 ["premium pricing", "bewust hoog voor een exclusief imago", "luxemerk"]])),
                ("p", "Bij <strong>prijsdifferentiatie</strong> verkoop je hetzelfde product aan verschillende prijzen aan verschillende groepen of op verschillende momenten, met een duidelijke reden: studentenkorting, daltarief, goedkoper op woensdag. "
                      "Bij <strong>prijsdiscriminatie</strong> hangt de prijs enkel af van wat elke klant bereid is te betalen, zonder verschil in kosten."),
            ]),
            dict(kop="Distributiekanalen", blokken=[
                ("kader", tabel(["kanaal", "schakels", "soort"],
                                [["producent → consument", "geen tussenpersoon", "direct en kort"],
                                 ["producent → kleinhandel → consument", "één tussenpersoon", "indirect en kort"],
                                 ["producent → groothandel → kleinhandel → consument", "twee tussenpersonen", "indirect en lang"]])),
                ("kader", tabel(["intensiteit", "wat", "voorbeeld"],
                                [["intensief", "zo veel mogelijk verkooppunten", "kauwgom, frisdrank, batterijen"],
                                 ["selectief", "een beperkt aantal geschikte verkooppunten", "fietsmerk bij gespecialiseerde fietsenwinkels"],
                                 ["exclusief", "heel weinig verkooppunten, soms één per regio", "sportwagens, maatpakken"]])),
            ]),
            dict(kop="Detailhandel en e-commerce", blokken=[
                ("p", "De <strong>breedte</strong> van een assortiment is het aantal productgroepen, de <strong>diepte</strong> de keuze binnen één groep."),
                ("kader", tabel(["soort", "assortiment"],
                                [["supermarkt", "breed, minder diep: voeding en dagelijkse producten, zelfbediening"],
                                 ["speciaalzaak", "smal maar diep: één soort product met veel keuze"],
                                 ["warenhuis", "breed en vrij diep: veel afdelingen onder één dak"],
                                 ["buurtwinkel", "smal en ondiep: dagelijkse producten dichtbij"]])),
                ("p", "<strong>E-commerce</strong> is verkopen via internet: een webshop, een app of een platform. Een producent kan zo rechtstreeks aan consumenten verkopen."),
            ]),
        ],
        onthoud=[
            "Afroomprijs start hoog, penetratieprijs start laag.",
            "Cost-plus = kosten + opslag; consumer-based = wat de klant wil betalen; competitor-based = volgens de concurrent; premium = bewust hoog.",
            "Direct = geen tussenpersoon; lang = veel tussenschakels.",
            "Intensief, selectief, exclusief: van veel naar weinig verkooppunten.",
            "Breedte = aantal productgroepen, diepte = keuze per groep.",
        ],
    ),
    PROMO: dict(
        vak=VAK, niveau=DF, titel="Promotie, sociale media en de wet op de handelspraktijken",
        onder="Hoe een onderneming reclame maakt, en welke regels ze daarbij moet volgen.",
        secties=[
            dict(kop="Promotievormen", blokken=[
                ("kader", tabel(["vorm", "wat"],
                                [["reclame", "betaalde boodschap in krant, radio, tv, op affiches of online"],
                                 ["persoonlijke verkoop", "rechtstreeks contact tussen verkoper en klant"],
                                 ["verkoopbevordering", "tijdelijke acties: korting, wedstrijd, staaltje, 2 + 1 gratis"],
                                 ["public relations", "een goed imago bij publiek en pers: persbericht, opendeurdag"],
                                 ["sponsoring", "steun aan een club of evenement in ruil voor zichtbaarheid"]])),
                ("p", "Bij <strong>affiliate marketing</strong> promoot een partner, zoals een blog of vergelijkingssite, je product met een persoonlijke link. Hij krijgt een commissie per verkoop via die link."),
                ("p", "<strong>Sociale media</strong> bereiken een doelgroep gericht, laten klanten reageren en delen, en tonen meteen resultaten. Ze vragen wel regelmaat, interactie en vaak advertentiebudget."),
            ]),
            dict(kop="De wet op de handelspraktijken", blokken=[
                ("p", "Boek VI van het Wetboek van economisch recht beschermt de consument en zorgt voor eerlijke concurrentie."),
                ("kader", tabel(["onderwerp", "wat de wet zegt"],
                                [["prijsaanduiding", "duidelijk, in euro, met btw en verplichte kosten inbegrepen"],
                                 ["prijsvermindering", "de referentieprijs is de laagste prijs van de 30 dagen voor de korting"],
                                 ["solden", "de wet voorziet solden in januari (vanaf 3 januari) en juli (vanaf 1 juli), met een sperperiode ervoor; zie het weetje"],
                                 ["uitverkoop", "enkel in welbepaalde situaties: stopzetting, overname, verhuis, verbouwing, schade door een ramp, pensioen ...; meestal hoogstens 5 maanden"],
                                 ["verkopen met verlies", "verkopen onder de aankoopprijs is in principe verboden, behalve onder meer tijdens solden en uitverkoop"],
                                 ["verkoop op afstand en e-commerce", "identiteit en ondernemingsnummer, totale prijs met leveringskosten, info over herroeping, duidelijke bestelknop"],
                                 ["herroeping", "14 kalenderdagen vanaf de levering om zonder reden af te zien van een aankoop op afstand"],
                                 ["garantie", "2 jaar wettelijke garantie op nieuwe goederen, bij de verkoper"],
                                 ["etikettering", "bij voeding onder meer ingrediënten, allergenen en houdbaarheid"],
                                 ["vergelijkende reclame", "toegelaten als ze eerlijk, objectief en controleerbaar is"],
                                 ["oneerlijke praktijken", "misleidende en agressieve praktijken zijn verboden"],
                                 ["ongewenste communicaties", "reclame per e-mail enkel met toestemming en met afmeldlink; Stop Pub-sticker; Bel-me-niet-meer-lijst"],
                                 ["contentcreator of influencer", "reclame moet herkenbaar zijn: #reclame of 'in samenwerking met'"]])),
                ("weetje", "Op 20 mei 2026 oordeelde de Raad van State dat de regel die het woord solden beperkt tot januari en juli, niet meer toegepast mag worden omdat ze botst met een Europese richtlijn. De wet zelf is (nog) niet aangepast. Bronnen: Stibbe en VRT NWS, mei 2026."),
            ]),
        ],
        onthoud=[
            "Reclame, persoonlijke verkoop, verkoopbevordering, pr en sponsoring zijn traditionele promotievormen.",
            "Affiliate = partner met link, commissie per verkoop.",
            "Referentieprijs = laagste prijs van de voorbije 30 dagen.",
            "Herroeping 14 dagen bij aankoop op afstand; garantie 2 jaar.",
            "Reclame moet herkenbaar zijn, ook bij influencers.",
        ],
    ),
}

OEFENBUNDELS = {
    "oefenbundel-" + MARKT: dict(
        vak=VAK, niveau=DF, titel="Marktonderzoek, doelgroep en de customer journey",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Primair of secundair?", opdracht="Vul in.", oefeningen=[
                ("rij", [("een enquête bij klanten van de winkel", "primair"), ("cijfers over inwoners bij Statbel", "secundair"),
                         ("een sectorrapport lezen", "secundair"), ("klanten tellen aan de ingang", "primair")], "Vul in.", "170px")]),
            dict(kop="B2B, B2C, C2B of C2C?", opdracht="Vul in.", oefeningen=[
                ("rij", [("een drukkerij levert folders aan een bakkerij", "B2B"), ("een student verkoopt zijn oude gsm via een app", "C2C"),
                         ("een supermarkt verkoopt aan gezinnen", "B2C"), ("een blogger schrijft tegen betaling voor een merk", "C2B")], "Vul in.", "170px")]),
            dict(kop="Customer journey", opdracht="In welke fase zit de klant?", oefeningen=[
                ("rij", [("ziet een affiche voor een nieuwe ijsbar", "bewustwording"), ("leest reviews van drie ijsbars", "overweging"),
                         ("koopt een ijsje", "aankoop"), ("krijgt een stempelkaart en komt terug", "loyaliteit")], "Vul in.", "170px")]),
            dict(kop="Doe het zelf", opdracht="Antwoord in een paar zinnen.", oefeningen=[
                ("open", "Beschrijf een buyer persona voor een nieuwe fietsherstelling in jouw gemeente.", "Bijvoorbeeld: Tom, 38, pendelt elke dag met de fiets naar het werk, heeft weinig tijd, wil een snelle herstelling en betaalt graag met de gsm.", 3),
                ("open", "Leg het verschil uit tussen SEO en SEA.", "SEO: je website verbeteren om hoger te staan in de gewone resultaten. SEA: betalen voor advertenties in de zoekmachine.", 2)]),
        ],
    ),
    "oefenbundel-" + VERKOOP: dict(
        vak=VAK, niveau=DF, titel="Verkoopstrategie, klantenbinding en KPI's",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Werving of binding?", opdracht="Vul in.", oefeningen=[
                ("rij", [("welkomstkorting voor nieuwe klanten", "werving"), ("spaarpunten op een klantenkaart", "binding"),
                         ("stand op een jobbeurs", "werving"), ("verjaardagsbon voor vaste klanten", "binding")], "Vul in.", "170px")]),
            dict(kop="Welke afdeling meet deze KPI?", opdracht="Verkoop, marketing, klantenservice of productie?", oefeningen=[
                ("rij", [("omzet per maand", "verkoop"), ("klikratio van een advertentie", "marketing"),
                         ("antwoordtijd op mails", "klantenservice"), ("percentage afgekeurde stukken", "productie")], "Vul in.", "170px")]),
            dict(kop="Rekenen met KPI's", opdracht="Reken uit.", oefeningen=[
                ("open", "Een webshop heeft 5 000 bezoekers en 150 bestellingen. Hoeveel is de conversieratio?", "150 / 5 000 · 100 = 3 %.", 1),
                ("open", "Een advertentie wordt 20 000 keer getoond en 300 keer aangeklikt. Hoeveel is de klikratio?", "300 / 20 000 · 100 = 1,5 %.", 1),
                ("open", "Van 500 klanten met een klantenkaart komen er 410 terug. Hoeveel procent klantbehoud is dat?", "410 / 500 · 100 = 82 %.", 1)]),
            dict(kop="Juist of fout?", opdracht="Kruis aan.", oefeningen=[
                ("waar", "Een bestaande klant houden is meestal goedkoper dan een nieuwe klant werven.", True),
                ("waar", "Greenwashing is een vorm van duurzame marketing.", False),
                ("waar", "Een KPI moet meetbaar zijn.", True)]),
        ],
    ),
    "oefenbundel-" + PRIJS: dict(
        vak=VAK, niveau=DF, titel="Prijsstrategieën, distributie en detailhandel",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Welke prijsstrategie?", opdracht="Vul in.", oefeningen=[
                ("rij", [("nieuwe smartphone eerst duur, later goedkoper", "afroomprijs"), ("nieuwe app eerste maand bijna gratis", "penetratieprijs"),
                         ("kosten plus 30 %", "cost-plus"), ("bewust heel duur voor een luxe-imago", "premium")], "Vul in.", "170px")]),
            dict(kop="Rekenen", opdracht="Reken uit.", oefeningen=[
                ("open", "De kostprijs is 30 euro. Met cost-plus pricing rekent de winkel 40 % opslag. Wat is de verkoopprijs zonder btw?", "30 · 1,40 = 42 euro.", 1),
                ("open", "Een product kost 72 euro zonder btw. De kostprijs is 48 euro. Hoeveel procent opslag is dat?", "(72 − 48) / 48 · 100 = 50 %.", 1)]),
            dict(kop="Distributie", opdracht="Intensief, selectief of exclusief?", oefeningen=[
                ("rij", [("chips in elke supermarkt en elk tankstation", "intensief"), ("een merk van wandelschoenen bij outdoorwinkels", "selectief"),
                         ("een merk van luxehorloges bij één juwelier per provincie", "exclusief")], "Vul in.", "170px")]),
            dict(kop="Juist of fout?", opdracht="Kruis aan.", oefeningen=[
                ("waar", "Een speciaalzaak heeft een smal maar diep assortiment.", True),
                ("waar", "Producent → groothandel → kleinhandel → consument is een direct kanaal.", False),
                ("waar", "Een goedkoper bioscoopticket op woensdag is prijsdifferentiatie.", True)]),
        ],
    ),
    "oefenbundel-" + PROMO: dict(
        vak=VAK, niveau=DF, titel="Promotie, sociale media en de wet op de handelspraktijken",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Welke promotievorm?", opdracht="Vul in.", oefeningen=[
                ("rij", [("een spot op de radio", "reclame"), ("een verkoper geeft advies in de winkel", "persoonlijke verkoop"),
                         ("2 + 1 gratis deze week", "verkoopbevordering"), ("logo op de truitjes van de voetbalclub", "sponsoring")], "Vul in.", "170px")]),
            dict(kop="Rekenen met de regels", opdracht="Reken uit.", oefeningen=[
                ("open", "Een broek kostte de voorbije maand 60 euro, en twee weken geleden even 50 euro. Nu kost hij 40 euro. Hoeveel procent korting mag de winkel aankondigen?", "Referentieprijs 50 euro (laagste van 30 dagen). (50 − 40) / 50 · 100 = 20 %.", 2),
                ("open", "Een klant krijgt zijn online bestelling op 3 mei. Tot wanneer kan hij herroepen?", "Tot 17 mei (14 kalenderdagen).", 1),
                ("open", "Via de link van een blogger wordt voor 1 500 euro verkocht, met 6 % commissie. Hoeveel krijgt de blogger?", "6 % van 1 500 = 90 euro.", 1)]),
            dict(kop="Mag dit?", opdracht="Kruis aan wat mag.", oefeningen=[
                ("waar", "Een influencer zet #reclame bij een betaalde post.", True),
                ("waar", "Een winkel stuurt reclamemails zonder toestemming en zonder afmeldlink.", False),
                ("waar", "Vergelijkende reclame die eerlijk en controleerbaar is.", True),
                ("waar", "Een webshop vermeldt de leveringskosten pas na de betaling.", False)]),
        ],
    ),
}
