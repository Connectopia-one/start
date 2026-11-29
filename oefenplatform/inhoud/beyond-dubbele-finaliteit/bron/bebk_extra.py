# -*- coding: utf-8 -*-
"""Extra vragen voor bedrijfseconomie en boekhouden in 🌍 Beyond dubbele
finaliteit, waar de hoofdstukken van bedrijfswetenschappen en recht te veel
of te weinig bevatten voor de vakfiche 2027_bedrijfseconomieenboekhouden_3DU.

- Dubieuze debiteuren staan in deze vakfiche, de voorzieningen niet.
- De lonen staan er niet in; die vragen vallen weg en worden aangevuld.
- Bij de kerncijfers vraagt de vakfiche enkel current ratio, quick ratio,
  solvabiliteit en de rendabiliteit van het eigen vermogen.

Rekeningnummers volgens het minimumindelingsschema (MAR): 40000
Handelsdebiteuren, 40700 Dubieuze debiteuren, 40900 Geboekte
waardeverminderingen, 63400 Waardeverminderingen op handelsvorderingen.
"""
from bebk_hulp import M, W, I, T, S, K, KL, SZ, V, O, C

DUBIEUS1 = [
    M("Wanneer boek je een klant over naar 40700 Dubieuze debiteuren?",
      ["als de betaling door de klant onzeker wordt",
       "als de klant zijn factuur te vroeg betaalt",
       "als de klant een korting voor contante betaling krijgt",
       "als de klant een nieuwe bestelling plaatst"],
      0, "Een vordering is dubieus als de betaling onzeker wordt."),
    M("Welke boeking hoort bij het overboeken van een klant naar dubieuze debiteuren?",
      ["40700 Dubieuze debiteuren debet aan 40000 Handelsdebiteuren credit",
       "40000 Handelsdebiteuren debet aan 40700 Dubieuze debiteuren credit",
       "63400 debet aan 55000 Kredietinstellingen credit",
       "70000 Omzet debet aan 40700 Dubieuze debiteuren credit"],
      0, "De vordering verhuist van de gewone klanten naar de dubieuze klanten."),
]

DUBIEUS2 = [
    W("Een waardevermindering op een dubieuze vordering boek je als een kost op 63400 en credit op 40900 Geboekte waardeverminderingen.", True,
      "Je verwacht een verlies en neemt dat al op in het resultaat van het jaar."),
]

LENING_EXTRA = [
    I("Na de btw-verrekening moet een onderneming nog 2 700 euro aan de staat betalen. Ze doet dat met een overschrijving. Hoeveel euro staat er credit op 55000 Kredietinstellingen?",
      ["2700", "2 700", "2700 euro"], "De btw-vereffening: 45100 Te betalen btw debet aan 55000 credit, voor 2 700 euro."),
    W("Een investering in een nieuwe machine boek je debet op een rekening van groep 2 (vaste activa).", True,
      "Een machine gaat meerdere jaren mee: ze hoort bij de vaste activa."),
]

LIQ_EXTRA = [
    I("Courante activa 360 000 euro, waarvan voorraad 120 000 euro. Vreemd vermogen op korte termijn 200 000 euro. Hoeveel is de quick ratio? Schrijf het getal met een komma.",
      ["1,2"], "(360 000 − 120 000) / 200 000 = 1,2."),
    W("Een quick ratio van 1,2 betekent dat de onderneming haar schulden op korte termijn kan betalen zonder haar voorraad te verkopen.", True,
      "Zonder voorraad heeft ze 1,2 euro vlottende middelen voor elke euro kortlopende schuld."),
]

SOLV_EXTRA = [
    I("Eigen vermogen 360 000 euro, totaal vermogen 900 000 euro. Hoeveel procent is de solvabiliteit? Schrijf enkel het getal.",
      ["40", "40 %"], "360 000 / 900 000 · 100 = 40 %."),
    M("Wat laat een rendabiliteit van het eigen vermogen van 12 % zien?",
      ["12 euro nettowinst per 100 euro eigen vermogen",
       "de onderneming kan 12 % van haar schulden betalen",
       "12 % van het vermogen komt van de eigenaars",
       "de omzet steeg met 12 %"],
      0, "REV = nettowinst / eigen vermogen · 100."),
    W("Een solvabiliteit van 15 % betekent dat de onderneming bijna geen schulden heeft.", False,
      "Integendeel: maar 15 % van het vermogen komt van de eigenaars, 85 % is vreemd vermogen."),
    W("Bij de rendabiliteit van het eigen vermogen zet je de omzet in de teller.", False,
      "In de teller staat de nettowinst na belasting: REV = nettowinst / eigen vermogen · 100."),
]

