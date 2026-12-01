"""Extra pittige vragen economie 🌍 Beyond dubbele finaliteit.

Kim, 1 december 2026: elk pittig hoofdstuk krijgt 30 vragen. Bij acht
hoofdstukken vielen er bij het overnemen uit Beyond doorstroom vragen weg
(leerstof die dubbele finaliteit niet heeft). Deze vragen vullen ze weer aan,
strikt binnen de leerstof van de gewone hoofdstukken van dubbele finaliteit.
Alle cijfers en situaties zijn verzonnen voor de oefening.

bouw_algemene_economie.py hangt ze achteraan het pittige hoofdstuk.
"""
import importlib.util
import pathlib

# vormen.py van de pittige vragen economie, rechtstreeks uit het bestand
# geladen, zodat de themamodules daar geen namen van hier overschaduwen.
_pad = pathlib.Path(__file__).resolve().parents[2] / "pittig/bron/beyond_economie_themas/vormen.py"
_spec = importlib.util.spec_from_file_location("vormen_economie_beyond", _pad)
_vormen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_vormen)
mk, inv, tabel, keuze, volgorde = _vormen.mk, _vormen.inv, _vormen.tabel, _vormen.keuze, _vormen.volgorde
koppel, sorteer, sleep, open_, casus = _vormen.koppel, _vormen.sorteer, _vormen.sleep, _vormen.open_, _vormen.casus

J, F = True, False
WNW = ["waar", "niet waar"]

BBP = [
    casus(
        "Het reëel bbp van een land was 400 miljard euro in jaar 1 en 412 miljard euro in jaar 2. Het land telde beide jaren 8 miljoen inwoners.",
        [
            inv("Hoeveel procent bedraagt de economische groei? Schrijf enkel het getal.", ["3", "3 %"],
                "(412 − 400) / 400 · 100 = 3 %."),
            mk("Hoe groot was het bbp per capita in jaar 2?",
               ["51 500 euro", "50 000 euro", "48 500 euro", "41 200 euro"], 0,
               "412 miljard gedeeld door 8 miljoen inwoners is 51 500 euro per inwoner."),
        ],
    ),
]

AANBOD = [
    casus(
        "De aanbodfunctie van een producent van zonnepanelen is Qa = 3P − 60 (P in euro, Q in stuks per week).",
        [
            inv("Hoeveel stuks biedt hij aan bij een prijs van 40 euro? Schrijf enkel het getal.", "60",
                "3 · 40 − 60 = 60 stuks."),
            inv("Vanaf welke prijs in euro begint hij aan te bieden? Schrijf enkel het getal.", "20",
                "Qa = 0 als 3P = 60, dus bij P = 20."),
            mk("De prijs stijgt van 40 naar 50 euro. Hoe groot is de prijselasticiteit van het aanbod, met 40 euro als vertrekpunt?",
               ["2", "0,5", "1", "1,5"], 0,
               "De hoeveelheid gaat van 60 naar 90: +50 %. De prijs stijgt met 25 %. 50 / 25 = 2: elastisch."),
        ],
    ),
    sorteer(
        "Is dit een beweging langs de aanbodcurve of een verschuiving van de aanbodcurve?",
        ["beweging langs de curve", "verschuiving van de curve"],
        [("De prijs van melk zelf stijgt.", "beweging langs de curve"),
         ("Veel melkveehouders stoppen ermee.", "verschuiving van de curve"),
         ("Een nieuwe melkmachine maakt melken goedkoper.", "verschuiving van de curve"),
         ("De prijs van melk zelf daalt.", "beweging langs de curve"),
         ("Het voeder voor de koeien wordt veel duurder.", "verschuiving van de curve")],
        "Verandert enkel de prijs van het goed zelf, dan beweeg je langs de curve. Verandert het aantal producenten of hun kosten, dan verschuift de curve.",
    ),
    tabel(
        "De prijselasticiteit van het aanbod is gegeven. Hoe noem je het aanbod?",
        [("Ea = 0", "perfect inelastisch"), ("Ea = 0,6", "inelastisch"),
         ("Ea = 1", "unitair elastisch"), ("Ea = 3", "elastisch")],
        "Is Ea groter dan 1, dan is het aanbod elastisch; kleiner dan 1 inelastisch; gelijk aan 1 unitair elastisch; 0 perfect inelastisch.",
        kolommen=["perfect inelastisch", "inelastisch", "unitair elastisch", "elastisch"],
    ),
    keuze(
        "Een subsidie per geproduceerd stuk doet de kosten van de producenten [[*dalen|stijgen]], waardoor de aanbodcurve naar [[*rechts|links]] verschuift.",
        "Een subsidie betaalt een deel van de kosten. Bij elke prijs kunnen de producenten dan meer aanbieden: de curve schuift naar rechts.",
    ),
    mk("Twee producenten bieden aan volgens Qa1 = P − 4 en Qa2 = 3P − 12. Hoe groot is het collectieve aanbod bij een prijs van 10?",
       ["24", "18", "6", "28"], 0,
       "Producent 1 biedt 6 aan, producent 2 biedt 18 aan. Samen 24."),
]

