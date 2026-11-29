# -*- coding: utf-8 -*-
"""Handelsbelemmeringen en de argumenten van de overheid.

🌍 Beyond dubbele finaliteit, algemene economie (commerciële organisatie),
vakfiche 2027_algemene_economie_3DU, deel internationale handel:
waarom de overheid internationale handel soms belemmert (vergeldings-,
zelfvoorzienings-, tewerkstellings-, duurzaamheids- en
gezondheidsargument); tarifaire belemmeringen (invoerrechten of
douanerechten, productsubsidies, exportsubsidies) en niet-tarifaire
belemmeringen (importquotum, exportquotum, administratieve en technische
vereisten, embargo); het gevolg op het marktevenwicht in het importerende
en het exporterende land; de afbouw van protectionisme via
samenwerkingsverbanden.

Het rekenvoorbeeld gebruikt dezelfde binnenlandse markt als het hoofdstuk
over prijsregulering: Qv = 100 − P en Qa = P − 20.
"""

MARKT = (
    "Op de Belgische markt voor fietsen is de binnenlandse vraag Qv = 100 − P en het binnenlandse "
    "aanbod Qa = P − 20 (P in tientallen euro, Q in duizend fietsen). Op de wereldmarkt kost een fiets 40. "
)

DEEL1 = [
    dict(
        type="meerkeuze",
        vraag="Wat is protectionisme?",
        opties=[
            "de eigen markt afschermen tegen buitenlandse concurrentie",
            "zoveel mogelijk vrijhandel met alle landen van de wereld, zonder heffingen",
            "het beschermen van consumenten tegen te hoge winkelprijzen",
            "de waarde van de eigen munt beschermen met een vaste koers",
        ],
        antwoord=0,
        uitleg="Met protectionisme maakt de overheid buitenlandse producten duurder of moeilijker te verkrijgen, om de eigen producenten te beschermen.",
    ),
    dict(
        type="meerkeuze",
        vraag="Land A legt hoge invoerrechten op staal uit land B. Land B antwoordt met invoerrechten op wijn uit land A. Welk argument gebruikt land B?",
        opties=[
            "het zelfvoorzieningsargument",
            "het vergeldingsargument",
            "het gezondheidsargument",
            "het duurzaamheidsargument",
        ],
        antwoord=1,
        uitleg="Land B neemt wraak op de handelsbelemmering van land A. Dat is het vergeldingsargument.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een land wil bij een oorlog of crisis niet afhankelijk zijn van het buitenland voor voedsel, energie en medicijnen. Welk argument gebruikt het om de eigen productie te beschermen?",
        opties=[
            "het tewerkstellingsargument",
            "het vergeldingsargument",
            "het zelfvoorzieningsargument",
            "het gezondheidsargument",
        ],
        antwoord=2,
        uitleg="Strategische goederen zelf kunnen maken, maakt een land minder kwetsbaar. Dat is het zelfvoorzieningsargument.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een vakbond vraagt om goedkope ingevoerde kleding te beperken, zodat de Belgische textielfabrieken niet sluiten. Welk argument is dat?",
        opties=[
            "het tewerkstellingsargument",
            "het zelfvoorzieningsargument",
            "het duurzaamheidsargument",
            "het vergeldingsargument",
        ],
        antwoord=0,
        uitleg="De vakbond wil banen in het eigen land behouden. Dat is het tewerkstellingsargument.",
    ),
    dict(
        type="meerkeuze",
        vraag="De EU wil producten weren die gemaakt zijn met veel uitstoot of door ontbossing. Welk argument hoort daarbij?",
        opties=[
            "het gezondheidsargument",
            "het duurzaamheidsargument",
            "het tewerkstellingsargument",
            "het vergeldingsargument",
        ],
        antwoord=1,
        uitleg="Het gaat om de bescherming van het milieu en het klimaat: het duurzaamheidsargument.",
    ),
    dict(
        type="meerkeuze",
        vraag="De EU laat geen rundvlees binnen van dieren die met groeihormonen behandeld zijn. Welk argument is dat?",
        opties=[
            "het zelfvoorzieningsargument",
            "het tewerkstellingsargument",
            "het vergeldingsargument",
            "het gezondheidsargument",
        ],
        antwoord=3,
        uitleg="De overheid wil de gezondheid van de consumenten beschermen: het gezondheidsargument.",
    ),
    dict(
        type="meerkeuze",
        vraag="Welke belemmeringen zijn tarifair? Duid alle juiste antwoorden aan.",
        opties=[
            "invoerrechten of douanerechten",
            "exportsubsidies",
            "een importquotum",
            "een embargo",
            "productsubsidies",
        ],
        antwoord=[0, 1, 4],
        uitleg="Tarifaire belemmeringen werken via de prijs: een heffing of een subsidie. Quota en een embargo beperken rechtstreeks de hoeveelheid.",
    ),
    dict(
        type="meerkeuze",
        vraag="Wat is een invoerrecht?",
        opties=[
            "een verbod om een product uit een bepaald land in te voeren",
            "een vergunning die een bedrijf nodig heeft om te mogen uitvoeren",
            "een belasting op goederen die het land binnenkomen",
            "een maximum op de hoeveelheid die je mag invoeren",
        ],
        antwoord=2,
        uitleg="Een invoerrecht of douanerecht is een belasting op import. Ingevoerde producten worden er duurder door.",
    ),
    dict(
        type="waarofniet",
        vraag="Een exportsubsidie maakt de producten van een land goedkoper op de buitenlandse markt.",
        antwoord=True,
        uitleg="De overheid betaalt de producent een bedrag per uitgevoerd product, zodat hij in het buitenland lager kan prijzen.",
    ),
    dict(
        type="meerkeuze",
        vraag="Hoe beschermt een productsubsidie de binnenlandse producenten tegen buitenlandse concurrentie?",
        opties=[
            "de overheid betaalt een deel van hun kosten",
            "de overheid verbiedt de verkoop van buitenlandse producten in de winkels",
            "de overheid legt een belasting op elk ingevoerd product",
            "de overheid koopt alle buitenlandse producten op en vernietigt ze",
        ],
        antwoord=0,
        uitleg="Met de subsidie kunnen de eigen producenten tegen een lagere prijs aanbieden en beter concurreren met import.",
    ),
    dict(
        type="meerkeuze",
        vraag="Wat is een importquotum?",
        opties=[
            "een belasting van een vast percentage op elk ingevoerd product",
            "een maximale hoeveelheid die het land mag binnenkomen",
            "een minimale hoeveelheid die elk land elk jaar verplicht moet invoeren",
            "een subsidie voor bedrijven die veel invoeren",
        ],
        antwoord=1,
        uitleg="Bij een importquotum mag er maar een beperkte hoeveelheid ingevoerd worden, bijvoorbeeld 10 000 ton per jaar.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een land laat zijn boeren maar een beperkte hoeveelheid rijst uitvoeren, zodat er genoeg rijst blijft voor de eigen bevolking. Welke belemmering is dat?",
        opties=[
            "een importquotum",
            "een exportsubsidie",
            "een invoerrecht",
            "een exportquotum",
        ],
        antwoord=3,
        uitleg="Een exportquotum beperkt de hoeveelheid die het land mag uitvoeren.",
    ),
    dict(
        type="meerkeuze",
        vraag="Wat is een embargo?",
        opties=[
            "een verbod op handel met een bepaald land",
            "een belasting op producten uit landen buiten de EU",
            "een afspraak tussen landen om invoerrechten af te schaffen",
            "een maximum op de prijs van alle ingevoerde producten in de winkel",
        ],
        antwoord=0,
        uitleg="Een embargo verbiedt de handel, vaak om politieke redenen, zoals de sancties tegen Rusland sinds 2022.",
    ),
    dict(
        type="waarofniet",
        vraag="Strenge veiligheidsnormen en ingewikkelde papieren voor ingevoerde speelgoedauto's zijn een tarifaire belemmering.",
        antwoord=False,
        uitleg="Het zijn administratieve en technische vereisten. Die horen bij de niet-tarifaire belemmeringen, want er komt geen heffing aan te pas.",
    ),
    dict(
        type="waarofniet",
        vraag="Een invoerrecht levert de overheid inkomsten op, een importquotum niet.",
        antwoord=True,
        uitleg="Bij een invoerrecht int de overheid een bedrag per ingevoerd product. Bij een quotum gaat de hogere prijs naar de verkopers die mogen invoeren.",
    ),
    dict(
        type="waarofniet",
        vraag="Bij een embargo stijgt de handel met het getroffen land.",
        antwoord=False,
        uitleg="Een embargo verbiedt de handel, dus die valt stil of daalt sterk.",
    ),
    dict(
        type="meerkeuze",
        vraag="Welke belemmeringen zijn niet-tarifair? Duid alle juiste antwoorden aan.",
        opties=[
            "een exportquotum",
            "verplichte etiketten in de taal van het land",
            "een douanerecht van 10 %",
            "een embargo",
        ],
        antwoord=[0, 1, 3],
        uitleg="Een douanerecht is een heffing en dus tarifair. De andere maatregelen beperken de handel zonder heffing.",
    ),
    dict(
        type="invultekst",
        vraag="Een Chinese fiets kost 200 euro. België heft een invoerrecht van 15 %. Hoeveel euro kost de fiets na het invoerrecht?",
        antwoord=["230", "230 euro"],
        uitleg="15 % van 200 is 30. 200 + 30 = 230 euro.",
    ),
    dict(
        type="waarofniet",
        vraag="Het tewerkstellingsargument gaat ervan uit dat goedkope import banen in het eigen land kan kosten.",
        antwoord=True,
        uitleg="Wie minder buitenlandse producten koopt, koopt meer bij de eigen producenten. Zo hoopt de overheid banen te redden.",
    ),
    dict(
        type="waarofniet",
        vraag="Het vergeldingsargument draait om de bescherming van de gezondheid van de consument.",
        antwoord=False,
        uitleg="Vergelding is een antwoord op de handelsbelemmeringen van een ander land. De gezondheid is het gezondheidsargument.",
    ),
]

