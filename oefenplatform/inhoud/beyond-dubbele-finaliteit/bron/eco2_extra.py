# -*- coding: utf-8 -*-
"""Extra vragen voor algemene economie in 🌍 Beyond dubbele finaliteit.

De vakfiche 2027_algemene_economie_3DU vraagt een paar dingen die niet in de
hoofdstukken van Beyond doorstroom zitten, of waar daar vragen wegvallen die
niet bij dubbele finaliteit horen (inkomenselasticiteit, speltheorie, de
betalingsbalans, het begrotingsbeleid ...). Deze vragen vullen die gaten.

Bron centenindex: FOD Werkgelegenheid, "Centenindex" (werk.belgie.be) en
VRT NWS, "Wat is de centenindex?" (20 mei 2026): sinds 1 juni 2026 wordt het
deel van het brutomaandloon boven 4 000 euro pas geïndexeerd nadat een
loonmatiging van 2 % is toegepast; dat gebeurt een keer in 2026 en een keer
in 2028 (Programmawet van 30 mei 2026).
"""

# De aanbodcurve: komt bij de zeven vragen over de aanbodcurve die blijven
# uit deel 1 van Beyond doorstroom (de vragen over inkomenselasticiteit
# vallen weg).
AANBOD = [
    dict(
        type="meerkeuze",
        vraag="Wat zorgt voor een beweging langs de aanbodcurve?",
        opties=[
            "een verandering van het aantal producenten",
            "een verandering van de prijs van het goed zelf",
            "een nieuwe, goedkopere productietechniek",
            "een stijging van de loonkosten",
        ],
        antwoord=1,
        uitleg="Verandert enkel de prijs van het goed, dan schuif je over dezelfde curve. Alle andere factoren verschuiven de curve zelf.",
    ),
    dict(
        type="meerkeuze",
        vraag="Welke twee factoren noemen we om een verschuiving van het aanbod te verklaren?",
        opties=[
            "het inkomen en de voorkeur van de consumenten",
            "de prijs van het goed en de prijs van andere goederen",
            "het aantal producenten en de kosten van de producenten",
            "de wisselkoers en de rente",
        ],
        antwoord=2,
        uitleg="Meer producenten of lagere kosten verschuiven het aanbod naar rechts, minder producenten of hogere kosten naar links.",
    ),
    dict(
        type="meerkeuze",
        vraag="Er openen tien nieuwe bakkerijen in de stad. Wat gebeurt er met de collectieve aanbodcurve van brood?",
        opties=[
            "ze verschuift naar rechts",
            "ze verschuift naar links",
            "er is een beweging langs de curve naar boven",
            "ze verandert niet, want de prijs blijft gelijk",
        ],
        antwoord=0,
        uitleg="Bij elke prijs wordt er meer brood aangeboden: de curve schuift naar rechts.",
    ),
    dict(
        type="waarofniet",
        vraag="Een nieuwe machine maakt de productie goedkoper. Daardoor verschuift de aanbodcurve naar rechts.",
        antwoord=True,
        uitleg="Lagere kosten maken het lonend om bij elke prijs meer aan te bieden.",
    ),
    dict(
        type="meerkeuze",
        vraag="Veel melkveehouders stoppen ermee. Wat gebeurt er met de aanbodcurve van melk?",
        opties=[
            "ze verschuift naar rechts",
            "ze verschuift naar links",
            "er is een beweging langs de curve naar beneden",
            "ze wordt horizontaal",
        ],
        antwoord=1,
        uitleg="Minder producenten betekent bij elke prijs minder aanbod: de curve schuift naar links.",
    ),
    dict(
        type="meerkeuze",
        vraag="Waarom stijgt een gewone aanbodcurve van links naar rechts?",
        opties=[
            "omdat consumenten bij een hogere prijs meer willen kopen",
            "omdat de overheid producenten verplicht meer te maken",
            "omdat de kosten per stuk dalen naarmate je meer maakt",
            "omdat een hogere prijs het lonend maakt om meer te produceren",
        ],
        antwoord=3,
        uitleg="Bij een hogere prijs dekt de opbrengst ook de duurdere extra eenheden. Producenten bieden dan meer aan.",
    ),
    dict(
        type="invultekst",
        vraag="De aanbodfunctie van een producent is Qa = 2P − 10. Hoeveel stuks biedt hij aan bij een prijs van 15?",
        antwoord="20",
        uitleg="Qa = 2 · 15 − 10 = 30 − 10 = 20.",
    ),
    dict(
        type="invultekst",
        vraag="De aanbodfunctie van een producent is Qa = 2P − 10. Bij welke prijs biedt hij precies niets meer aan?",
        antwoord="5",
        uitleg="Qa = 0 als 2P = 10, dus P = 5. Onder die prijs biedt hij niets aan.",
    ),
    dict(
        type="meerkeuze",
        vraag="Waar ligt de optimale productiegrootte van een producent bij volkomen concurrentie?",
        opties=[
            "waar de prijs gelijk is aan de MK",
            "waar de totale kosten het laagst zijn",
            "waar de prijs het hoogst is",
            "waar hij zoveel mogelijk stuks kan maken",
        ],
        antwoord=0,
        uitleg="Hij produceert tot een extra stuk evenveel kost als het opbrengt: P = MK. Zo haalt hij de hoogste winst.",
    ),
    dict(
        type="waarofniet",
        vraag="De collectieve aanbodcurve vind je door bij elke hoeveelheid de prijzen van alle producenten op te tellen.",
        antwoord=False,
        uitleg="Je telt bij elke prijs de aangeboden hoeveelheden op, dus horizontaal. Prijzen tel je niet op.",
    ),
    dict(
        type="waarofniet",
        vraag="Daalt de marktprijs, terwijl verder niets verandert, dan bieden de producenten minder aan. Dat is een beweging langs de aanbodcurve.",
        antwoord=True,
        uitleg="Enkel de prijs van het goed verandert, dus de curve blijft liggen.",
    ),
    dict(
        type="meerkeuze",
        vraag="De lonen in de bouw dalen. Wat gebeurt er met de aanbodcurve van nieuwe woningen?",
        opties=[
            "ze verschuift naar links",
            "er is een beweging langs de curve naar boven",
            "ze verschuift naar rechts",
            "ze verandert niet, want lonen hebben niets met het aanbod te maken",
        ],
        antwoord=2,
        uitleg="Lagere kosten maken het lonend om bij elke prijs meer te bouwen.",
    ),
    dict(
        type="invultekst",
        vraag="Op een markt zijn er twee producenten: Qa1 = P − 2 en Qa2 = 2P − 4. Hoeveel is het collectieve aanbod bij een prijs van 5?",
        antwoord="9",
        uitleg="Producent 1 biedt 5 − 2 = 3 aan, producent 2 biedt 10 − 4 = 6 aan. Samen 9.",
    ),
]

