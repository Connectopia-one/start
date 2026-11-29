/**
 * Een icoon per vak, zodat een kind op de vakkenpagina meteen ziet waar het
 * moet klikken zonder eerst te lezen. Het staat hier en niet in de databank:
 * dan hoeft er voor een nieuw vak niets aan de tabellen te veranderen, en een
 * vak dat we nog niet kennen krijgt gewoon het standaardboekje.
 */
const ICONEN: Record<string, string> = {
  nederlands: "📖",
  frans: "🥐",
  engels: "🔤",
  wiskunde: "➗",
  natuurwetenschappen: "🔬",
  "natuurwetenschappen-welzijnswetenschappen": "🫀",
  biologie: "🌿",
  chemie: "⚗️",
  fysica: "🧲",
  "wetenschap-en-techniek": "🔧",
  wetenschap: "🔬",
  techniek: "🔧",
  geschiedenis: "🏛️",
  aardrijkskunde: "🌍",
  "samenleving-en-economie": "🤝",
  economie: "📊",
  "bedrijfswetenschappen-en-recht": "💼",
  bedrijfseconomie: "🧾",
  "bedrijfseconomie-en-boekhouden": "🧾",
  "commercieel-project": "🛒",
  latijn: "🏺",
  duits: "🥨",
  // De vakken van 🔭 de uitdagingshoek.
  "de-ruimte": "🪐",
  "coderen-en-computers": "💻",
  "geschiedenis-van-belgie": "📜",
  "paradoxen-en-weetjes": "🤯",
};

export function vakIcoon(slug: string): string {
  return ICONEN[slug] ?? "📘";
}

/*
  Lange vaknamen op een smalle telefoon.

  De knoppen staan twee naast elkaar, en "Natuurwetenschappen" past daar niet
  op één regel. Een browser breekt zo'n woord dan zonder koppelteken af
  ("Natuurwetensc / happen"), want automatisch afbreken werkt alleen met een
  Nederlands woordenboek dat niet elke browser bij zich heeft. Daarom zetten we
  zelf een zacht afbreekstreepje (U+00AD) op de plaats waar het woord mag
  splitsen: dat is onzichtbaar zolang het woord past, en wordt een koppelteken
  zodra het moet breken.
*/
const AFBREEKPUNTEN: Record<string, string> = {
  natuurwetenschappen: "Natuur\u00ADwetenschappen",
  "natuurwetenschappen-welzijnswetenschappen": "Natuur\u00ADwetenschappen welzijns\u00ADwetenschappen",
  "wetenschap-en-techniek": "Wetenschap en tech\u00ADniek",
  aardrijkskunde: "Aardrijks\u00ADkunde",
  "samenleving-en-economie": "Samenleving en econo\u00ADmie",
  "bedrijfswetenschappen-en-recht": "Bedrijfs\u00ADwetenschappen en recht",
  bedrijfseconomie: "Bedrijfs\u00ADeconomie",
  "bedrijfseconomie-en-boekhouden": "Bedrijfs\u00ADeconomie en boek\u00ADhouden",
  "commercieel-project": "Commercieel pro\u00ADject",
  "coderen-en-computers": "Coderen en com\u00ADputers",
  "geschiedenis-van-belgie": "Geschiedenis van Bel\u00ADgië",
  "paradoxen-en-weetjes": "Paradoxen en weet\u00ADjes",
};

export function vakLabel(slug: string, naam: string): string {
  return AFBREEKPUNTEN[slug] ?? naam;
}