OLIGO = [
    tabel(
        "Welke marktvorm hoort bij de beschrijving?",
        [("Honderden kapsalons, elk met een eigen stijl.", "monopolistische concurrentie"),
         ("Drie grote energieleveranciers bedienen bijna alle gezinnen.", "oligopolie"),
         ("Duizenden tarwetelers verkopen dezelfde tarwe.", "volkomen concurrentie"),
         ("Eén bedrijf mag als enige het spoornet uitbaten.", "monopolie")],
        "Veel aanbieders met verschillende producten: monopolistische concurrentie. Enkele grote aanbieders: oligopolie. Veel aanbieders van hetzelfde product: volkomen concurrentie. Eén aanbieder: monopolie.",
        kolommen=["volkomen concurrentie", "monopolistische concurrentie", "oligopolie", "monopolie"],
    ),
    sorteer(
        "Past dit kenmerk bij monopolistische concurrentie of bij oligopolie?",
        ["monopolistische concurrentie", "oligopolie"],
        [("Veel aanbieders.", "monopolistische concurrentie"),
         ("Hoge toetredingsdrempels.", "oligopolie"),
         ("Elk bedrijf houdt rekening met de reactie van zijn concurrenten.", "oligopolie"),
         ("Lage toetredingsdrempels.", "monopolistische concurrentie"),
         ("Op lange termijn verdwijnt de winst door nieuwe toetreders.", "monopolistische concurrentie"),
         ("Een geknikte prijsafzetcurve verklaart prijsstarheid.", "oligopolie")],
        "Monopolistische concurrentie: veel aanbieders en vrije toetreding. Oligopolie: weinig aanbieders die van elkaar afhangen, met hoge drempels.",
    ),
    mk("Een monopolistische concurrent maakt op korte termijn winst. Wat gebeurt er met zijn eigen prijsafzetcurve als er nieuwe aanbieders bijkomen?",
       ["Ze schuift naar links: zijn klanten verdelen zich over meer aanbieders",
        "Ze schuift naar rechts, omdat de hele markt groter en bekender wordt",
        "Ze wordt helemaal horizontaal, omdat hij geen invloed meer heeft op zijn prijs",
        "Ze blijft gewoon gelijk, want nieuwe aanbieders verkopen een ander product"], 0,
       "Nieuwe toetreders nemen klanten af. De vraag naar zijn product daalt tot de prijs gelijk is aan de gemiddelde kosten."),
    keuze(
        "Bij monopolistische concurrentie maakt een aanbieder op lange termijn [[*geen economische winst|een grote economische winst]], want zijn prijsafzetcurve [[*raakt|ligt ver boven]] de GK-curve.",
        "Op lange termijn treden nieuwe aanbieders toe tot de prijs gelijk is aan de gemiddelde kosten. De winst is dan nul.",
    ),
    tabel(
        "Waar of niet waar over het oligopolie?",
        [("Oligopolisten nemen hun beslissingen zonder op de concurrent te letten.", "niet waar"),
         ("Bij een oligopolie zijn de toetredingsdrempels hoog.", "waar"),
         ("Concurrenten volgen een prijsstijging meestal wel.", "niet waar"),
         ("Een geheime prijsafspraak tussen oligopolisten is in de EU verboden.", "waar")],
        "Oligopolisten letten scherp op elkaar. Ze volgen een prijsdaling, geen prijsstijging. Kartels zijn in de EU verboden.",
        kolommen=WNW,
    ),
    casus(
        "Een frisdrankproducent is een van de drie grote spelers op de Belgische markt. Zijn prijsafzetcurve heeft een knik bij een prijs van 2 euro per fles.",
        [
            mk("Hij verhoogt zijn prijs naar 2,20 euro. Wat gebeurt er waarschijnlijk?",
               ["Zijn concurrenten volgen niet, dus hij verliest veel klanten",
                "Zijn concurrenten volgen meteen, dus er verandert bijna niets",
                "De overheid verplicht zijn concurrenten om ook te verhogen",
                "Hij wint klanten, want een hogere prijs toont betere kwaliteit"], 0,
               "Boven de knik is de vraag elastisch: de concurrenten volgen een stijging niet."),
            mk("Hij verlaagt zijn prijs naar 1,80 euro. Wat gebeurt er waarschijnlijk?",
               ["Zijn concurrenten volgen, dus hij wint maar weinig klanten",
                "Zijn concurrenten volgen niet, dus hij wint heel veel klanten",
                "Zijn concurrenten verhogen hun prijs, dus hij wint alle klanten",
                "Niemand reageert, want een prijsverlaging valt niet op"], 0,
               "Onder de knik is de vraag inelastisch: de concurrenten volgen een daling."),
            mk("Wat besluit hij daaruit?",
               ["Hij laat zijn prijs op 2 euro staan", "Hij verhoogt zijn prijs stap voor stap",
                "Hij verlaagt zijn prijs zo ver als hij kan", "Hij stopt met reclame maken"], 0,
               "Een stijging en een daling leveren allebei weinig op. Daarom blijft de prijs lang gelijk: prijsstarheid."),
        ],
    ),
    koppel(
        "Koppel elk begrip over marktvormen aan zijn omschrijving.",
        [("kartel", "een afspraak tussen aanbieders over prijzen of markten"),
         ("prijsstarheid", "de prijs blijft lang gelijk, ook als de kosten veranderen"),
         ("productdifferentiatie", "een product laten verschillen van dat van de concurrent"),
         ("toetredingsdrempel", "iets wat het moeilijk maakt om een markt te betreden")],
        ["de overheid legt een maximumprijs op"],
        "Een kartel is een verboden afspraak. Prijsstarheid hoort bij oligopolie. Productdifferentiatie is typisch voor monopolistische concurrentie. Toetredingsdrempels zijn hoog bij oligopolie.",
    ),
    open_("Een kapper in een drukke winkelstraat maakt dit jaar veel winst. Leg uit wat er volgens de theorie van monopolistische concurrentie de komende jaren gebeurt.",
          "Andere kappers zien de winst en openen ook een zaak, want de drempels zijn laag. De klanten verdelen zich over meer kappers, de vraag naar zijn diensten daalt, tot de prijs gelijk is aan de gemiddelde kosten en er geen economische winst meer is."),
    mk("Waarom is de prijsafzetcurve van één aanbieder bij monopolistische concurrentie minder elastisch dan bij volkomen concurrentie?",
       ["Zijn product is wat anders, dus sommige klanten blijven trouw",
        "Omdat hij als enige aanbieder altijd de volledige marktvraag krijgt",
        "Omdat de overheid zijn prijs vastlegt en beschermt",
        "Omdat zijn klanten de prijzen van andere aanbieders niet kennen"], 0,
       "Door productdifferentiatie heeft elk bedrijf wat eigen klanten. Bij volkomen concurrentie is het product homogeen en is de curve horizontaal."),
    sleep(
        "Bij monopolistische concurrentie zijn er [[veel]] aanbieders van [[gelijkaardige]] producten. Bij oligopolie zijn er [[enkele]] grote aanbieders die van elkaar [[afhankelijk]] zijn.",
        ["weinig", "identieke", "onafhankelijk"],
        "Veel aanbieders met gelijkaardige maar verschillende producten tegenover enkele grote aanbieders die op elkaar letten.",
    ),
    tabel(
        "Hoe ziet de prijsafzetcurve van één aanbieder eruit?",
        [("bij volkomen concurrentie", "horizontaal"),
         ("bij monopolistische concurrentie", "dalend"),
         ("bij oligopolie", "dalend met een knik"),
         ("bij een monopolie", "dalend")],
        "Bij volkomen concurrentie kan één aanbieder de prijs niet beïnvloeden: horizontaal. In de andere marktvormen daalt de curve; bij oligopolie heeft ze een knik.",
        kolommen=["horizontaal", "dalend", "dalend met een knik"],
    ),
    mk("Waarom zit het woord 'monopolistisch' in monopolistische concurrentie?",
       ["Elk bedrijf heeft een eigen product en dus wat invloed op zijn prijs",
        "Er is maar één aanbieder, die de prijs voor de hele markt alleen bepaalt",
        "De overheid geeft elk bedrijf een vergunning als enige aanbieder in zijn buurt",
        "De bedrijven maken samen afspraken over hun prijzen en markten"], 0,
       "Door productdifferentiatie is elk bedrijf een beetje 'de enige' met zijn product. Er zijn wel veel concurrenten."),
]

