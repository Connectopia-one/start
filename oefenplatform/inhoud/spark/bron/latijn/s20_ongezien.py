# -*- coding: utf-8 -*-
from _b import *

TITEL = "Een ongeziene tekst aanpakken: Daedalus en Icarus"
BRON = EIGEN + " Naar de mythe die Ovidius vertelt in Metamorphoses VIII, 183-235."
INLEIDING = ("Waar gaat het over? Je krijgt een tekst die je nog nooit zag. Hoe pak je dat aan? In dit hoofdstuk oefen je de stappen, met een eenvoudige versie van een beroemde mythe: "
             "de uitvinder Daedalus en zijn zoon Icarus ontsnappen vliegend uit Kreta.")
UITLEG = ("Stap 1: voor je leest. Bekijk de titel, de inleiding en eventuele prenten. Welke namen zie je? Wat weet je er al over? Maak een verwachting.\n"
          "Stap 2: lees zin per zin. Zoek eerst de persoonsvorm en het onderwerp. Lees in leeseenheden en volg de Latijnse volgorde.\n"
          "Stap 3: verbanden. Let op signaalwoorden (itaque, sed, deinde, primo, mox) en verwijswoorden (eos, is, ibi). Naar wie of wat verwijzen ze?\n"
          "Stap 4: een woord dat je niet kent. Kijk naar woorden die erop lijken, in het Latijn of in een andere taal, en naar de zin errond. Gebruik de woordenlijst doelgericht.\n"
          "Stap 5: kies een passende vertaling. Een woord kan meer betekenissen hebben: kies wat in de zin past.\n"
          "Stap 6: kijk na of je het begrepen hebt. Kan je in één zin zeggen waarover het gaat? Vertalen is maar één manier om dat te tonen.")
TEKST = ("Daedalus erat faber Atheniensis. Cum filio Icaro in insula Creta habitabat. Rex Minos eos tenebat: e Creta fugere non poterant. "
         "Itaque Daedalus alas ex pennis et cera fecit. 'Mi fili,' inquit, 'noli volare prope solem! Cera enim calore liquescit.' "
         "Deinde pater et filius volaverunt. Primo Icarus patrem sequebatur. Sed mox, audacia laetus, altius volavit. "
         "Sol ceram mollivit; pennae deciderunt. Icarus in mare cecidit. Pater miser filium vocavit: 'Icare, ubi es?' Mare adhuc nomen Icari tenet.")