DEEL2 = [
    dict(
        type="invultekst",
        vraag=MARKT + "Hoeveel duizend fietsen vragen de Belgen bij de wereldprijs van 40?",
        antwoord="60",
        uitleg="Qv = 100 − 40 = 60.",
    ),
    dict(
        type="invultekst",
        vraag=MARKT + "Hoeveel duizend fietsen bieden de Belgische producenten aan bij de wereldprijs van 40?",
        antwoord="20",
        uitleg="Qa = 40 − 20 = 20.",
    ),
    dict(
        type="invultekst",
        vraag=MARKT + "Hoeveel duizend fietsen voert België in bij de wereldprijs?",
        antwoord="40",
        uitleg="De invoer is het verschil tussen vraag en binnenlands aanbod: 60 − 20 = 40.",
    ),
    dict(
        type="invultekst",
        vraag=MARKT + "België heft een invoerrecht van 10 per fiets. Hoeveel duizend fietsen voert België nu nog in?",
        antwoord="20",
        uitleg="De prijs wordt 40 + 10 = 50. Dan is Qv = 50 en Qa = 30. De invoer daalt tot 50 − 30 = 20.",
    ),
    dict(
        type="invultekst",
        vraag=MARKT + "België heft een invoerrecht van 10 per fiets. Hoeveel ontvangt de overheid, in tientallen euro maal duizend?",
        antwoord="200",
        uitleg="Bij een prijs van 50 is de invoer 20. De overheid ontvangt 10 per ingevoerde fiets: 10 · 20 = 200.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een importerend land heft een invoerrecht. Wat gebeurt er op de binnenlandse markt?",
        opties=[
            "de prijs daalt en de binnenlandse producenten bieden minder aan",
            "de prijs stijgt en de binnenlandse producenten bieden meer aan",
            "de prijs blijft gelijk, want de buitenlandse producent betaalt het recht",
            "de prijs stijgt en de consumenten vragen meer",
        ],
        antwoord=1,
        uitleg="De binnenlandse prijs stijgt met het invoerrecht. Bij die hogere prijs bieden de eigen producenten meer aan en vragen de consumenten minder.",
    ),
    dict(
        type="meerkeuze",
        vraag="Wie wint en wie verliest in het importerende land bij een invoerrecht? Duid alle juiste antwoorden aan.",
        opties=[
            "de binnenlandse producenten winnen producentensurplus",
            "de overheid krijgt inkomsten uit het invoerrecht",
            "de consumenten winnen consumentensurplus",
            "de consumenten verliezen consumentensurplus",
        ],
        antwoord=[0, 1, 3],
        uitleg="De hogere prijs is goed voor de eigen producenten en de overheid int het recht. De consumenten betalen meer en kopen minder.",
    ),
    dict(
        type="waarofniet",
        vraag="Een invoerrecht zorgt in het importerende land voor een welvaartsverlies, omdat het verlies van de consumenten groter is dan de winst van producenten en overheid samen.",
        antwoord=True,
        uitleg="In de grafiek blijven er twee driehoekjes over die niemand wint: het welvaartsverlies of deadweight loss.",
    ),
    dict(
        type="meerkeuze",
        vraag="Waaruit bestaat het welvaartsverlies van een invoerrecht in de grafiek?",
        opties=[
            "uit de rechthoek met de opbrengst van het invoerrecht",
            "uit het hele consumentensurplus na de maatregel",
            "uit de extra winst van de binnenlandse producenten bij de hogere prijs",
            "uit twee driehoekjes naast die rechthoek",
        ],
        antwoord=3,
        uitleg="Eén driehoekje komt door te dure binnenlandse productie, het andere door consumenten die niet meer kopen.",
    ),
    dict(
        type="meerkeuze",
        vraag="Een importquotum en een invoerrecht doen de binnenlandse prijs evenveel stijgen. Wat is het grote verschil?",
        opties=[
            "bij het quotum stijgt de invoer, bij het invoerrecht daalt ze",
            "bij het quotum winnen de consumenten, bij het invoerrecht verliezen ze",
            "bij het quotum krijgt de overheid geen inkomsten",
            "bij het quotum daalt het binnenlandse aanbod",
        ],
        antwoord=2,
        uitleg="Het stuk dat bij een invoerrecht naar de overheid gaat, gaat bij een quotum naar de importeurs of de buitenlandse verkopers, die duurder kunnen verkopen.",
    ),
    dict(
        type="meerkeuze",
        vraag="De VS heffen een hoog invoerrecht op Europese kaas. Wat gebeurt er in het exporterende land, op de Europese kaasmarkt?",
        opties=[
            "de export daalt en de prijs in Europa zakt",
            "de export stijgt, want Amerikanen willen nog meer Europese kaas",
            "de prijs in Europa stijgt, want er wordt minder kaas gemaakt",
            "er verandert niets, want enkel de Amerikanen betalen het recht",
        ],
        antwoord=0,
        uitleg="Europese kaas wordt duurder in de VS, dus de vraag uit de VS daalt. De Europese producenten verkopen minder en de prijs zakt.",
    ),
    dict(
        type="waarofniet",
        vraag="Bij een exportsubsidie betalen de consumenten in het exporterende land vaak een hogere prijs.",
        antwoord=True,
        uitleg="Uitvoeren levert de producenten meer op, dus ze verkopen liever in het buitenland. Op de binnenlandse markt stijgt dan de prijs.",
    ),
    dict(
        type="waarofniet",
        vraag="Een invoerrecht doet het binnenlandse aanbod in het importerende land dalen.",
        antwoord=False,
        uitleg="Door de hogere prijs bieden de eigen producenten juist meer aan. De invoer daalt.",
    ),
    dict(
        type="meerkeuze",
        vraag="Welk land wint vooral bij een importquotum op Japanse auto's in Europa?",
        opties=[
            "de Europese consumenten, die meer keuze krijgen",
            "de Europese overheden, die meer belastingen innen",
            "de Japanse fabrieken, die meer auto's kunnen verkopen",
            "de Europese autobouwers",
        ],
        antwoord=3,
        uitleg="Er komen minder Japanse auto's binnen. De Europese producenten verkopen meer en tegen een hogere prijs.",
    ),
    dict(
        type="meerkeuze",
        vraag="Hoe bouwen landen protectionisme af?",
        opties=[
            "door elk jaar hun invoerrechten te verhogen",
            "door samenwerkingsverbanden tussen landen",
            "door een embargo op al hun buurlanden af te kondigen",
            "door hun eigen munt bewust te laten zakken tegenover de dollar",
        ],
        antwoord=1,
        uitleg="In een samenwerkingsverband schaffen de landen onderling de handelsbelemmeringen af, stap voor stap tot een gemeenschappelijke markt of meer.",
    ),
    dict(
        type="meerkeuze",
        vraag="Welke internationale organisatie onderhandelt wereldwijd over het afbouwen van handelsbelemmeringen?",
        opties=[
            "de Europese Centrale Bank",
            "de Wereldgezondheidsorganisatie",
            "de Wereldhandelsorganisatie (WTO)",
            "de Navo",
        ],
        antwoord=2,
        uitleg="De WTO maakt afspraken over vrijhandel en beslecht handelsconflicten tussen landen.",
    ),
    dict(
        type="waarofniet",
        vraag="Binnen een douane-unie heft elke lidstaat zelf invoerrechten op producten van de andere leden.",
        antwoord=False,
        uitleg="Onderling vallen de invoerrechten weg, en naar buiten gebruiken ze samen één tarief.",
    ),
    dict(
        type="waarofniet",
        vraag="Een vergeldingsmaatregel van een ander land kan de export van het land dat eerst belemmeringen invoerde doen dalen.",
        antwoord=True,
        uitleg="Zo ontstaat een handelsoorlog: beide landen verkopen minder aan elkaar.",
    ),
    dict(
        type="meerkeuze",
        vraag="Waarom zijn veel economen kritisch over protectionisme?",
        opties=[
            "omdat de binnenlandse producenten er altijd door verliezen",
            "omdat het de prijzen voor consumenten doet dalen",
            "omdat het de overheid geen enkele inkomsten oplevert",
            "omdat het een welvaartsverlies geeft",
        ],
        antwoord=3,
        uitleg="Handelsbelemmeringen beschermen enkele producenten, maar maken producten duurder en doen de totale welvaart dalen.",
    ),
    dict(
        type="waarofniet",
        vraag="Het zelfvoorzieningsargument gaat vooral over luxegoederen, zoals parfum en juwelen.",
        antwoord=False,
        uitleg="Het gaat om goederen die een land in een crisis nodig heeft, zoals voedsel, energie en medicijnen.",
    ),
]