# Het bbp: deel 1 krijgt de groeiberekening en de determinanten erbij.
BBP_DEEL1 = [
    dict(
        type="invultekst",
        vraag="Het reële bbp van een land stijgt van 500 naar 515 miljard euro. Hoeveel procent bedraagt de economische groei?",
        antwoord=["3", "3 %"],
        uitleg="(515 − 500) / 500 · 100 = 3 %.",
    ),
    dict(
        type="meerkeuze",
        vraag="Welke zijn de determinanten van economische groei? Duid alle juiste antwoorden aan.",
        opties=[
            "kapitaal",
            "arbeid",
            "technologie",
            "inflatie",
        ],
        antwoord=[0, 1, 2],
        uitleg="Meer en betere machines, meer en beter opgeleide werkenden en nieuwe technologie doen de productie groeien. Inflatie is een prijsstijging, geen bron van groei.",
    ),
]

# Het bbp: in deel 2 vervangen deze drie vragen de vragen over de MEW, de
# Better Life Index en de SDG Index, die niet bij dubbele finaliteit horen.
BBP_DEEL2 = [
    dict(
        type="meerkeuze",
        vraag="Wat meet de Environmental Performance Index (EPI)?",
        opties=[
            "hoeveel een land uitgeeft aan onderwijs en gezondheid",
            "hoe goed een land scoort op milieu en klimaat",
            "hoe gelukkig de inwoners van een land zich voelen",
            "hoeveel een land exporteert naar de rest van de wereld",
        ],
        antwoord=1,
        uitleg="De EPI vergelijkt landen op onder meer luchtkwaliteit, biodiversiteit en uitstoot.",
    ),
    dict(
        type="meerkeuze",
        vraag="Wat is eigen aan de Sustainable Society Index (SSI)?",
        opties=[
            "ze meet enkel de groei van het bbp per capita",
            "ze telt alleen de uitstoot van broeikasgassen",
            "ze kijkt naar menselijk welzijn, milieu en economie samen",
            "ze meet hoeveel inwoners vinden dat ze gelukkig zijn",
        ],
        antwoord=2,
        uitleg="De SSI meet hoe duurzaam een samenleving is, met drie luiken: menselijk welzijn, milieuwelzijn en economisch welzijn.",
    ),
    dict(
        type="meerkeuze",
        vraag="De Nationale Bank geeft het reële bbp in kettingeuro's. Wat betekent dat?",
        opties=[
            "het bbp is gecorrigeerd voor prijsstijgingen",
            "het bbp is omgerekend naar dollar om landen te vergelijken",
            "het bbp telt enkel wat bedrijven in een bedrijfskolom maken",
            "het bbp is tegen de prijzen van vandaag, zonder correctie",
        ],
        antwoord=0,
        uitleg="Kettingeuro's zijn een manier om het bbp tegen constante prijzen uit te drukken. Zo meet je de groei van de productie zelf, zonder inflatie.",
    ),
]