CONJ = [
    casus(
        "Groei van het reëel bbp van een land per kwartaal: K1 +0,4 %, K2 −0,2 %, K3 −0,5 %, K4 +0,1 %.",
        [
            mk("Is er volgens de gangbare definitie een recessie geweest?",
               ["Ja, in K2 en K3 daalde het reëel bbp twee kwartalen na elkaar",
                "Nee, want over het hele jaar is er nog altijd een kleine groei",
                "Nee, want het reëel bbp moet drie kwartalen na elkaar dalen",
                "Ja, want in K4 is de groei kleiner dan in K1"], 0,
               "Een recessie: het reëel bbp daalt twee kwartalen na elkaar. Dat gebeurde in K2 en K3."),
            mk("In welke fase zit de economie waarschijnlijk in K4?",
               ["herstel", "boom", "recessie", "crisis"], 0,
               "Na het dieptepunt groeit het bbp opnieuw een beetje: het herstel begint."),
        ],
    ),
    tabel(
        "Stijgt of daalt dit meestal tijdens een expansie?",
        [("de werkloosheid", "daalt"), ("de investeringen", "stijgt"),
         ("het aantal faillissementen", "daalt"), ("het consumentenvertrouwen", "stijgt")],
        "Bij een expansie groeit de economie sterk: bedrijven investeren en werven aan, consumenten zijn optimistisch en er gaan minder bedrijven failliet.",
        kolommen=["stijgt", "daalt"],
    ),
    sorteer(
        "Is dit een exogene of een endogene verklaring van een conjunctuurschommeling?",
        ["exogeen", "endogeen"],
        [("Een pandemie legt de economie stil.", "exogeen"),
         ("Bedrijven investeren te veel in goede tijden en moeten daarna snoeien.", "endogeen"),
         ("Een oorlog doet de olieprijs sterk stijgen.", "exogeen"),
         ("Gezinnen worden pessimistisch en stellen aankopen uit.", "endogeen"),
         ("Een zware droogte vernielt de oogst.", "exogeen")],
        "Exogeen: de oorzaak komt van buiten de economie. Endogeen: de oorzaak zit in de economie zelf.",
    ),
    koppel(
        "Koppel elke indicator aan zijn soort.",
        [("het consumentenvertrouwen", "voorlopend en kwalitatief"),
         ("de werkloosheid", "achterlopend en kwantitatief"),
         ("een beursindex", "voorlopend en kwantitatief")],
        ["achterlopend en kwalitatief"],
        "Het consumentenvertrouwen is een peiling naar verwachtingen: voorlopend en kwalitatief. De werkloosheid volgt pas later. Beursindices zijn cijfers die vaak vooruitlopen.",
    ),
    mk("Het consumentenvertrouwen stijgt al drie maanden na elkaar, terwijl de werkloosheid nog hoog is. Hoe lees je dat?",
       ["Het herstel komt er waarschijnlijk aan; de werkloosheid daalt pas later",
        "De economie zit nog diep in de recessie en het wordt nog erger",
        "De indicatoren spreken elkaar tegen, dus je kan niets besluiten",
        "De werkloosheid is voorlopend, dus ze voorspelt een nieuwe crisis"], 0,
       "Het consumentenvertrouwen is voorlopend, de werkloosheid achterlopend. Ze tonen dus een ander moment van dezelfde golf."),
    keuze(
        "Een [[*crisis|boom]] is een plotse en scherpe omslag naar een neergang. Het hoogtepunt van de conjunctuurgolf heet de [[*boom|depressie]].",
        "Een crisis is een plotse en scherpe omslag. De boom is het hoogtepunt, de depressie het dieptepunt.",
    ),
    open_("Leg uit waarom het aantal faillissementen meestal pas stijgt als een recessie al even bezig is.",
          "Bedrijven kunnen eerst nog een tijd verder met hun reserves of met leningen. Pas als de verkoop lang tegenvalt, raken ze in betalingsproblemen en gaan ze failliet. Daarom loopt die indicator achter."),
    tabel(
        "Waar of niet waar over de conjunctuur?",
        [("De trend is de groeilijn op lange termijn.", "waar"),
         ("Tijdens een recessie nemen de faillissementen af.", "niet waar"),
         ("Het ondernemersvertrouwen is een kwalitatieve indicator.", "waar"),
         ("Het aantal faillissementen is een kwalitatieve indicator.", "niet waar")],
        "De trend is de groeilijn. Tijdens een recessie nemen de faillissementen toe. Vertrouwen is kwalitatief, faillissementen zijn kwantitatief.",
        kolommen=WNW,
    ),
    volgorde(
        "Een land komt uit een depressie. Zet deze gebeurtenissen in de meest logische volgorde.",
        ["Het consumentenvertrouwen begint te stijgen.",
         "Gezinnen kopen opnieuw meer.",
         "Bedrijven produceren meer en investeren.",
         "De werkloosheid daalt."],
        "Eerst verbeteren de verwachtingen (voorlopend), dan de bestedingen en de productie, en pas daarna de werkloosheid (achterlopend).",
    ),
    mk("Waarom is het consumentenvertrouwen een voorlopende indicator?",
       ["Het meet verwachtingen, en die sturen de aankopen van de komende maanden",
        "Het telt hoeveel gezinnen vorig jaar een nieuwe wagen kochten",
        "Het wordt pas berekend als de recessie helemaal voorbij is",
        "Het volgt altijd een jaar na de werkloosheid"], 0,
       "Wie pessimistisch is, stelt grote aankopen uit. Daarom geeft het vertrouwen vooraf een signaal."),
    keuze(
        "Na een boom volgt meestal een [[*recessie|herstel]], en na een depressie volgt meestal een [[*herstel|recessie]].",
        "De golf gaat van het hoogtepunt (boom) naar beneden, en vanuit het dieptepunt (depressie) weer omhoog.",
    ),
]

