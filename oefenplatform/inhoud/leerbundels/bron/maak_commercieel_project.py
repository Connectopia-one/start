# -*- coding: utf-8 -*-
"""Leerbundels en oefenbundels voor commercieel project in 🌍 Beyond dubbele
finaliteit (commerciële organisatie). Vakfiche 2027_commercieel_project_3DU.

Zeven eigen hoofdstukken: vijf over het ERP-pakket Odoo en twee over Word en
Excel voor gevorderden. De hoofdstukken Tekstverwerking met Word, Het
rekenblad Excel en Presenteren met PowerPoint lenen de bundel van
samenleving en economie (Beyond doorstroom), zie lib/leerbundel.ts.
Vragen: ../../beyond-dubbele-finaliteit/bron/cp_*.py.

Bronnen: Odoo-documentatie (odoo.com/documentation: Verkoop, CRM, Voorraad,
Facturatie); Lift 5-6 D/A en A - Odoo (Van In); support.microsoft.com/nl-nl;
Wetboek van economisch recht, boek VI en boek XIX (FOD Economie); Net
Promoter Score (Reichheld, Bain & Company, 2003); Customer Effort Score
(Dixon e.a., 2010).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import bundel

VAK = "Commercieel project"
DF = "🌍 Beyond dubbele finaliteit — 5de en 6de middelbaar"
tabel = bundel.tabel
EIND = "-beyond-dubbele-finaliteit"

ERP = "het-erp-pakket-odoo-en-informatie-voor-de-klant" + EIND
DOC = "klantenfiches-en-verkoopdocumenten-in-odoo" + EIND
CRM = "crm-leads-en-de-verkooppijplijn" + EIND
DEB = "debiteurenbeheer-klachten-en-dienst-na-verkoop" + EIND
KT = "klanttevredenheid-meten-en-communicatiekanalen-opvolgen" + EIND
WORD = "word-voor-gevorderden-secties-inhoudsopgave-noten-en-samenvoegen" + EIND
EXCEL = "excel-voor-gevorderden-functies-validatie-en-draaitabellen" + EIND

ODOO_ZELF = ("Oefen ook in Odoo zelf. Op odoo.com kan je gratis een proefversie starten. "
             "Probeer de stappen uit deze bundel daar uit.")

HOE = ["Schrijf met potlood, dan kan je gerust iets uitgommen en opnieuw proberen.",
       "Leg bij een open vraag altijd uit waarom, niet alleen wat.",
       "Het antwoordblad zit achteraan. Scheur het eraf voor je begint."]

BUNDELS = {
    ERP: dict(
        vak=VAK, niveau=DF, titel="Het ERP-pakket Odoo en informatie voor de klant",
        onder="Wat een ERP-systeem is, en hoe je in Odoo de informatie vindt die een klant vraagt.",
        secties=[
            dict(kop="Wat is een ERP?", blokken=[
                ("p", "ERP staat voor <strong>enterprise resource planning</strong>. Een ERP-systeem is één softwarepakket dat alle bedrijfsprocessen verbindt: verkoop, aankoop, voorraad, boekhouding en klantenrelaties. "
                      "Alle afdelingen werken met <strong>één gemeenschappelijke databank</strong>."),
                ("kader", tabel(["voordelen", "nadelen"],
                                [["gegevens maar één keer invoeren, minder tikfouten", "de invoering kost veel geld en tijd"],
                                 ["alle afdelingen zien dezelfde, actuele gegevens", "het personeel heeft opleiding nodig"],
                                 ["snelle rapporten en overzichten", "de onderneming wordt afhankelijk van één leverancier"]])),
                ("p", "<strong>Odoo</strong> is een ERP-pakket met modules die je naar behoefte aanzet, zoals Contacten, Verkoop, CRM, Voorraad en Facturatie."),
            ]),
            dict(kop="Informatie voor de klant", blokken=[
                ("kader", tabel(["technische informatie", "commerciële informatie"],
                                [["modellen, afmetingen, gewicht", "prijs"],
                                 ["materiaal", "levertermijn en beschikbaarheid"],
                                 ["werking en gebruik", "ruil-, retour- en garantiebepalingen"]])),
                ("kader", tabel(["de klant vraagt …", "je kijkt in …"],
                                [["hoe groot, hoe zwaar, waaruit gemaakt", "de productfiche"],
                                 ["of het op voorraad is", "de module Voorraad of de productfiche"],
                                 ["of zijn bestelling al vertrokken is", "de levering bij zijn verkooporder"],
                                 ["welk adres jullie van hem hebben", "de klantenfiche"]])),
                ("p", "Een <strong>prospect</strong> is een mogelijke klant die nog niets kocht. Met juiste en volledige informatie win je klanten en houd je ze."),
                ("weetje", ODOO_ZELF),
            ]),
        ],
        onthoud=["ERP = één pakket, één databank, alle afdelingen.",
                 "Voordeel: één keer invoeren. Nadeel: duur en afhankelijk van één leverancier.",
                 "Technisch = het product zelf. Commercieel = de afspraken bij de verkoop.",
                 "Vraag eerst waarvoor de klant het product nodig heeft, zoek dan op."],
    ),
    DOC: dict(
        vak=VAK, niveau=DF, titel="Klantenfiches en verkoopdocumenten in Odoo",
        onder="Van klantenfiche tot creditnota: de documenten van een verkoop, met kortingen en leveringskosten.",
        secties=[
            dict(kop="De klantenfiche", blokken=[
                ("p", "Op een klantenfiche staan naam en adres, btw-nummer, contactpersonen, leverings- en factuuradres, betalingscondities en interne notities. "
                      "Een nieuwe klant maak je aan via Contacten of rechtstreeks vanuit een offerte. Een wachtwoord of pincode vraag je nooit."),
            ]),
            dict(kop="De documenten na elkaar", blokken=[
                ("kader", tabel(["document", "wat", "in Odoo"],
                                [["offerte", "prijsvoorstel aan de klant", "module Verkoop, je kan ze nog aanpassen"],
                                 ["verkooporder en orderbevestiging", "de bestelling is aanvaard", "na bevestigen van de offerte"],
                                 ["leveringsbon", "gaat mee met de goederen", "levering valideren in Voorraad"],
                                 ["factuur", "vraagt de betaling", "maken vanuit de verkooporder, dan bevestigen"],
                                 ["creditnota", "draait een factuur geheel of deels terug", "bij retour of een fout op een geboekte factuur"]])),
                ("p", "Een <strong>backorder</strong> is het deel van een levering dat later volgt, omdat niet alles op voorraad is. Een geboekte factuur wis je nooit: je corrigeert met een creditnota."),
            ]),
            dict(kop="Kortingen en kosten", blokken=[
                ("kader", tabel(["", "wanneer", "voorbeeld"],
                                [["handelskorting", "voor de klant of de hoeveelheid", "10 % voor 50 stuks"],
                                 ["betalingskorting", "als de klant snel betaalt", "2 % bij betaling binnen 8 dagen"],
                                 ["leveringskosten", "aparte lijn op offerte en factuur", "40 euro + btw"]])),
                ("p", "Voorbeeld: 4 kasten van 250 euro = 1 000 euro. Min 10 % handelskorting = 900 euro. Plus 40 euro levering = 940 euro. Plus 21 % btw = 1 137,40 euro."),
            ]),
            dict(kop="Meer verkopen, goed verkopen", blokken=[
                ("p", "Is een artikel niet op voorraad, stel dan een <strong>alternatief</strong> voor. Met <strong>cross-selling</strong> bied je iets aanvullends aan (een hoes bij een laptop), met <strong>upselling</strong> een beter model. "
                      "Je kan ook bijkomende diensten aanbieden, zoals een onderhoudscontract of een verzekering. Controleer elk document voor je het via een zakelijke mail verstuurt."),
                ("weetje", ODOO_ZELF),
            ]),
        ],
        onthoud=["Offerte → verkooporder → leveringsbon → factuur → (creditnota).",
                 "Handelskorting = klant of hoeveelheid. Betalingskorting = snel betalen.",
                 "Backorder = de rest volgt later.",
                 "Een geboekte factuur corrigeer je met een creditnota."],
    ),
    CRM: dict(
        vak=VAK, niveau=DF, titel="CRM: leads en de verkooppijplijn",
        onder="Hoe je in Odoo verkoopkansen aanmaakt, opvolgt en afsluit.",
        secties=[
            dict(kop="Leads aanmaken", blokken=[
                ("p", "CRM staat voor <strong>customer relationship management</strong>. Een <strong>lead</strong> of verkoopkans is een mogelijke verkoop. Je maakt leads voor bestaande klanten en voor nieuwe contacten."),
                ("kader", tabel(["stap", "wat je doet"],
                                [["1", "bestaande klant selecteren, of de bedrijfsgegevens van het nieuwe contact toevoegen"],
                                 ["2", "de lead een gepaste naam geven, zoals 'Gemeente Alken - 40 bureaustoelen'"],
                                 ["3", "de verwachte omzet berekenen en invullen"],
                                 ["4", "de prioriteit instellen met sterren"],
                                 ["5", "een activiteit inplannen: herinnering, belafspraak, mail"]])),
            ]),
            dict(kop="De pijplijn", blokken=[
                ("p", "De standaardfasen zijn <strong>Nieuw, Gekwalificeerd, Voorstel, Gewonnen</strong>. Je sleept een lead naar de volgende kolom. Een activiteit die te laat is, staat in het rood."),
                ("p", "Via de <strong>chatter</strong> stuur je een bericht aan de klant (bijvoorbeeld extra korting, een welkomstgeschenk, een uitnodiging) of log je een interne notitie voor collega's."),
                ("kader", tabel(["situatie", "wat je doet"],
                                [["de klant bestelt", "lead op gewonnen zetten en omzetten in een offerte"],
                                 ["de klant kiest een concurrent", "lead op verloren zetten, met een reden"],
                                 ["een verloren klant toont weer interesse", "de verloren lead herstellen"]])),
            ]),
            dict(kop="Prognose", blokken=[
                ("p", "Gewogen omzet = verwachte omzet · kans. Een lead van 8 000 euro met 25 % kans weegt voor 2 000 euro. Het CRM-dashboard toont zo de prognose per lead en per fase, en welke taken prioritair zijn."),
                ("weetje", ODOO_ZELF),
            ]),
        ],
        onthoud=["Nieuw → Gekwalificeerd → Voorstel → Gewonnen.",
                 "Bericht = naar de klant. Notitie = intern.",
                 "Verloren altijd met een reden; herstellen kan.",
                 "Gewogen omzet = verwachte omzet · kans."],
    ),
    DEB: dict(
        vak=VAK, niveau=DF, titel="Debiteurenbeheer, klachten en dienst na verkoop",
        onder="Betalingen opvolgen, klachten oplossen en de klant helpen na de aankoop.",
        secties=[
            dict(kop="Debiteurenbeheer", blokken=[
                ("p", "Een <strong>debiteur</strong> is een klant die nog moet betalen. Je kijkt welke vorderingen openstaan, welke vervallen zijn, en wat er in het contract afgesproken is."),
                ("kader", tabel(["stap", "toon"],
                                [["herinnering", "vriendelijk: factuurnummer, bedrag, vervaldag, nieuwe termijn"],
                                 ["aanmaning", "dringender, met de gevolgen als de klant niet betaalt"],
                                 ["dossier naar de bevoegde dienst", "juridische dienst, incassobureau of advocaat, volgens de procedure"]])),
                ("weetje", "Sinds 1 september 2023 moet de eerste herinnering aan een consument gratis zijn, met minstens 14 dagen om te betalen (boek XIX van het Wetboek van economisch recht)."),
                ("p", "Vervaldag berekenen: een factuur van 10 maart met 30 dagen termijn vervalt op 9 april (21 dagen in maart + 9 in april)."),
            ]),
            dict(kop="Klachten en dienst na verkoop", blokken=[
                ("kader", tabel(["", "wat", "regel"],
                                [["ruil", "ander product", "in een winkel een gunst van de verkoper, tenzij defect"],
                                 ["retour en herroeping", "terugsturen, geld terug", "bij online aankoop 14 kalenderdagen zonder reden"],
                                 ["garantie", "herstellen of vervangen, anders terugbetalen", "2 jaar wettelijke garantie op nieuwe goederen"]])),
                ("p", "Bij een klacht: luisteren, de klacht registreren, de voorwaarden controleren, een oplossing voorstellen en de klant op de hoogte houden. Service na verkoop is ook uitleg bij de ingebruikname, de bediening en onderhoud."),
            ]),
        ],
        onthoud=["Herinnering → aanmaning → bevoegde dienst.",
                 "Eerste herinnering aan een consument is gratis, minstens 14 dagen.",
                 "Herroeping online 14 dagen; garantie 2 jaar; ruilen in de winkel is een gunst.",
                 "Een klacht registreer je en volg je op tot ze opgelost is."],
    ),
    KT: dict(
        vak=VAK, niveau=DF, titel="Klanttevredenheid meten en communicatiekanalen opvolgen",
        onder="Vier maatstaven om tevredenheid te meten, en hoe je informatie op alle kanalen juist houdt.",
        secties=[
            dict(kop="Vier maatstaven", blokken=[
                ("kader", tabel(["maatstaf", "vraag of gegevens", "berekening"],
                                [["CSAT (klanttevredenheidsscore)", "Hoe tevreden bent u? (1 tot 5)", "antwoorden 4 of 5 / alle antwoorden · 100"],
                                 ["NPS (net promoter score)", "Hoe waarschijnlijk raadt u ons aan? (0 tot 10)", "% promotors (9-10) − % criticasters (0-6)"],
                                 ["CES (customer effort score)", "Hoeveel moeite moest u doen?", "som van de scores / aantal antwoorden"],
                                 ["KBP (klantenbehoudpercentage)", "klanten bij begin en einde, nieuwe klanten", "(einde − nieuwe) / begin · 100"]])),
                ("p", "Voorbeelden: 150 van 200 klanten geven 4 of 5: CSAT 75 %. 50 % promotors en 20 % criticasters: NPS +30. "
                      "400 klanten bij het begin, 420 op het einde waarvan 60 nieuwe: KBP (420 − 60) / 400 · 100 = 90 %."),
                ("weetje", "Bij de CES hangt het van de schaal af of een hoge score goed of slecht is. Lees altijd wat 1 en wat het hoogste cijfer betekent."),
            ]),
            dict(kop="Communicatiekanalen opvolgen", blokken=[
                ("p", "Digitaal: website, webshop, sociale media, nieuwsbrief. Niet-digitaal: folders, flyers, prijslijsten. Je controleert overal prijs, levertermijn en promoties, en vergelijkt met wat in het ERP staat."),
                ("p", "Klopt iets niet, dan formuleer je een zakelijk voorstel: wat staat er, wat klopt niet, wat stel je voor. Op reacties van klanten antwoord je kort, beleefd en met een volgende stap."),
            ]),
        ],
        onthoud=["CSAT = tevredenheid, NPS = aanbevelen, CES = moeite, KBP = trouw.",
                 "NPS: promotors 9-10, passieven 7-8, criticasters 0-6.",
                 "KBP: eerst de nieuwe klanten aftrekken.",
                 "Informatie moet op alle kanalen gelijk zijn."],
    ),
    WORD: dict(
        vak=VAK, niveau=DF, titel="Word voor gevorderden: secties, inhoudsopgave, noten en samenvoegen",
        onder="Wat je bovenop de basis van Word moet kunnen voor commerciële documenten.",
        secties=[
            dict(kop="Secties en kop- en voetteksten", blokken=[
                ("kader", tabel(["einde", "wat"],
                                [["pagina-einde", "nieuwe pagina, verder alles hetzelfde"],
                                 ["sectie-einde (volgende pagina)", "nieuwe sectie op een nieuwe pagina, met eigen afdrukstand, marges en kop- en voettekst"],
                                 ["sectie-einde (doorlopend)", "nieuwe sectie op dezelfde pagina, bijvoorbeeld voor kolommen"],
                                 ["kolomeinde", "de tekst gaat verder in de volgende kolom"]])),
                ("p", "Zet <strong>Koppeling naar vorige</strong> uit om per sectie een andere kop- of voettekst te maken. Met <strong>Eerste pagina afwijkend</strong> heeft het voorblad geen kop- of voettekst. Velden zoals het paginanummer of de bestandsnaam vult Word zelf in."),
            ]),
            dict(kop="Inhoudsopgave, noten, bijschriften en index", blokken=[
                ("kader", tabel(["functie", "hoe"],
                                [["automatische inhoudsopgave", "titels opmaken met Kop 1, Kop 2 … en achteraf bijwerken"],
                                 ["voetnoot / eindnoot", "onderaan de pagina / achteraan het document of de sectie, automatisch genummerd"],
                                 ["bijschrift", "'Figuur 1' of 'Tabel 2' bij een afbeelding of tabel"],
                                 ["index", "eerst items markeren, dan de index achteraan invoegen"]])),
                ("p", "Werk met <strong>stijlen</strong>: wijzig je een stijl, dan verandert alle tekst met die stijl mee. Een <strong>sjabloon</strong> (.dotx) is de basis voor nieuwe documenten in de huisstijl."),
            ]),
            dict(kop="Afdruk samenvoegen", blokken=[
                ("p", "Voor brieven, bulkmails, etiketten of enveloppen met gegevens uit een lijst: kies het soort document, selecteer de gegevensbron (bijvoorbeeld een rekenblad met kolomnamen in de eerste rij), voeg samenvoegvelden zoals «Naam» in, bekijk een voorbeeld en voltooi de samenvoeging. Je kan de lijst filteren."),
                ("weetje", "Werk nauwkeurig en milieubewust: duidelijke bestandsnamen volgens de afspraken van het bedrijf, en dubbelzijdig afdrukken met weinig inkt."),
            ]),
        ],
        onthoud=["Andere afdrukstand of koptekst? Sectie-einde.",
                 "Inhoudsopgave leest de kopstijlen; bijwerken na wijzigingen.",
                 "Voetnoot onderaan de pagina, eindnoot achteraan.",
                 "Samenvoegen: hoofddocument + gegevensbron + samenvoegvelden."],
    ),
    EXCEL: dict(
        vak=VAK, niveau=DF, titel="Excel voor gevorderden: functies, validatie en draaitabellen",
        onder="De functies, instellingen en draaitabellen die je bovenop de basis van Excel nodig hebt.",
        secties=[
            dict(kop="Functies", blokken=[
                ("kader", tabel(["functie", "doet", "voorbeeld"],
                                [["AANTAL / AANTALARG", "cellen met een getal / alle niet-lege cellen", "=AANTALARG(B2:B50)"],
                                 ["AANTAL.ALS", "telt cellen die aan een voorwaarde voldoen", "=AANTAL.ALS(D2:D101;\"open\")"],
                                 ["SOM.ALS", "telt waarden op als de rij aan een voorwaarde voldoet", "=SOM.ALS(D2:D101;\"open\";C2:C101)"],
                                 ["ALS", "toont iets anders naargelang een voorwaarde", "=ALS(B2>=500;\"gratis\";\"10 euro\")"],
                                 ["AFRONDEN, PRODUCT", "afronden op decimalen, vermenigvuldigen", "=AFRONDEN(A1;2)"],
                                 ["VANDAAG, NU", "datum van vandaag, datum en tijd", "=VANDAAG()-A2 = dagen sinds A2"],
                                 ["DAG, MAAND, JAAR, UUR, WEEKNUMMER", "deel van een datum of tijd", "=MAAND(A2)"],
                                 ["VERT.ZOEKEN / HORIZ.ZOEKEN", "opzoeken in de eerste kolom / de eerste rij", "=VERT.ZOEKEN(A5;Producten!A:C;3;ONWAAR)"]])),
                ("p", "Adressering: B2 is relatief, $B$2 absoluut, $B2 en B$2 gemengd. Met F4 wissel je. Naar een ander werkblad verwijs je met Werkblad!Cel, zoals Prijzen!B3. Een bereik kan een naam krijgen, zoals btw_tarief."),
            ]),
            dict(kop="Invoer, beveiliging en afdrukken", blokken=[
                ("kader", tabel(["functie", "waarvoor"],
                                [["gegevensvalidatie", "enkel bepaalde waarden toelaten, of een keuzelijst (toestaan: Lijst)"],
                                 ["blad beveiligen", "eerst invulcellen ontgrendelen, dan het blad beveiligen"],
                                 ["titels blokkeren", "kolomkoppen blijven zichtbaar bij scrollen"],
                                 ["titels afdrukken", "kolomkoppen op elke afgedrukte pagina"],
                                 ["transponeren", "rijen worden kolommen (Plakken speciaal)"],
                                 ["sorteren op meerdere niveaus", "bijvoorbeeld eerst regio, dan omzet"]])),
            ]),
            dict(kop="Draaitabellen", blokken=[
                ("p", "Een <strong>draaitabel</strong> vat een grote lijst snel samen. Sleep velden naar Rijen, Kolommen, Waarden en Filters. In de waardeveldinstellingen kies je som, aantal of gemiddelde. "
                      "Datums kan je groeperen per maand, kwartaal of jaar. Met een <strong>slicer</strong> filter je met één klik. Een draaigrafiek toont dezelfde gegevens. Verandert de bronlijst, dan vernieuw je de draaitabel."),
                ("p", "Een gekoppelde grafiek in Word of PowerPoint volgt het rekenblad; een ingesloten grafiek is een vaste kopie."),
            ]),
        ],
        onthoud=["AANTAL telt getallen, AANTALARG alle gevulde cellen.",
                 "SOM.ALS(voorwaardebereik;voorwaarde;optelbereik).",
                 "VERT.ZOEKEN met ONWAAR = exact.",
                 "Draaitabel: Rijen, Kolommen, Waarden, Filters; vernieuwen na wijzigingen."],
    ),
}

OEFENBUNDELS = {
    "oefenbundel-" + ERP: dict(
        vak=VAK, niveau=DF, titel="Het ERP-pakket Odoo en informatie voor de klant",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Technisch of commercieel?", opdracht="Vul in.", oefeningen=[
                ("rij", [("het gewicht van een fiets", "technisch"), ("de levertermijn", "commercieel"),
                         ("de retourbepalingen", "commercieel"), ("hoe je het toestel aanzet", "technisch")], "Vul in.", "150px")]),
            dict(kop="Waar zoek je het?", opdracht="Productfiche, klantenfiche of levering?", oefeningen=[
                ("rij", [("de afmetingen van een kast", "productfiche"), ("het factuuradres van de klant", "klantenfiche"),
                         ("is mijn pakket al vertrokken?", "levering")], "Vul in.", "150px")]),
            dict(kop="Juist of fout?", opdracht="Kruis aan.", oefeningen=[
                ("waar", "In een ERP voer je een klant maar één keer in.", True),
                ("waar", "Een prospect heeft al iets gekocht.", False),
                ("waar", "De invoering van een ERP kost geld en opleiding.", True)]),
            dict(kop="Denk na", opdracht="Antwoord in een paar zinnen.", oefeningen=[
                ("open", "Geef twee voordelen en één nadeel van een ERP-systeem.", "Voordelen: gegevens één keer invoeren, iedereen ziet dezelfde gegevens, snelle rapporten. Nadeel: duur, opleiding nodig, afhankelijk van één leverancier.", 3)]),
        ],
    ),
    "oefenbundel-" + DOC: dict(
        vak=VAK, niveau=DF, titel="Klantenfiches en verkoopdocumenten in Odoo",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Welk document?", opdracht="Vul in.", oefeningen=[
                ("rij", [("prijsvoorstel", "offerte"), ("gaat mee met de goederen", "leveringsbon"),
                         ("draait een factuur terug", "creditnota"), ("de rest volgt later", "backorder")], "Vul in.", "150px")]),
            dict(kop="Rekenen", opdracht="Reken uit.", oefeningen=[
                ("open", "6 stoelen van 120 euro zonder btw, 5 % handelskorting, 30 euro leveringskosten. Hoeveel is het totaal zonder btw? En met 21 % btw?", "720 − 36 = 684; + 30 = 714 euro. Met btw: 863,94 euro.", 2),
                ("open", "Een factuur van 1 500 euro zonder btw, 2 % betalingskorting binnen 8 dagen. Hoeveel betaalt de klant zonder btw als hij op tijd betaalt?", "1 500 − 30 = 1 470 euro.", 1),
                ("open", "De klant bestelt 40 stuks, er zijn er 25 op voorraad. Hoeveel staan er in de backorder?", "15.", 1)]),
            dict(kop="Cross-selling of upselling?", opdracht="Vul in.", oefeningen=[
                ("rij", [("muis bij een laptop", "cross-selling"), ("duurder model met meer geheugen", "upselling"),
                         ("tonerpatronen bij een printer", "cross-selling")], "Vul in.", "150px")]),
        ],
    ),
    "oefenbundel-" + CRM: dict(
        vak=VAK, niveau=DF, titel="CRM: leads en de verkooppijplijn",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="In welke fase?", opdracht="Nieuw, Gekwalificeerd, Voorstel of Gewonnen?", oefeningen=[
                ("rij", [("contact op een beurs", "Nieuw"), ("echte interesse en budget", "Gekwalificeerd"),
                         ("offerte verstuurd", "Voorstel"), ("klant bestelt", "Gewonnen")], "Vul in.", "150px")]),
            dict(kop="Gewogen omzet", opdracht="Reken uit.", oefeningen=[
                ("open", "Verwachte omzet 12 000 euro, kans 25 %.", "3 000 euro.", 1),
                ("open", "Verwachte omzet 5 000 euro, kans 60 %.", "3 000 euro.", 1),
                ("open", "Gewogen omzet 1 800 euro, verwachte omzet 6 000 euro. Hoeveel procent kans?", "30 %.", 1)]),
            dict(kop="Bericht of notitie?", opdracht="Vul in.", oefeningen=[
                ("rij", [("uitnodiging voor de opendeurdag", "bericht"), ("klant belt liefst na 14 uur", "notitie"),
                         ("extra korting van 5 %", "bericht")], "Vul in.", "150px")]),
        ],
    ),
    "oefenbundel-" + DEB: dict(
        vak=VAK, niveau=DF, titel="Debiteurenbeheer, klachten en dienst na verkoop",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Vervaldagen", opdracht="Bereken de vervaldag.", oefeningen=[
                ("rij", [("5 januari + 30 dagen", "4 februari"), ("20 april + 30 dagen", "20 mei"), ("15 november + 30 dagen", "15 december")], "Vul in.", "150px")]),
            dict(kop="Welke stap?", opdracht="Herinnering, aanmaning of bevoegde dienst?", oefeningen=[
                ("rij", [("factuur net vervallen", "herinnering"), ("na een herinnering nog niet betaald", "aanmaning"),
                         ("na herinnering en aanmaning niets", "bevoegde dienst")], "Vul in.", "150px")]),
            dict(kop="Juist of fout?", opdracht="Kruis aan.", oefeningen=[
                ("waar", "De eerste herinnering aan een consument mag kosten aanrekenen.", False),
                ("waar", "Online gekocht: 14 dagen herroeping zonder reden.", True),
                ("waar", "Ruilen in een winkel is altijd een wettelijk recht.", False)]),
            dict(kop="Schrijf", opdracht="Antwoord in een paar zinnen.", oefeningen=[
                ("open", "Schrijf een korte, vriendelijke herinnering voor factuur 2027/088 van 242 euro, vervallen op 3 mei.", "Bijvoorbeeld: Beste klant, wellicht is het u ontgaan dat factuur 2027/088 van 242 euro, vervallen op 3 mei, nog openstaat. Wilt u ze binnen 14 dagen betalen? Met vriendelijke groeten.", 3)]),
        ],
    ),
    "oefenbundel-" + KT: dict(
        vak=VAK, niveau=DF, titel="Klanttevredenheid meten en communicatiekanalen opvolgen",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Bereken", opdracht="Reken uit.", oefeningen=[
                ("open", "CSAT: 160 klanten antwoorden, 120 geven 4 of 5 op 5.", "120 / 160 · 100 = 75 %.", 1),
                ("open", "NPS: 500 antwoorden, 250 promotors, 150 passieven, 100 criticasters.", "50 % − 20 % = +30.", 1),
                ("open", "CES op 1 tot 7: scores 2, 4, 3, 1, 5.", "15 / 5 = 3.", 1),
                ("open", "KBP: begin 600 klanten, einde 650, waarvan 110 nieuw.", "(650 − 110) / 600 · 100 = 90 %.", 1)]),
            dict(kop="Digitaal of niet-digitaal?", opdracht="Vul in.", oefeningen=[
                ("rij", [("webshop", "digitaal"), ("folder", "niet-digitaal"), ("Instagram", "digitaal"), ("prijslijst aan de toonbank", "niet-digitaal")], "Vul in.", "150px")]),
            dict(kop="Schrijf", opdracht="Antwoord zakelijk.", oefeningen=[
                ("open", "Een klant schrijft op Facebook dat de promotie in de folder niet klopt aan de kassa. Schrijf een reactie van twee zinnen.", "Bijvoorbeeld: Excuses voor de verwarring. Stuur ons uw kasticket in een privébericht, dan zoeken we het meteen uit en zorgen we voor een oplossing.", 2)]),
        ],
    ),
    "oefenbundel-" + WORD: dict(
        vak=VAK, niveau=DF, titel="Word voor gevorderden: secties, inhoudsopgave, noten en samenvoegen",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Welke functie?", opdracht="Vul in.", oefeningen=[
                ("rij", [("één liggende pagina", "sectie-einden"), ("lijst van titels met paginanummers", "inhoudsopgave"),
                         ("'Figuur 1' onder een foto", "bijschrift"), ("200 brieven met elk een naam", "samenvoegen")], "Vul in.", "170px")]),
            dict(kop="Voetnoot of eindnoot?", opdracht="Vul in.", oefeningen=[
                ("rij", [("onderaan dezelfde pagina", "voetnoot"), ("achteraan het document", "eindnoot")], "Vul in.", "150px")]),
            dict(kop="Juist of fout?", opdracht="Kruis aan.", oefeningen=[
                ("waar", "Een index staat achteraan het document.", True),
                ("waar", "Bij samenvoegen typ je alle adressen in het hoofddocument.", False),
                ("waar", "Een doorlopend sectie-einde blijft op dezelfde pagina.", True)]),
            dict(kop="Leg uit", opdracht="Antwoord in een paar zinnen.", oefeningen=[
                ("open", "Hoe zorg je dat hoofdstuk 3 een andere voettekst heeft dan hoofdstuk 2?", "Een sectie-einde voor hoofdstuk 3 invoegen, in de voettekst van de nieuwe sectie Koppeling naar vorige uitzetten en de nieuwe tekst typen.", 2)]),
        ],
    ),
    "oefenbundel-" + EXCEL: dict(
        vak=VAK, niveau=DF, titel="Excel voor gevorderden: functies, validatie en draaitabellen",
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE,
        reeksen=[
            dict(kop="Wat geeft de formule?", opdracht="Vul in.", oefeningen=[
                ("rij", [("=AFRONDEN(7,846;1)", "7,8"), ("=PRODUCT(3;4;5)", "60"), ("=MAAND(\"14-08-2027\")", "8")], "Vul in.", "150px")]),
            dict(kop="Schrijf de formule", opdracht="Kolom B klant, kolom C bedrag, kolom D status (betaald of open), rij 2 tot 51.", oefeningen=[
                ("open", "Hoeveel facturen staan open?", "=AANTAL.ALS(D2:D51;\"open\")", 1),
                ("open", "Hoeveel euro staat open?", "=SOM.ALS(D2:D51;\"open\";C2:C51)", 1),
                ("open", "Zet in E2 'herinnering' als D2 open is, anders niets.", "=ALS(D2=\"open\";\"herinnering\";\"\")", 1)]),
            dict(kop="Draaitabel", opdracht="In welk vak sleep je het veld?", oefeningen=[
                ("rij", [("Verkoper (onder elkaar)", "Rijen"), ("Maand (naast elkaar)", "Kolommen"), ("Omzet (som)", "Waarden"), ("Regio (deel tonen)", "Filters")], "Vul in.", "150px")]),
        ],
    ),
}