WOORDEN = Wl(
    ("faber", "de vakman, de uitvinder"),
    ("Atheniensis", "uit Athene"),
    ("insula", "het eiland"),
    ("tenebat", "hield vast, hield gevangen (tenere)"),
    ("alas", "van ala, de vleugel"),
    ("pennis", "van penna, de veer"),
    ("cera", "de was"),
    ("volare", "vliegen"),
    ("solem", "de zon (sol, solis)"),
    ("enim", "want"),
    ("calore", "door de warmte (calor)"),
    ("liquescit", "smelt (liquescere)"),
    ("mox", "weldra, al snel"),
    ("audacia", "door zijn durf, door overmoed"),
    ("altius", "hoger"),
    ("mollivit", "maakte zacht (mollire)"),
    ("deciderunt", "vielen naar beneden (decidere)"),
    ("mare", "de zee"),
    ("cecidit", "viel (cadere)"),
    ("ubi", "waar"),
    ("adhuc", "nog altijd"),
)
VRAGEN = [
    mk("Wat doe je best eerst bij een ongeziene tekst?", ["De titel en de inleiding lezen.", "Elk woord van de tekst opzoeken.", "Meteen de laatste zin vertalen.", "De tekst eerst hardop zingen."], 0,
       "Voor je begint, maak je een verwachting. Bij namen als Daedalus en Icarus denk je misschien al aan vleugels."),
    mk("Wat zoek je eerst in een Latijnse zin?", ["de persoonsvorm en het onderwerp", "het langste woord", "alle bijvoeglijke naamwoorden", "het eerste woord"], 0,
       "De persoonsvorm (vaak achteraan) en het onderwerp vormen het geraamte van de zin. Daarna voeg je de rest toe."),
    volgorde("Zet de stappen om een ongeziene tekst aan te pakken in een goede volgorde.",
             ["titel en inleiding lezen en een verwachting maken", "zin per zin persoonsvorm en onderwerp zoeken", "signaalwoorden en verwijswoorden volgen", "onbekende woorden afleiden of opzoeken", "nagaan of je de tekst in één zin kan samenvatten"],
             "Van groot naar klein en terug: eerst het geheel, dan de zinnen, dan opnieuw het geheel."),
    mk("Je kent het woord volare niet. Wat helpt je het best?", ["het Franse voler en de zin", "het Nederlandse woord vol", "het Engelse woord volume", "het Nederlandse woord vulkaan"], 0,
       "Het Franse voler betekent vliegen, en in de zin ervoor maakt Daedalus vleugels. Context en afleiding samen geven de betekenis."),
    mk("Naar wie verwijst eos in Rex Minos eos tenebat?", ["naar Daedalus en Icarus", "naar de vleugels", "naar de inwoners van Athene", "naar de veren en de was"], 0,
       "Eos is mannelijk meervoud accusatief: hen. In de zin ervoor staan Daedalus en zijn zoon."),
    mk("Welk verband toont itaque in Itaque Daedalus alas fecit?", ["gevolg: daarom", "tegenstelling: maar", "tijd: daarna", "reden: want"], 0,
       "Ze konden niet vluchten. Daarom maakte Daedalus vleugels."),
    mk("Waarom mocht Icarus niet dicht bij de zon vliegen?", ["De was zou dan smelten.", "De zon zou hem verblinden.", "De koning zou hem dan zien.", "De veren zouden vlam vatten."], 0,
       "Cera enim calore liquescit: want de was smelt door de warmte. Enim is een signaalwoord van reden."),
    tabel("Klopt dit volgens de tekst?",
          [("Daedalus kwam uit Athene.", J), ("Koning Minos hield hen gevangen op Kreta.", J), ("Icarus volgde eerst zijn vader.", J),
           ("Daedalus maakte de vleugels uit hout.", F), ("Icarus vloog lager dan zijn vader.", F), ("Daedalus viel in de zee.", F)],
          "De vleugels waren van veren en was. Icarus vloog hoger (altius). Het was Icarus die in de zee viel."),
    mk("Wat is het keerpunt in het verhaal?", ["Sed mox: Icarus vliegt hoger.", "Itaque: Daedalus maakt vleugels.", "Deinde: ze vliegen weg.", "Primo: Icarus volgt."], 0,
       "Sed geeft een tegenstelling: eerst volgde Icarus zijn vader, maar al snel vloog hij te hoog."),
    keuze("In audacia laetus is audacia een ablatief van [[*oorzaak: door zijn durf|plaats: in zijn durf|middel: met een durf]] en laetus hoort bij [[*Icarus|patrem|sol]].",
          "Icarus was blij door zijn overmoed. Laetus is nominatief mannelijk enkelvoud, net als Icarus."),
    mk("Wat betekent altius volavit?", ["hij vloog hoger", "hij vloog het hoogst", "hij vloog hoog", "hij vloog lager"], 0,
       "Altius is de vergrotende trap van het bijwoord alte (hoog): hoger."),
    volgorde("Zet de gebeurtenissen in de juiste volgorde.",
             ["Minos houdt hen gevangen op Kreta", "Daedalus maakt vleugels van veren en was", "hij waarschuwt zijn zoon", "Icarus vliegt te hoog", "de was smelt en Icarus valt in zee"],
             "De tekst is chronologisch: itaque, deinde, primo, sed mox."),
    sleep("Vul in: Daedalus alas ex [[pennis]] fecit. Icarus in [[mare]] cecidit.",
          ["pennas", "mari"],
          "Ex + ablatief: uit veren, pennis. In + accusatief: in de zee (waarheen), mare."),
    mk("Wat betekent Mare adhuc nomen Icari tenet?", ["De zee draagt nog zijn naam.", "De zee houdt Icarus nog altijd vast.", "Icarus noemde de zee naar zichzelf.", "De zee heeft nu geen naam meer."], 0,
       "Het deel van de Egeïsche Zee bij het eiland Ikaria heet nog altijd de Icarische Zee. Tenere heeft hier de betekenis bewaren, dragen."),
    mk("Tenebat betekent in de eerste zin hield gevangen, aan het einde tenet draagt. Wat leer je daaruit?", ["Kies de betekenis die in de zin past.", "Een woord heeft altijd één betekenis.", "Je mag tenere niet vertalen.", "Het tweede woord is een fout."], 0,
       "Veel woorden hebben meer betekenissen. Je kiest de vertaling die past bij de zin: dat heet contextueel vertalen."),
    mk("Hoe kan je tonen dat je de tekst begrepen hebt, zonder hem te vertalen?", ["Vat hem samen in één zin.", "Lees hem heel snel opnieuw.", "Schrijf alle woorden over.", "Tel het aantal zinnen."], 0,
       "Samenvatten, tekenen, naspelen of een titel bedenken: dat zijn ook manieren om begrip te tonen."),
    mk("Welke les zit er in de mythe van Icarus?", ["Wie overmoedig is, kan zichzelf in gevaar brengen.", "Uitvinders zijn altijd heel gevaarlijke mensen.", "Je mag nooit naar je vader luisteren.", "Vliegen is voor mensen onmogelijk."], 0,
       "Icarus negeert de raad van zijn vader en vliegt te hoog. In veel talen zegt men nog: vlieg niet te dicht bij de zon."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["insula", "isolement"], ["sol", "solarium"], ["mare", "maritiem"], ["calor", "calorie"]],
           ["veer"],
           "Veer is een Germaans woord. Van penna komt wel het Engelse pen: vroeger schreef men met een ganzenveer."),
    tabel("Is het een goede manier om een onbekend woord te begrijpen?",
          [("Kijken naar een Frans of Engels woord dat erop lijkt", J), ("De zin errond lezen", J), ("Doelgericht in de woordenlijst kijken", J),
           ("Het woord gewoon overslaan en de zin vergeten", F), ("Het eerste Nederlandse woord nemen dat erop lijkt", F)],
          "Een Nederlands woord dat erop lijkt, kan je op een dwaalspoor zetten: volare heeft niets te maken met vol."),
    open_("Vat het verhaal van Daedalus en Icarus samen in twee of drie zinnen, in je eigen woorden.",
          "Daedalus en zijn zoon Icarus zaten gevangen op Kreta. Daedalus maakte vleugels van veren en was en waarschuwde Icarus niet te dicht bij de zon te vliegen. Icarus vloog toch te hoog, de was smolt en hij viel in de zee.",
          "Een samenvatting toont dat je de tekst begrepen hebt."),
]