INFLATIE = [
    tabel(
        "Welke soort inflatie zit achter deze prijsstijging?",
        [("Door een hittegolf en een oorlog stijgt de prijs van ingevoerde olie sterk.", "importinflatie"),
         ("De centrale bank laat de geldhoeveelheid veel sneller stijgen dan de productie.", "monetaire inflatie"),
         ("Gezinnen en overheid geven samen meer uit dan de economie kan produceren.", "bestedingsinflatie"),
         ("Bedrijven rekenen hogere lonen door in hun prijzen.", "kosteninflatie")],
        "Duurdere invoer: importinflatie. Te veel geld: monetaire inflatie. Te veel vraag: bestedingsinflatie. Hogere kosten: kosteninflatie.",
        kolommen=["bestedingsinflatie", "kosteninflatie", "importinflatie", "monetaire inflatie"],
    ),
    casus(
        "De lonen worden met 5 % geïndexeerd. Met de centenindex krijgt het deel van een brutoloon boven 4 000 euro maar 3 %.",
        [
            inv("Hoeveel euro stijgt een brutoloon van 3 200 euro? Schrijf enkel het getal.", "160",
                "Het hele loon ligt onder 4 000 euro: 5 % van 3 200 = 160 euro."),
            inv("Hoeveel euro stijgt een brutoloon van 6 000 euro? Schrijf enkel het getal.", "260",
                "5 % van 4 000 = 200 euro, plus 3 % van 2 000 = 60 euro. Samen 260 euro."),
        ],
    ),
    mk("Een restaurant houdt zijn prijzen gelijk, maar er komt geen brood meer bij en je moet zelf aan de toog bestellen. Hoe heet dat?",
       ["beknibbelflatie", "krimpflatie", "deflatie", "importinflatie"], 0,
       "De kwaliteit of de service daalt, de prijs blijft gelijk: beknibbelflatie."),
    keuze(
        "Stijgen de prijzen in België sneller dan in de buurlanden, dan worden Belgische producten [[*duurder|goedkoper]] voor buitenlandse klanten en [[*daalt|stijgt]] de concurrentiekracht.",
        "Snellere prijsstijgingen maken de eigen producten relatief duurder. Bedrijven verkopen dan moeilijker in het buitenland.",
    ),
    mk("Iemand heeft een lening met een vaste rente van 3 %. De inflatie stijgt onverwacht naar 6 %. Wat betekent dat voor hem?",
       ["Hij wint: de schuld wordt in koopkracht lichter",
        "Hij verliest: zijn rente stijgt mee met de inflatie",
        "Er verandert niets, want de rente ligt vast",
        "Hij verliest: hij moet de lening sneller terugbetalen"], 0,
       "Bij een vaste rente blijft het bedrag gelijk, terwijl het geld minder waard wordt. Wie leent, wint dus bij onverwacht hoge inflatie."),
]

