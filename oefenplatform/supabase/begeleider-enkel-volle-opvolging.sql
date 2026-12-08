-- ============================================================
-- BEGELEIDERS ZIEN ENKEL DE GROEPEN MET VOLLE OPVOLGING
-- ============================================================
-- Kim op 8 december 2026: de begeleiders "hebben enkel de plusklaskinderen
-- nodig", en dan "enkel plusklas Hasselt".
--
-- Tot nu mocht een begeleider elk gezin met is_plusklas lezen. Dat vinkje
-- staat op ELKE gratis toegang (iktest, Wonderzoeker, Radar, gezinnen zonder
-- code), niet alleen op de plusklas. Vanaf nu leest een begeleider enkel nog
-- de kinderen van een gezin waarvan de code het vinkje "volle opvolging"
-- heeft (Beheer, Plusklas-codes). Op 8 december 2026 is dat alleen
-- PLUSKLAS26HASSELT.
--
-- Wat NIET verandert:
--   * De beheerder (Kim, Melissa) blijft alles zien via de eigen regels.
--   * Ouders en kinderen merken niets.
--   * Er wordt geen enkele rij gewist of veranderd: enkel de leesregels.
--   * De functie is_plusklas_kind blijft bestaan zoals ze was.
--
-- Terugdraaien: onderaan staat het blok TERUGDRAAIEN met de oude regels.
--
-- Voer dit één keer uit in de SQL Editor van het Supabase-project van het
-- OEFENPLATFORM. Een tweede keer draaien kan geen kwaad.


-- 1. Hoort dit gezin bij een groep met volle opvolging?
create or replace function public.is_opvolggezin(check_profile uuid)
returns boolean
language sql
security definer
set search_path = public
stable
as $$
  select exists (
    select 1
    from public.profiles p
    join public.plusklas_codes c on c.code = p.plusklas_code
    where p.id = check_profile and p.is_plusklas and c.volledige_opvolging
  );
$$;

-- 2. Hoort dit kind bij zo'n gezin?
create or replace function public.is_opvolgkind(check_kind uuid)
returns boolean
language sql
security definer
set search_path = public
stable
as $$
  select exists (
    select 1
    from public.kinderen k
    where k.id = check_kind and public.is_opvolggezin(k.profile_id)
  );
$$;


-- 3. De leesregels van de begeleider, nu met de nieuwe controle.
drop policy if exists "begeleider plusklasgezin lezen" on public.profiles;
create policy "begeleider plusklasgezin lezen" on public.profiles for select
  using (public.is_begeleider() and public.is_opvolggezin(id));

drop policy if exists "begeleider plusklaskinderen lezen" on public.kinderen;
create policy "begeleider plusklaskinderen lezen" on public.kinderen for select
  using (public.is_begeleider() and public.is_opvolgkind(id));

drop policy if exists "begeleider plusklasvoortgang lezen" on public.voortgang;
create policy "begeleider plusklasvoortgang lezen" on public.voortgang for select
  using (public.is_begeleider() and public.is_opvolgkind(kind_id));

drop policy if exists "begeleider plusklasstickers lezen" on public.stickers;
create policy "begeleider plusklasstickers lezen" on public.stickers for select
  using (public.is_begeleider() and public.is_opvolgkind(kind_id));

drop policy if exists "begeleider plusklasexamens lezen" on public.examens;
create policy "begeleider plusklasexamens lezen" on public.examens for select
  using (public.is_begeleider() and public.is_opvolgkind(kind_id));

drop policy if exists "begeleider notities" on public.kind_notities;
create policy "begeleider notities" on public.kind_notities for all
  using (public.is_begeleider() and public.is_opvolgkind(kind_id))
  with check (public.is_begeleider() and public.is_opvolgkind(kind_id));

drop policy if exists "begeleider documenten" on public.kind_documenten;
create policy "begeleider documenten" on public.kind_documenten for all
  using (public.is_begeleider() and public.is_opvolgkind(kind_id))
  with check (public.is_begeleider() and public.is_opvolgkind(kind_id));


-- 4. Nakijken: dit toont per code hoeveel gezinnen een begeleider nog ziet.
select c.code, c.volledige_opvolging, count(p.id) as gezinnen_voor_begeleider
from public.plusklas_codes c
left join public.profiles p
  on p.plusklas_code = c.code and public.is_opvolggezin(p.id)
group by c.code, c.volledige_opvolging
order by c.code;


-- ------------------------------------------------------------
-- TERUGDRAAIEN (enkel als het nodig is; zet dan de -- ervoor weg)
-- ------------------------------------------------------------
-- drop policy if exists "begeleider plusklasgezin lezen" on public.profiles;
-- create policy "begeleider plusklasgezin lezen" on public.profiles for select
--   using (public.is_begeleider() and is_plusklas);
-- drop policy if exists "begeleider plusklaskinderen lezen" on public.kinderen;
-- create policy "begeleider plusklaskinderen lezen" on public.kinderen for select
--   using (public.is_begeleider() and public.is_plusklas_kind(id));
-- drop policy if exists "begeleider plusklasvoortgang lezen" on public.voortgang;
-- create policy "begeleider plusklasvoortgang lezen" on public.voortgang for select
--   using (public.is_begeleider() and public.is_plusklas_kind(kind_id));
-- drop policy if exists "begeleider plusklasstickers lezen" on public.stickers;
-- create policy "begeleider plusklasstickers lezen" on public.stickers for select
--   using (public.is_begeleider() and public.is_plusklas_kind(kind_id));
-- drop policy if exists "begeleider plusklasexamens lezen" on public.examens;
-- create policy "begeleider plusklasexamens lezen" on public.examens for select
--   using (public.is_begeleider() and public.is_plusklas_kind(kind_id));
-- drop policy if exists "begeleider notities" on public.kind_notities;
-- create policy "begeleider notities" on public.kind_notities for all
--   using (public.is_begeleider() and public.is_plusklas_kind(kind_id))
--   with check (public.is_begeleider() and public.is_plusklas_kind(kind_id));
-- drop policy if exists "begeleider documenten" on public.kind_documenten;
-- create policy "begeleider documenten" on public.kind_documenten for all
--   using (public.is_begeleider() and public.is_plusklas_kind(kind_id))
--   with check (public.is_begeleider() and public.is_plusklas_kind(kind_id));