# Inflatie: de centenindex en de loonindexering.
INFLATIE_DEEL1 = [
    dict(
        type="meerkeuze",
        vraag="Wat is de centenindex, die België sinds juni 2026 toepast?",
        opties=[
            "een index die voortaan in centen in plaats van in procent berekend wordt",
            "een beperkte indexering voor lonen boven 4 000 euro",
            "een extra index bovenop de gewone loonindexering voor lage lonen",
            "een nieuwe naam voor de afgevlakte gezondheidsindex",
        ],
        antwoord=1,
        uitleg="Het deel van het brutomaandloon boven 4 000 euro wordt pas geïndexeerd nadat er 2 % ingehouden is. Bron: FOD Werkgelegenheid, Centenindex.",
    ),
    dict(
        type="waarofniet",
        vraag="Wie een brutomaandloon van 3 500 euro verdient, merkt niets van de centenindex.",
        antwoord=True,
        uitleg="De centenindex raakt enkel het deel van het loon boven 4 000 euro bruto per maand.",
    ),
]

INFLATIE_DEEL2 = [
    dict(
        type="meerkeuze",
        vraag="Wat is loonindexering?",
        opties=[
            "lonen stijgen elk jaar met hetzelfde vaste bedrag",
            "lonen worden aangepast aan de productiviteit van het bedrijf",
            "lonen worden aangepast aan de stijging van de levensduurte",
            "lonen worden vastgezet zolang de inflatie hoog is",
        ],
        antwoord=2,
        uitleg="Bij indexering stijgen lonen mee met een prijsindex, in België met de afgevlakte gezondheidsindex. Zo behouden werknemers hun koopkracht.",
    ),
    dict(
        type="waarofniet",
        vraag="Bij de centenindex krijgt het deel van een loon boven 4 000 euro bruto de volledige indexering.",
        antwoord=False,
        uitleg="Op dat deel wordt eerst 2 % loonmatiging toegepast. Bij een indexering van 2 % krijgt dat deel dus niets extra.",
    ),
    dict(
        type="invultekst",
        vraag="De lonen worden met 6 % geïndexeerd. Met de centenindex krijgt het deel boven 4 000 euro maar 4 %. Hoeveel euro stijgt een brutoloon van 5 000 euro?",
        antwoord=["280", "280 euro"],
        uitleg="6 % van 4 000 = 240 euro. 4 % van de 1 000 euro erboven = 40 euro. Samen 280 euro. Voorbeeld van VRT NWS, mei 2026.",
    ),
]