HANDEL = [
    volgorde(
        "Zet deze vormen van samenwerking van minst naar meest verregaand.",
        ["vrijhandelszone", "douane-unie", "gemeenschappelijke markt", "economische unie", "monetaire unie"],
        "Telkens komt er iets bij: een gemeenschappelijk buitentarief, de vier vrijheden, afgestemd beleid en tot slot één munt.",
    ),
    koppel(
        "Koppel elke vorm van samenwerking aan wat er nieuw bijkomt.",
        [("douane-unie", "een gemeenschappelijk buitentarief"),
         ("gemeenschappelijke markt", "vrij verkeer van goederen, diensten, personen en kapitaal"),
         ("economische unie", "een afgestemd economisch beleid"),
         ("monetaire unie", "één munt met één centrale bank")],
        ["elk land kiest zelf zijn invoerrechten naar buiten"],
        "Een vrijhandelszone laat elk land zelf zijn invoerrechten naar buiten kiezen. Elke volgende stap voegt iets toe.",
    ),
    mk("Frankrijk koopt na een douane-unie wijn bij een partnerland, hoewel een land buiten de unie die goedkoper maakt. Hoe heet dat?",
       ["handelsverlegging", "handelstekort", "protectionisme", "een embargo"], 0,
       "Door het gemeenschappelijke buitentarief wordt de wijn van buiten de unie duurder. De handel verschuift naar een lid: handelsverlegging."),
    tabel(
        "Bereken het saldo van de handelsbalans (export − import) en duid aan wat het is.",
        [("export 250, import 270", "handelstekort"), ("export 410, import 380", "handelsoverschot"),
         ("export 90, import 120", "handelstekort")],
        "Is de export groter dan de import, dan is er een overschot. Is ze kleiner, dan een tekort.",
        kolommen=["handelsoverschot", "handelstekort"],
    ),
    mk("Een land heeft een bbp van 300 miljard euro, een export van 240 miljard euro en een import van 255 miljard euro. Welke uitspraak klopt?",
       ["De uitvoerquote is 80 % en er is een handelstekort van 15 miljard",
        "De uitvoerquote is 85 % en er is een handelsoverschot van 15 miljard",
        "De invoerquote is 80 % en er is een handelstekort van 15 miljard",
        "De uitvoerquote is 80 % en er is een handelsoverschot van 15 miljard"], 0,
       "240 / 300 · 100 = 80 %. 240 − 255 = −15: een tekort. De invoerquote is 85 %."),
]

