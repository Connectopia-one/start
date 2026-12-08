# Techniekquiz Spark (1ste graad). Kim, 8 december 2026.
# Elke meerkeuzevraag: (onderdeel, vraag, [juist, fout, fout, fout], uitleg)
# Elke juist/fout-vraag: (onderdeel, uitspraak, True of False, uitleg)
TITEL = "Techniekquiz Spark"
KOP = "Klaar voor de techniekquiz?"
ONDERDELEN = [
    "Materialen", "Energie", "Stroomkring", "Sensoren en logica", "Krachten en constructies",
    "Verbinden en veilig werken", "Meten en tekenen", "Overbrengingen", "Voeding en verpakking",
    "Het technisch proces", "Algoritmen",
]
VRAGEN = [
    (0, "Wat is een grondstof?", ["iets wat je uit de natuur haalt, zoals ijzererts of klei", "een product dat in de winkel ligt", "een materiaal dat in een fabriek gemaakt is uit verschillende metalen", "een onderdeel van een machine"], "Uit een grondstof maak je een materiaal, en van dat materiaal een product: van ijzererts maak je staal, van staal een spijker."),
    (0, "Welk materiaal is een legering?", ["brons", "hout", "glas", "gewapend beton"], "Een legering is een mengsel van metalen. Brons is koper met tin."),
    (0, "Plastic is een kunstmatig materiaal.", True, "Plastic of kunststof wordt gemaakt in een fabriek, meestal uit aardolie. Het komt zo niet in de natuur voor."),
    (0, "Een magneet trekt aluminium aan.", False, "Aluminium is een non-ferrometaal. Een magneet trekt ijzer, nikkel en kobalt aan, aluminium niet."),
    (0, "Bij welke groep eigenschappen hoort het smeltpunt?", ["fysische eigenschappen", "mechanische eigenschappen", "technologische eigenschappen", "economische eigenschappen"], "Smeltpunt, warmtegeleiding en elektrische geleiding zijn fysische eigenschappen. Hardheid en sterkte zijn mechanische."),

    (1, "Welke energievorm zit er in een opgeladen batterij?", ["chemische energie", "bewegingsenergie", "stralingsenergie", "elektromagnetische straling"], "In een batterij zit chemische energie. Als je hem gebruikt, wordt die omgezet in elektrische energie."),
    (1, "Welke omzetting gebeurt in een windmolen?", ["bewegingsenergie wordt elektrische energie", "elektrische energie wordt bewegingsenergie", "warmte wordt licht", "chemische energie wordt warmte"], "De wind laat de wieken draaien. Die beweging wordt in de generator omgezet in elektrische energie."),
    (1, "Aardgas is een hernieuwbare energiebron.", False, "Aardgas is een fossiele brandstof. Het ontstond in miljoenen jaren en raakt op."),
    (1, "Een gsm wordt warm tijdens het opladen. Hoe noem je die warmte?", ["niet-nuttige energie", "nuttige energie", "chemische energie", "opgeslagen bewegingsenergie"], "Je wil de batterij opladen. De warmte die daarbij vrijkomt, kan je niet gebruiken: dat is niet-nuttige energie."),
    (1, "Zon en wind zijn hernieuwbare energiebronnen.", True, "Zon en wind raken niet op. Een nadeel is wel dat ze er niet altijd zijn."),

    (2, "Wat is een serieschakeling?", ["de componenten staan achter elkaar in één kring", "elke lamp heeft een eigen tak naar de batterij en terug", "er zit geen batterij in de kring", "de stroom loopt in twee richtingen"], "In een serieschakeling loopt de stroom door alle componenten na elkaar. Gaat er één stuk, dan stopt alles."),
    (2, "In een parallelschakeling blijven de andere lampjes branden als er één stukgaat.", True, "Elk lampje heeft een eigen tak. Een kapotte tak onderbreekt de andere takken niet."),
    (2, "Wat is de eenheid van elektrische spanning?", ["volt", "ampère", "watt", "ohm"], "Spanning meet je in volt (V). Stroomsterkte in ampère, vermogen in watt."),
    (2, "In een open stroomkring loopt er stroom.", False, "Een open kring is onderbroken, bijvoorbeeld door een open schakelaar. Er loopt dan geen stroom."),
    (2, "Waarvoor dient de aardingsdraad?", ["om een lekstroom veilig naar de grond af te voeren", "om de stroom sneller door het toestel te laten lopen, zodat het meer vermogen heeft", "om het toestel aan en uit te zetten", "om de spanning te verhogen"], "Als er stroom lekt naar de metalen behuizing, voert de aarding die af. Zo krijg je geen schok."),

    (3, "Wat doet een sensor?", ["hij meet een verandering in de omgeving", "hij laat iets bewegen, oplichten of geluid maken", "hij bewaart gegevens", "hij levert de stroom"], "Een sensor meet bijvoorbeeld licht, warmte of beweging en geeft een signaal door aan het systeem."),
    (3, "Een lamp die gaat branden, is een actuator.", True, "Een actuator doet iets: een lamp licht op, een motor draait, een zoemer geeft geluid."),
    (3, "Wat betekent de P in het IPO-model?", ["proces", "programma", "product", "pauze"], "IPO staat voor input, proces en output: wat binnenkomt, wat het systeem ermee doet en wat eruit komt."),
    (3, "Een alarm moet afgaan als het donker is én er beweging is. Welke poort gebruik je?", ["een EN-poort", "een OF-poort", "een NIET-poort", "geen poort, enkel een draad"], "Een EN-poort geeft pas een 1 als beide ingangen 1 zijn: donker én beweging."),
    (3, "Een OF-poort geeft alleen een 1 als beide ingangen 1 zijn.", False, "Dat doet een EN-poort. Een OF-poort geeft een 1 zodra minstens één ingang 1 is."),

    (4, "Welke kracht werkt er op de kabels waaraan een brug hangt?", ["trekkracht", "drukkracht", "torsie", "schuifkracht"], "De kabels worden uitgerokken door het gewicht van de brug. Dat is trekkracht."),
    (4, "Welke vorm houdt in een constructie het best zijn vorm?", ["een driehoek", "een rechthoek", "een vierkant", "een cirkel van losse balken"], "Een driehoek kan niet scheeftrekken zonder dat een zijde langer of korter wordt. Een rechthoek trekt makkelijk scheef."),
    (4, "Beton kan veel drukkracht verdragen maar weinig trekkracht.", True, "Daarom zit er staal in gewapend beton: het staal vangt de trekkracht op."),
    (4, "Je draait een schroef vast. Welke kracht werkt vooral op de schroevendraaier?", ["torsie", "trekkracht", "drukkracht", "buigkracht"], "Torsie is een draaiende of wringende kracht."),
    (4, "Stijfheid en sterkte betekenen precies hetzelfde.", False, "Stijfheid zegt hoe weinig iets vervormt. Sterkte zegt hoeveel kracht iets kan verdragen voor het breekt."),

    (5, "Welke verbinding kan je makkelijk weer losmaken?", ["een schroefverbinding", "een lasverbinding", "een lijmverbinding", "een verbinding met klinknagels"], "Een schroef draai je er weer uit. Lassen, lijmen en klinken zijn vaste verbindingen."),
    (5, "Twee draden aan elkaar zetten met gesmolten tin heet ...", ["solderen", "lassen", "lijmen", "nieten"], "Bij solderen smelt enkel het tin, niet de draden zelf."),
    (5, "Waarom bind je lang haar samen als je aan een machine werkt?", ["zodat het niet tussen draaiende delen komt", "zodat je beter ziet wat je aan het doen bent", "omdat het warm is in de werkplaats", "zodat de machine minder lawaai maakt"], "Los haar kan gegrepen worden door een draaiende boor of zaag. Om dezelfde reden draag je geen sjaal of juwelen."),
    (5, "In een lawaaierige werkplaats draag je gehoorbescherming.", True, "Lang luid lawaai beschadigt je gehoor blijvend."),
    (5, "Waarom wordt hout gevernist of gelakt?", ["om het te beschermen en mooier te maken", "om het zwaarder te maken", "om het beter te laten branden", "om het makkelijker te kunnen zagen en boren"], "Een afwerking beschermt tegen vocht en vuil en geeft een mooier uitzicht."),

    (6, "Wat is de SI-eenheid van lengte?", ["de meter", "de centimeter", "de kilometer", "de duim"], "De meter is de basiseenheid. Centimeter en kilometer zijn afgeleid met een voorvoegsel."),
    (6, "Hoeveel liter is één kubieke decimeter?", ["1 liter", "10 liter", "100 liter", "1000 liter"], "1 dm³ is precies 1 liter."),
    (6, "Het voorvoegsel hecto betekent duizend.", False, "Hecto betekent honderd. Kilo betekent duizend."),
    (6, "Wat betekent de schaal 2 : 1 op een tekening?", ["de tekening is twee keer zo groot als het echte voorwerp", "de tekening is twee keer kleiner", "de tekening is even groot", "er staan twee aanzichten op het blad: vooraanzicht en bovenaanzicht"], "Het eerste getal hoort bij de tekening. 2 : 1 is dus een vergroting."),
    (6, "Op een werktekening staan de maten meestal in millimeter.", True, "In de techniek teken je de maten in millimeter, zonder de eenheid erbij te schrijven."),

    (7, "Welk deel van een overbrenging geeft de beweging door?", ["de drijver", "de volger", "de as", "de rem"], "De drijver brengt de beweging over op de volger."),
    (7, "Twee tandwielen die in elkaar grijpen, draaien in dezelfde zin.", False, "Ze draaien in tegengestelde zin. Wil je dezelfde zin, dan zet je er een tussenwiel tussen."),
    (7, "Een klein tandwiel drijft een groot tandwiel aan. Wat gebeurt er met het grote wiel?", ["het draait trager", "het draait sneller", "het draait even snel", "het staat stil"], "Het grote wiel heeft meer tanden en draait daardoor trager, maar met meer kracht."),
    (7, "Welke overbrenging zit er tussen de trappers en het achterwiel van een fiets?", ["een kettingoverbrenging", "een riemoverbrenging", "wrijvingswielen", "een tandheugel"], "De ketting loopt over twee kettingwielen. Ze slipt niet zoals een riem kan doen."),
    (7, "Met een hefboom kan je een last optillen die je met je blote handen niet aankunt.", True, "Met een lange arm heb je minder kracht nodig. Denk aan een koevoet of een wip."),

    (8, "Hoe wordt melk yoghurt?", ["bacteriën zetten de melksuiker om in melkzuur", "je kookt de melk heel lang", "je vriest de melk in", "je voegt zout en suiker toe en laat het een nacht staan"], "Melkzuurbacteriën maken de melk zuur en dik. Dat is een biotechnisch proces."),
    (8, "Pasteuriseren en steriliseren zijn allebei bewaartechnieken met warmte.", True, "Door te verwarmen worden de meeste micro-organismen gedood, zodat het voedsel langer goed blijft."),
    (8, "Waarom blijft gedroogd fruit lang goed?", ["micro-organismen hebben weinig water om te groeien", "er zit extra suiker in de verpakking", "het fruit is gekookt", "er zit zout op"], "Zonder water kunnen bacteriën en schimmels moeilijk groeien."),
    (8, "Wat betekent 'te gebruiken tot' op een verpakking?", ["na die datum eet je het beter niet meer", "het smaakt na die datum iets minder", "het mag nog jaren mee", "je mag het pas vanaf die datum eten, want dan is het pas rijp"], "'Te gebruiken tot' staat op bederfelijk voedsel. 'Ten minste houdbaar tot' gaat over smaak en kwaliteit."),
    (8, "De doorstreepte vuilnisbak betekent dat het product gewoon bij het huisvuil mag.", False, "Het betekent net dat het niet bij het huisvuil mag, bijvoorbeeld een batterij of een elektrisch toestel."),

    (9, "Waarmee begint het technisch proces?", ["met een probleem of een behoefte", "met het maken van het product", "met het testen", "met het kopen van materiaal"], "Eerst onderzoek je wat er nodig is. Pas daarna ontwerp en maak je iets."),
    (9, "Wat betekent de E in STEM?", ["engineering", "energie", "elektriciteit", "economie"], "STEM staat voor science, technology, engineering en mathematics."),
    (9, "Criteria stel je op nadat het systeem al gemaakt is.", False, "Criteria stel je op het begin op. Op het einde kijk je of je systeem eraan voldoet."),
    (9, "Voldoet je systeem op het einde niet, dan stuur je het bij.", True, "Je evalueert en past aan. Je hoeft niet altijd helemaal opnieuw te beginnen."),
    (9, "Waarom maak je een stappenplan voor je begint?", ["zodat je weet wat je in welke volgorde doet", "omdat het verplicht is bij elk werkstuk", "zodat je geen materiaal nodig hebt", "zodat het werkstuk mooier wordt en minder materiaal kost"], "Een stappenplan helpt je om niets te vergeten en het werk goed te verdelen."),

    (10, "Wat is een algoritme?", ["een reeks duidelijke stappen om iets op te lossen", "een soort computer", "een programmeertaal", "een fout in een programma"], "Een recept of een routebeschrijving is ook een algoritme. Het hoeft niet op een computer te draaien."),
    (10, "Een flowchart heet ook een stroomdiagram.", True, "In een flowchart teken je de stappen en de keuzes van een algoritme met vakjes en pijlen."),
    (10, "Een fout in een algoritme opsporen en oplossen heet ...", ["debuggen", "decompositie", "abstractie", "kopiëren"], "Een fout in een programma noem je een bug. Debuggen is die fout zoeken en oplossen."),
    (10, "Abstractie betekent zoveel mogelijk details toevoegen.", False, "Bij abstractie laat je net de details weg die er niet toe doen."),
    (10, "Wat is decompositie?", ["een groot probleem opdelen in kleinere stukken", "een algoritme sneller maken door stappen weg te laten", "een fout zoeken", "een patroon herhalen"], "Kleinere stukken zijn makkelijker om een voor een op te lossen."),
]