KERN_PITTIG_LIQ = [
    C("Uit de balans van Groen bv (in euro): voorraad 80 000, vorderingen 60 000, liquide middelen 20 000. Vreemd vermogen op korte termijn 100 000.",
      [I("Hoeveel is de current ratio? Schrijf het getal met een komma.", "1,6", "(80 000 + 60 000 + 20 000) / 100 000 = 1,6."),
       I("Hoeveel is de quick ratio? Schrijf het getal met een komma.", "0,8", "(60 000 + 20 000) / 100 000 = 0,8."),
       M("Wat besluit je?",
         ["zonder de voorraad te verkopen kan Groen bv haar kortlopende schulden niet volledig betalen",
          "Groen bv heeft geen enkel liquiditeitsprobleem, ook niet zonder voorraad",
          "Groen bv is niet solvabel",
          "Groen bv maakt verlies"],
         0, "Een quick ratio onder 1 betekent dat de onderneming afhankelijk is van de verkoop van haar voorraad.")]),
]

KERN_PITTIG_SOLV = [
    C("Uit de jaarrekening van Bakkerij Korst bv (in euro): eigen vermogen 250 000, vreemd vermogen 750 000, nettowinst na belasting 30 000.",
      [I("Hoeveel procent is de solvabiliteit? Schrijf enkel het getal.", "25", "250 000 / 1 000 000 · 100 = 25 %."),
       I("Hoeveel procent is de rendabiliteit van het eigen vermogen? Schrijf enkel het getal.", "12", "30 000 / 250 000 · 100 = 12 %."),
       M("Een spaarrekening brengt 2 % op. Wat besluit een aandeelhouder?",
         ["zijn geld brengt in de bakkerij veel meer op dan op een spaarrekening, maar met meer risico",
          "hij zet zijn geld beter op een spaarrekening, want 12 % is minder dan 2 %",
          "de bakkerij is niet rendabel",
          "de solvabiliteit is te hoog"],
         0, "12 % is meer dan 2 %. De hogere opbrengst vergoedt het risico van ondernemen.")]),
    T("Wat gebeurt er met de solvabiliteit?",
      ["De vennootschap maakt winst en houdt die in de reserves", "De vennootschap leent extra geld bij de bank",
       "De aandeelhouders storten extra kapitaal", "De vennootschap maakt verlies"],
      ["Stijgt", "Daalt", "Stijgt", "Daalt"], "Meer eigen vermogen verbetert de solvabiliteit, meer schulden of verlies verslechteren ze.",
      kolommen=["Stijgt", "Daalt"]),
    KL("De solvabiliteit is het eigen vermogen gedeeld door het [[*totaal vermogen|vreemd vermogen]]. De rendabiliteit van het eigen vermogen is de [[*nettowinst|omzet]] gedeeld door het eigen vermogen.",
       "Beide formules staan in het formularium van het examen."),
]

DUBIEUS_PITTIG = [
    V("Een klant gaat failliet. Zet de stappen in de juiste volgorde.",
      ["De vordering overboeken van 40000 naar 40700 Dubieuze debiteuren",
       "Op het einde van het jaar een waardevermindering boeken op 63400 aan 40900",
       "Het deel ontvangen dat de curator uitbetaalt"],
      "Eerst wordt de vordering dubieus, dan neem je het verwachte verlies op, en later ontvang je wat er nog betaald wordt."),
    T("Debet of credit bij het overboeken van een klant van 4 840 euro naar dubieuze debiteuren?",
      ["40700 Dubieuze debiteuren", "40000 Handelsdebiteuren"], ["Debet", "Credit"],
      "De vordering verhuist: 40700 debet, 40000 credit, telkens 4 840 euro.", kolommen=["Debet", "Credit"]),
]

STRATEGIE_EXTRA = [
    W("Een stakeholder is altijd een aandeelhouder van de onderneming.", False,
      "Ook werknemers, klanten, leveranciers, de buurt, de bank en de overheid zijn stakeholders."),
]