# Onderzoek: de hypothese.
ONDERZOEK_DEEL1 = [
    dict(
        type="meerkeuze",
        vraag="Wat is een hypothese in een onderzoek?",
        opties=[
            "het besluit dat je trekt na het onderzoek",
            "een verwachte uitkomst die je toetst",
            "de lijst met bronnen die je gebruikt hebt",
            "de groep mensen waarover je iets wil weten",
        ],
        antwoord=1,
        uitleg="Een hypothese is een voorlopig antwoord op je onderzoeksvraag. Je onderzoek moet tonen of ze klopt.",
    ),
    dict(
        type="meerkeuze",
        vraag="Onderzoeksvraag: welke invloed heeft een prijsverhoging van frisdrank op de verkoop in de schoolkantine? Welke hypothese past?",
        opties=[
            "frisdrank is ongezond en moet uit de kantine",
            "hoeveel blikjes frisdrank verkoopt de kantine per dag?",
            "na een prijsverhoging daalt het aantal verkochte blikjes",
            "de kantine verkoopt ook water en fruitsap",
        ],
        antwoord=2,
        uitleg="Een hypothese is een uitspraak die je kan toetsen en die past bij de onderzoeksvraag. De andere zijn een mening, een vraag of een los feit.",
    ),
]

ONDERZOEK_DEEL2 = [
    dict(
        type="waarofniet",
        vraag="Een hypothese is altijd juist, anders is het onderzoek mislukt.",
        antwoord=False,
        uitleg="Ook een hypothese die niet klopt levert kennis op. Je besluit dan dat de verwachting niet bevestigd is.",
    ),
]

# Uitdaging: vragen over handelsbelemmeringen.
UITDAGING = [
    dict(
        type="tabel",
        vraag="Waar of niet waar: deze handelsbelemmering is tarifair.",
        rijen=[
            "Een invoerrecht van 20 % op staal",
            "Een maximum van 5 000 ton ingevoerde suiker",
            "Een subsidie per uitgevoerde ton graan",
            "Een verbod op handel met een land in oorlog",
        ],
        antwoord=[True, False, True, False],
        uitleg="Tarifair werkt via de prijs (heffing of subsidie). Een quotum en een embargo beperken de hoeveelheid zelf.",
    ),
    dict(
        type="koppelen",
        vraag="Koppel elke situatie aan het argument van de overheid.",
        paren=[
            ["Een land wil bij een crisis genoeg eigen medicijnen kunnen maken", "Zelfvoorzieningsargument"],
            ["Een land heft invoerrechten als antwoord op die van een ander land", "Vergeldingsargument"],
            ["Een land weert speelgoed met giftige verf", "Gezondheidsargument"],
            ["Een land wil zijn fabrieksbanen beschermen", "Tewerkstellingsargument"],
        ],
        extra=["Duurzaamheidsargument"],
        uitleg="Elk argument geeft een andere reden om de handel te beperken.",
    ),
    dict(
        type="keuzelijst",
        vraag="Een invoerrecht doet de binnenlandse prijs [[*stijgen|dalen]]. De binnenlandse producenten bieden dan [[*meer|minder]] aan en de invoer [[*daalt|stijgt]].",
        uitleg="Ingevoerde producten worden duurder, dus de eigen producenten kunnen meer verkopen en er komt minder uit het buitenland.",
    ),
]

