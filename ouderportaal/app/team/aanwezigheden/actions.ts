"use server";

import { redirect } from "next/navigation";
import { revalidatePath } from "next/cache";
import { requireStaff } from "@/lib/auth";
import { createAdminClient } from "@/lib/supabase/admin";
import { inschrijvingenVanDag } from "@/lib/kampdagen";

/*
  Het team zet zelf een ingeschreven kind op de lijst van een kampdag.

  Kim op 8 december 2026: de begeleiders moeten de kamplijsten en de
  aanwezigheden vanuit hun eigen account kunnen bekijken en aanduiden.

  Enkel kinderen die echt voor die dag ingeschreven zijn, kunnen er zo op: de
  actie kijkt dat opnieuw na in de inschrijvingen, zodat niemand met een
  aangepast formulier een willekeurig kind op een lijst zet. Een account
  aanmaken voor een gezin zonder account blijft bij Kim.
*/

function terug(id: string, bericht: string, fout = false): never {
  const pad = `/team/aanwezigheden/${id}`;
  revalidatePath(pad);
  revalidatePath("/team/aanwezigheden");
  redirect(`${pad}?${fout ? "fout" : "succes"}=${encodeURIComponent(bericht)}`);
}

async function dagVan(id: string) {
  const db = createAdminClient();
  const [{ data: activiteit }, { data: deelnames }] = await Promise.all([
    db.from("activiteiten").select("id, naam").eq("id", id).maybeSingle(),
    db.from("deelnames").select("kind_id").eq("activiteit_id", id),
  ]);
  if (!activiteit) return null;
  const opDeLijst = new Set(
    ((deelnames ?? []) as { kind_id: string }[]).map((d) => d.kind_id),
  );
  return {
    db,
    naam: (activiteit as { naam: string }).naam,
    lijst: await inschrijvingenVanDag(
      (activiteit as { naam: string }).naam,
      opDeLijst,
    ),
  };
}

/* Alle ingeschreven kinderen met een fiche in één keer op de lijst. */
export async function zetIngeschrevenenErop(formData: FormData) {
  await requireStaff();
  const id = String(formData.get("activiteit_id") || "");
  const dag = await dagVan(id);
  if (!dag) terug(id, "Deze dag bestaat niet meer.", true);
  const ids = dag.lijst.nogNietErop.map((k) => k.kindId);
  if (ids.length === 0) terug(id, "Iedereen met een fiche staat er al op.");
  const { error } = await dag.db.from("deelnames").upsert(
    ids.map((kind_id) => ({ activiteit_id: id, kind_id })),
    { onConflict: "activiteit_id,kind_id" },
  );
  if (error) terug(id, error.message, true);
  terug(
    id,
    `${ids.length} ${ids.length === 1 ? "kind staat" : "kinderen staan"} nu op de lijst.`,
  );
}

/*
  Een ingeschreven kind zonder fiche, van een gezin dat al een account heeft:
  het kind komt bij dat gezin met een lege fiche, en op de lijst. Zo kan het
  team de aanwezigheid aanduiden, en vult de ouder de fiche bij het afzetten
  aan. Heeft het gezin nog geen account, dan maakt Kim dat aan in Beheer.
*/
export async function zetZonderFicheErop(formData: FormData) {
  await requireStaff();
  const id = String(formData.get("activiteit_id") || "");
  const naam = String(formData.get("naam") || "").trim();
  const dag = await dagVan(id);
  if (!dag) terug(id, "Deze dag bestaat niet meer.", true);
  const rij = dag.lijst.zonderFiche.find((k) => k.naam === naam && k.gezinId);
  if (!rij || !rij.gezinId)
    terug(id, `${naam || "Dit kind"} kan hier niet op de lijst; vraag het aan Kim.`, true);

  const { data: nieuw, error } = await dag.db
    .from("kinderen")
    .insert({ profile_id: rij.gezinId, naam: rij.naam })
    .select("id")
    .single();
  if (error || !nieuw) terug(id, error?.message ?? "Het kind kon niet bewaard worden.", true);
  const { error: fout } = await dag.db
    .from("deelnames")
    .upsert(
      { activiteit_id: id, kind_id: (nieuw as { id: string }).id },
      { onConflict: "activiteit_id,kind_id" },
    );
  if (fout) terug(id, fout.message, true);
  terug(id, `${rij.naam} staat op de lijst, met een lege fiche voor de ouder.`);
}
