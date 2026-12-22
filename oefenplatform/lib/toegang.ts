import type { Profile } from "@/lib/auth";
import { huidigSchooljaar, vorigSchooljaar } from "@/lib/schooljaar";

/** Heeft dit account volledige toegang tot alle hoofdstukken (niet enkel de gratis)? */
export function heeftVolledigeToegang(profile: Profile | null): boolean {
  if (!profile) return false;
  if (profile.role === "beheerder") return true;
  if (profile.is_plusklas) return true;
  if (gratisTotNogGeldig(profile.gratis_tot)) return true;
  if (profile.toegang_schooljaar === huidigSchooljaar()) return true;
  /* In augustus schakelt huidigSchooljaar() al naar het volgende schooljaar
     (zodat wie dan betaalt voor het nieuwe jaar betaalt). Wie voor het vorige
     schooljaar betaalde, houdt toch toegang tot en met 31 augustus, zoals we
     beloven (Kim, 22 december 2026). */
  const nu = new Date();
  const maand = Number(nu.toLocaleDateString("en-GB", { timeZone: "Europe/Brussels", month: "numeric" }));
  return maand === 8 && profile.toegang_schooljaar === vorigSchooljaar(nu);
}

/** Mag dit account dit specifieke hoofdstuk zien? */
export function hoofdstukToegankelijk(hoofdstukGratis: boolean, profile: Profile | null): boolean {
  return hoofdstukGratis || heeftVolledigeToegang(profile);
}

/**
 * Gratis toegang met een einddatum (supabase/enquete-en-reviews.sql).
 * De datum zelf telt nog mee: "tot en met 31 augustus 2027".
 */
export function gratisTotNogGeldig(gratisTot: string | null | undefined, nu = new Date()): boolean {
  if (!gratisTot) return false;
  const vandaag = nu.toLocaleDateString("sv-SE", { timeZone: "Europe/Brussels" });
  return gratisTot >= vandaag;
}