# Pittig: handelsbelemmeringen, in de examenvorm.
PITTIG = [
    dict(
        casus=(
            "Op de Belgische markt voor fietsen is de binnenlandse vraag Qv = 120 − P en het binnenlandse "
            "aanbod Qa = P − 30 (P in tientallen euro, Q in duizend fietsen). Op de wereldmarkt kost een fiets 50."
        ),
        vragen=[
            dict(type="invultekst", vraag="Hoeveel duizend fietsen voert België in bij de wereldprijs? Schrijf enkel het getal.", antwoord="50", uitleg="Qv = 70 en Qa = 20. De invoer is 70 − 20 = 50."),
            dict(type="invultekst", vraag="België heft een invoerrecht van 10 per fiets. Hoeveel duizend fietsen worden er nog ingevoerd? Schrijf enkel het getal.", antwoord="30", uitleg="De prijs wordt 60. Qv = 60 en Qa = 30, dus de invoer is 30."),
            dict(type="invultekst", vraag="Hoeveel ontvangt de overheid uit het invoerrecht, in tientallen euro maal duizend? Schrijf enkel het getal.", antwoord="300", uitleg="10 per fiets maal 30 ingevoerde fietsen = 300."),
            dict(type="invultekst", vraag="Hoe groot is het welvaartsverlies, in dezelfde eenheid? Schrijf enkel het getal.", antwoord="100", uitleg="Twee driehoekjes: (30 − 20) · 10 / 2 = 50 en (70 − 60) · 10 / 2 = 50. Samen 100."),
        ],
    ),
    dict(
        type="tabel",
        vraag="Een importerend land heft een invoerrecht. Waar of niet waar?",
        rijen=[
            "Het consumentensurplus daalt.",
            "Het producentensurplus van de binnenlandse producenten daalt.",
            "De overheid krijgt inkomsten.",
            "De ingevoerde hoeveelheid stijgt.",
        ],
        antwoord=[True, False, True, False],
        uitleg="De prijs stijgt: consumenten verliezen, eigen producenten winnen en de overheid int het recht. De invoer daalt.",
    ),
    dict(
        type="sorteren",
        vraag="Is dit een tarifaire of een niet-tarifaire belemmering?",
        kolommen=["Tarifair", "Niet-tarifair"],
        items=[
            ["Douanerecht op ingevoerde schoenen", "Tarifair"],
            ["Exportsubsidie voor zuivel", "Tarifair"],
            ["Productsubsidie voor eigen staalbedrijven", "Tarifair"],
            ["Importquotum op textiel", "Niet-tarifair"],
            ["Verplichte keuring en certificaten", "Niet-tarifair"],
            ["Embargo op wapens", "Niet-tarifair"],
        ],
        uitleg="Tarifaire belemmeringen werken met een heffing of een subsidie. Niet-tarifaire beperken de hoeveelheid of maken invoeren moeilijker.",
    ),
    dict(
        type="koppelen",
        vraag="Koppel elke uitspraak van een politicus aan het argument.",
        paren=[
            ["'Als zij onze auto's belasten, belasten wij hun motorfietsen.'", "Vergeldingsargument"],
            ["'Bij een volgende pandemie moeten we zelf mondmaskers kunnen maken.'", "Zelfvoorzieningsargument"],
            ["'We laten geen kip binnen die in chloor gewassen is.'", "Gezondheidsargument"],
            ["'Staal dat met kolen gemaakt is, moet een CO2-heffing betalen.'", "Duurzaamheidsargument"],
        ],
        extra=["Tewerkstellingsargument", "Inflatieargument"],
        uitleg="Elk argument geeft een andere reden om de handel te beperken.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een importquotum doet de prijs op de binnenlandse markt evenveel stijgen als een invoerrecht. Wie krijgt bij het quotum het bedrag dat bij het invoerrecht naar de overheid gaat?",
        opties=[
            "de consumenten in het importerende land",
            "de binnenlandse producenten, als extra producentensurplus",
            "niemand, het verdwijnt helemaal als welvaartsverlies",
            "de importeurs of buitenlandse verkopers die mogen invoeren",
        ],
        antwoord=3,
        uitleg="Wie mag invoeren, verkoopt tegen de hogere binnenlandse prijs. Die quotawinst gaat naar hen en niet naar de schatkist.",
    ),
    dict(
        type="keuzelijst",
        vraag="Legt het importerende land een invoerrecht op, dan [[*daalt|stijgt]] de vraag naar de export van het exporterende land. Daar zakt de prijs en verliezen de [[*producenten|consumenten]].",
        uitleg="Minder export betekent een groter aanbod op de eigen markt van het exporterende land, dus een lagere prijs.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een land geeft een exportsubsidie aan zijn suikerproducenten. Wat gebeurt er op de suikermarkt van dat land?",
        opties=[
            "de binnenlandse prijs stijgt en de export neemt toe",
            "de binnenlandse prijs daalt en de export neemt toe",
            "de binnenlandse prijs stijgt en de export neemt af",
            "er verandert niets op de binnenlandse markt",
        ],
        antwoord=0,
        uitleg="Uitvoeren levert meer op, dus de producenten verkopen meer in het buitenland. Op de eigen markt wordt suiker schaarser en duurder.",
    ),
    dict(
        type="volgorde",
        vraag="Land A heft invoerrechten op staal uit land B. Zet de gevolgen in de juiste volgorde.",
        opties=[
            "Staal uit land B wordt duurder in land A",
            "Land A voert minder staal uit land B in",
            "Land B neemt vergeldingsmaatregelen tegen producten uit land A",
            "Ook de export van land A naar land B daalt",
        ],
        uitleg="Zo kan een handelsoorlog ontstaan, waarin beide landen verliezen.",
    ),
    dict(
        type="sleepzin",
        vraag="Landen bouwen protectionisme af door [[samenwerkingsverbanden]]. Op wereldvlak maakt de [[Wereldhandelsorganisatie]] afspraken over het verlagen van [[invoerrechten]].",
        extra=["embargo's", "Europese Centrale Bank", "exportquota"],
        uitleg="In een vrijhandelszone, douane-unie of gemeenschappelijke markt vallen de belemmeringen tussen de leden weg. De WTO werkt wereldwijd.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een leerling zegt: 'Een invoerrecht is goed voor iedereen in het land, want de eigen bedrijven verkopen meer.' Wat klopt?",
        opties=[
            "dat klopt, want de producenten, de overheid en de consumenten winnen allemaal",
            "dat klopt niet, want ook de producenten verliezen door het invoerrecht",
            "dat klopt, want de invoer stijgt en er komt meer keuze",
            "dat klopt niet, want de consumenten verliezen meer dan de anderen winnen",
        ],
        antwoord=3,
        uitleg="Producenten en overheid winnen, maar de consumenten verliezen meer. Het verschil is het welvaartsverlies.",
    ),
    dict(
        type="tabel",
        vraag="Waar of niet waar over embargo's en quota?",
        rijen=[
            "Een embargo heeft vaak een politieke reden.",
            "Een exportquotum beperkt hoeveel een land mag invoeren.",
            "Bij een importquotum kan de binnenlandse prijs stijgen.",
            "Een embargo is een belasting op ingevoerde goederen.",
        ],
        antwoord=[True, False, True, False],
        uitleg="Een exportquotum beperkt de uitvoer, niet de invoer. Een embargo is een verbod, geen belasting.",
    ),
    dict(
        type="invultekst",
        vraag="Een Amerikaanse auto kost 30 000 euro. De EU heft 10 % invoerrecht en daarna 21 % btw op de prijs met het invoerrecht. Hoeveel euro betaalt de koper? Schrijf enkel het getal.",
        antwoord="39930",
        uitleg="30 000 · 1,10 = 33 000. 33 000 · 1,21 = 39 930 euro.",
    ),
    dict(
        type="meerkeuze",
        vraag="Welke maatregel is een administratieve of technische vereiste?",
        opties=[
            "een heffing van 5 % op alle ingevoerde wijn uit Chili",
            "een verbod op alle handel met een land",
            "een verplichte keuring voor elk ingevoerd toestel",
            "een subsidie voor bedrijven die in het buitenland verkopen",
        ],
        antwoord=2,
        uitleg="Regels, keuringen en papierwerk maken invoeren moeilijker en duurder, zonder heffing.",
    ),
    dict(
        type="open",
        vraag="Een regering wil de Belgische staalbedrijven beschermen met een invoerrecht op Chinees staal. Leg uit wie daarbij wint en wie verliest in België, en waarom economen spreken van een welvaartsverlies.",
        antwoord="De Belgische staalbedrijven winnen: de prijs stijgt, ze verkopen meer en hun producentensurplus stijgt. De overheid wint de opbrengst van het invoerrecht. De kopers van staal, zoals bouwbedrijven en autofabrieken, verliezen: ze betalen meer en kopen minder. Hun verlies is groter dan de winst van producenten en overheid samen. Dat verschil is het welvaartsverlies: te dure eigen productie en aankopen die niet meer gebeuren.",
    ),
    dict(
        type="meerkeuze",
        vraag="Waarom kan het tewerkstellingsargument op lange termijn tegenvallen?",
        opties=[
            "omdat beschermde bedrijven altijd meteen failliet gaan",
            "omdat andere landen kunnen terugslaan",
            "omdat een invoerrecht de werkloosheid altijd doet dalen",
            "omdat de overheid geen inkomsten haalt uit invoerrechten",
        ],
        antwoord=1,
        uitleg="Vergelding en duurdere grondstoffen kunnen banen kosten in andere sectoren, vooral bij exporteurs.",
    ),
    dict(
        type="tabel",
        vraag="Welk argument gebruikt de overheid hier?",
        kolommen=["Vergelding", "Zelfvoorziening", "Tewerkstelling"],
        rijen=[
            "Een land beschermt zijn eigen graanteelt, zodat het in een oorlog genoeg voedsel heeft",
            "Een land heft extra rechten op whisky omdat het andere land zijn staal belast",
            "Een land beperkt de invoer van goedkope schoenen om zijn schoenfabrieken open te houden",
        ],
        antwoord=["Zelfvoorziening", "Vergelding", "Tewerkstelling"],
        uitleg="Voedsel in crisistijd is zelfvoorziening, terugslaan is vergelding en banen beschermen is tewerkstelling.",
    ),
    dict(
        type="keuzelijst",
        vraag="Een importquotum is een [[*niet-tarifaire|tarifaire]] belemmering. Het levert de overheid [[*geen|wel]] inkomsten op.",
        uitleg="Een quotum beperkt de hoeveelheid zonder heffing. De hogere prijs gaat naar wie mag invoeren.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een land legt een exportquotum op tarwe op. Wat gebeurt er op de binnenlandse tarwemarkt?",
        opties=[
            "er blijft meer tarwe in het land, dus de binnenlandse prijs daalt",
            "er blijft minder tarwe in het land, dus de binnenlandse prijs stijgt",
            "de boeren voeren meer uit, dus de wereldprijs daalt",
            "de overheid krijgt inkomsten per uitgevoerde ton",
        ],
        antwoord=0,
        uitleg="De boeren mogen minder uitvoeren en moeten meer op de eigen markt verkopen. Het binnenlandse aanbod stijgt, dus de prijs zakt.",
    ),
    dict(
        type="invultekst",
        vraag="Een land voert 80 000 ton rijst in tegen een wereldprijs van 500 euro per ton en heft 60 euro invoerrecht per ton. Na het invoerrecht daalt de invoer tot 50 000 ton. Hoeveel euro ontvangt de overheid? Schrijf enkel het getal, zonder punten.",
        antwoord="3000000",
        uitleg="60 euro maal 50 000 ton = 3 000 000 euro. Je rekent met de invoer na het invoerrecht.",
    ),
    dict(
        type="sorteren",
        vraag="Wint of verliest deze groep in het importerende land bij een importquotum?",
        kolommen=["Wint", "Verliest"],
        items=[
            ["De binnenlandse producenten", "Wint"],
            ["De binnenlandse consumenten", "Verliest"],
            ["De importeurs die mogen invoeren", "Wint"],
            ["De samenleving als geheel", "Verliest"],
        ],
        uitleg="De prijs stijgt. Producenten en wie mag invoeren winnen, consumenten verliezen meer dan zij winnen: er is een welvaartsverlies.",
    ),
    dict(
        type="meerkeuze",
        vraag="De EU vraagt een CO2-heffing op staal uit landen zonder klimaatbeleid. Welk argument en welk soort belemmering is dat?",
        opties=[
            "het gezondheidsargument, met een niet-tarifaire belemmering",
            "het vergeldingsargument, met een embargo",
            "het duurzaamheidsargument, met een tarifaire belemmering",
            "het zelfvoorzieningsargument, met een importquotum",
        ],
        antwoord=2,
        uitleg="De heffing beschermt het klimaat (duurzaamheid) en werkt als een invoerrecht (tarifair).",
    ),
    dict(
        type="tabel",
        vraag="Waar of niet waar over het exporterende land?",
        rijen=[
            "Een invoerrecht in het importerende land doet de export dalen.",
            "Een exportsubsidie doet de export dalen.",
            "Door een embargo verliezen de exporterende bedrijven een afzetmarkt.",
        ],
        antwoord=[True, False, True],
        uitleg="Een exportsubsidie maakt uitvoeren juist aantrekkelijker, dus de export stijgt.",
    ),
    dict(
        type="sleepzin",
        vraag="Bij een invoerrecht stijgt de binnenlandse prijs. De [[consumenten]] verliezen, de binnenlandse [[producenten]] winnen en de [[overheid]] ontvangt het recht.",
        extra=["importeurs", "banken"],
        uitleg="Bij een quotum gaat het stuk van de overheid naar de importeurs.",
    ),

]