BELEMMERING = [
    tabel(
        "Welk argument gebruikt de overheid?",
        [("We beschermen onze boeren, anders zijn we bij een crisis afhankelijk voor ons voedsel.", "zelfvoorziening"),
         ("Zij hebben onze kaas belast, dus wij belasten hun auto's.", "vergelding"),
         ("Goedkope import kost banen in onze textielfabrieken.", "tewerkstelling"),
         ("Speelgoed met giftige verf komt het land niet binnen.", "gezondheid")],
        "Voedsel bij een crisis: zelfvoorziening. Terugslaan: vergelding. Banen: tewerkstelling. Giftige verf: gezondheid.",
        kolommen=["tewerkstelling", "zelfvoorziening", "vergelding", "gezondheid", "duurzaamheid"],
    ),
    casus(
        "Op de Belgische markt voor tablets is de binnenlandse vraag Qv = 90 − P en het binnenlandse aanbod Qa = P − 10 (P in tientallen euro, Q in duizend tablets). De wereldprijs is 30.",
        [
            inv("Hoeveel duizend tablets voert België in bij de wereldprijs? Schrijf enkel het getal.", "40",
                "Vraag 60, aanbod 20: invoer 60 − 20 = 40."),
            inv("België legt een importquotum op van 20 000 tablets. Bij welke prijs is de markt dan in evenwicht? Schrijf enkel het getal.", "40",
                "De invoer moet 20 zijn: (90 − P) − (P − 10) = 20, dus 100 − 2P = 20 en P = 40."),
            mk("Wie krijgt bij dat quotum het bedrag dat bij een invoerrecht naar de overheid zou gaan?",
               ["de importeurs of buitenlandse verkopers die mogen invoeren",
                "de Belgische consumenten, via een lagere prijs in de winkel",
                "de overheid, via de btw die ze op elke ingevoerde tablet heft",
                "niemand, want bij een quotum stijgt de prijs niet"], 0,
               "Bij een quotum zijn er geen invoerrechten. Wie mag invoeren, verkoopt tegen de hogere binnenlandse prijs."),
        ],
    ),
]