# Internationale handel: vervangt de vragen over outsourcing, offshoring,
# nearshoring en reshoring, die niet bij dubbele finaliteit horen.
HANDEL_DEEL1 = [
    dict(
        type="invultekst",
        vraag="Een land exporteert voor 420 miljard euro en importeert voor 390 miljard euro. Hoeveel miljard euro is het saldo van de handelsbalans?",
        antwoord=["30", "+30"],
        uitleg="Saldo = export − import = 420 − 390 = 30 miljard euro.",
    ),
    dict(
        type="meerkeuze",
        vraag="Het saldo van de handelsbalans van een land is −15 miljard euro. Wat besluit je?",
        opties=[
            "het land heeft een handelsoverschot op de lopende rekening",
            "het land heeft een begrotingstekort",
            "het land heeft een handelstekort",
            "het land exporteert meer dan het importeert",
        ],
        antwoord=2,
        uitleg="Een negatief saldo betekent dat de import groter is dan de export.",
    ),
    dict(
        type="waarofniet",
        vraag="Een uitvoerquote van meer dan 100 % kan, omdat een land ook goederen uitvoert die het eerst ingevoerd heeft.",
        antwoord=True,
        uitleg="België voert veel in en daarna weer uit, bijvoorbeeld via de haven van Antwerpen. Daardoor kan de export groter zijn dan het bbp.",
    ),
    dict(
        type="waarofniet",
        vraag="In een vrijhandelszone hebben alle landen hetzelfde invoerrecht tegenover landen buiten de zone.",
        antwoord=False,
        uitleg="Dat gemeenschappelijk buitentarief komt pas bij de douane-unie. In een vrijhandelszone kiest elk land zelf.",
    ),
]

HANDEL_DEEL2 = [
    dict(
        type="invultekst",
        vraag="Een land heeft een bbp van 500 miljard euro en importeert voor 400 miljard euro. Hoeveel procent bedraagt de invoerquote?",
        antwoord=["80", "80 %"],
        uitleg="Invoerquote = import / bbp · 100 = 400 / 500 · 100 = 80 %.",
    ),
    dict(
        type="meerkeuze",
        vraag="Wat komt er bij een economische unie bij ten opzichte van een gemeenschappelijke markt?",
        opties=[
            "een gemeenschappelijk buitentarief",
            "een gemeenschappelijke munt en centrale bank",
            "het afschaffen van invoerrechten tussen de leden",
            "een afgestemd economisch beleid",
        ],
        antwoord=3,
        uitleg="In een economische unie stemmen de landen ook hun economisch beleid op elkaar af. De gemeenschappelijke munt komt bij de monetaire unie.",
    ),
    dict(
        type="waarofniet",
        vraag="In een samenwerkingsverband zoals een douane-unie stijgen de handelsbelemmeringen tussen de leden.",
        antwoord=False,
        uitleg="Binnen het verband vallen de handelsbelemmeringen tussen de leden juist weg. Zo bouwen landen protectionisme af.",
    ),
]