WISSEL = [
    tabel(
        "Apprecieert of deprecieert de euro tegenover de dollar?",
        [("De ECB verlaagt de rente, de rente in de VS blijft gelijk.", "deprecieert"),
         ("Speculanten verwachten dat de euro zal stijgen.", "apprecieert"),
         ("De inflatie in de eurozone is veel hoger dan in de VS.", "deprecieert"),
         ("Amerikanen kopen veel meer Europese producten.", "apprecieert")],
        "Meer vraag naar euro doet hem appreciëren. Een lagere rente en hogere inflatie maken de euro minder aantrekkelijk: hij deprecieert.",
        kolommen=["apprecieert", "deprecieert"],
    ),
    casus(
        "De koers EUR/USD gaat van 1,20 naar 1,08.",
        [
            mk("Wat is er met de euro gebeurd?",
               ["De euro deprecieerde tegenover de dollar", "De euro apprecieerde tegenover de dollar",
                "De dollar deprecieerde tegenover de euro", "Er veranderde niets voor de handel"], 0,
               "Je krijgt minder dollar voor een euro: de euro is minder waard geworden."),
            inv("Een Belgisch product kost 300 euro. Hoeveel dollar betaalt een Amerikaan er nu voor? Schrijf enkel het getal.", "324",
                "300 · 1,08 = 324 dollar. Eerst was dat 360 dollar."),
            mk("Wat betekent dit voor een Belgische toerist die naar New York reist?",
               ["Zijn reis wordt duurder, want hij krijgt minder dollar per euro",
                "Zijn reis wordt goedkoper, want de euro is meer waard",
                "Er verandert niets, want hotels rekenen in euro",
                "Zijn reis wordt goedkoper, want de dollar deprecieert"], 0,
               "Voor elke euro krijgt hij nu 1,08 in plaats van 1,20 dollar. Alles in dollar kost hem meer euro."),
        ],
    ),
    sorteer(
        "Vraagt deze persoon euro's of biedt hij euro's aan op de wisselmarkt?",
        ["vraagt euro's", "biedt euro's aan"],
        [("Een Amerikaanse toerist die op reis gaat naar Brugge.", "vraagt euro's"),
         ("Een Belgisch bedrijf dat machines koopt in de VS.", "biedt euro's aan"),
         ("Een Amerikaanse belegger die Belgische obligaties koopt.", "vraagt euro's"),
         ("Een Belgische student die een jaar in Boston gaat studeren.", "biedt euro's aan")],
        "Wie iets in de eurozone wil kopen, heeft euro's nodig en vraagt ze. Wie iets buiten de eurozone koopt, wisselt zijn euro's in en biedt ze aan.",
    ),
    keuze(
        "Bij een vaste wisselkoers lopen bedrijven [[*minder|meer]] wisselkoersrisico. Bij een vlottende koers bepalen [[*vraag en aanbod|de banken]] de koers.",
        "Een vaste koers geeft zekerheid. Een vlottende koers komt tot stand op de markt.",
    ),
    open_("Een Belgische exporteur verkoopt machines aan een Amerikaanse klant en wordt binnen drie maanden in dollar betaald. Leg uit welk risico hij loopt.",
          "Hij loopt wisselkoersrisico. Daalt de dollar tegenover de euro (apprecieert de euro) voor hij betaald wordt, dan krijgt hij voor dezelfde dollars minder euro's en verdient hij minder."),
    inv("1 euro = 1,25 dollar. Een Amerikaanse winkel koopt Belgische chocolade voor 10 000 euro. Hoeveel dollar betaalt ze? Schrijf enkel het getal.",
        "12500", "10 000 · 1,25 = 12 500 dollar."),
]

AANVULLING = {
    "Het bbp, economische groei en welvaartsindicatoren": BBP,
    "De aanbodcurve en de elasticiteit van het aanbod": AANBOD,
    "Monopolistische concurrentie en oligopolie": OLIGO,
    "De conjunctuur en conjunctuurindicatoren": CONJ,
    "Inflatie, deflatie en prijsstabiliteit": INFLATIE,
    "Internationale handel en samenwerkingsverbanden": HANDEL,
    "Handelsbelemmeringen en de argumenten van de overheid": BELEMMERING,
    "De wisselkoers en de wisselmarkt": WISSEL,
}
