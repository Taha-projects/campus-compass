create extension if not exists vector with schema extensions;

-- Idempotent profile creation for email and OAuth accounts.
create or replace function public.create_student_profile()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles(id, full_name, role)
  values (new.id, coalesce(new.raw_user_meta_data->>'full_name', new.raw_user_meta_data->>'name', ''), 'STUDENT')
  on conflict (id) do nothing;
  return new;
end; $$;
drop trigger if exists on_auth_user_created_student on auth.users;
create trigger on_auth_user_created_student after insert on auth.users for each row execute function public.create_student_profile();

alter table public.profiles add column if not exists annual_family_income numeric(12,2) check (annual_family_income is null or annual_family_income >= 0);

create table if not exists public.scholarships (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  description text not null,
  min_percentage numeric(5,2) not null default 0 check (min_percentage between 0 and 100),
  max_income numeric(12,2),
  eligible_courses text[] not null default '{}',
  required_documents text[] not null default '{}',
  deadline date,
  official_url text,
  is_active boolean not null default true,
  created_at timestamptz not null default now()
);
create unique index if not exists scholarships_name_key on public.scholarships(name);
create table if not exists public.checklists (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles(id) on delete cascade,
  process_name text not null,
  created_at timestamptz not null default now()
);
create table if not exists public.checklist_items (
  id uuid primary key default gen_random_uuid(),
  checklist_id uuid not null references public.checklists(id) on delete cascade,
  user_id uuid not null references public.profiles(id) on delete cascade,
  task_name text not null,
  description text not null default '',
  is_completed boolean not null default false,
  source_reference text,
  sort_order integer not null default 0
);
create table if not exists public.support_tickets (
  id uuid primary key default gen_random_uuid(),
  ticket_number text not null unique default ('EDU-' || upper(substr(replace(gen_random_uuid()::text,'-',''),1,8))),
  student_id uuid not null references public.profiles(id),
  subject text not null,
  description text not null,
  category text not null default 'General',
  status text not null default 'PENDING' check (status in ('PENDING','IN_PROGRESS','RESOLVED')),
  created_at timestamptz not null default now()
);
create table if not exists public.ticket_responses (
  id uuid primary key default gen_random_uuid(),
  ticket_id uuid not null references public.support_tickets(id) on delete cascade,
  responder_id uuid not null references public.profiles(id),
  message text not null,
  created_at timestamptz not null default now()
);

insert into public.scholarships(name,description,min_percentage,max_income,eligible_courses,required_documents,deadline,official_url) values
('Post-Matric Scholarship for Maharashtra Students','Support for eligible Maharashtra students pursuing post-matric education. Confirm current caste, domicile, and income rules on the official portal.',50,250000,'{}',array['Aadhaar card','Income certificate','Previous marksheet','Domicile certificate'],date '2027-03-31','https://mahadbt.maharashtra.gov.in/'),
('EBC Fee Concession','Fee support for economically backward students enrolled in eligible Maharashtra courses. Institution verification may be required.',50,800000,'{}',array['Income certificate','Admission receipt','Previous marksheet','Aadhaar card'],date '2027-02-28','https://mahadbt.maharashtra.gov.in/'),
('Merit-cum-Means Grant','Institutional merit and means grant for students with strong academic performance and demonstrated financial need.',75,600000,array['BSc.IT','BSc Computer Science','BCom'],array['Income proof','Marksheets','Bonafide certificate','Fee receipt'],date '2027-01-31',null),
('Girl Child Tech Scholarship','Sample institutional grant supporting women pursuing technology programmes in Mumbai.',65,500000,array['BSc.IT','BCA','BE Computer Engineering'],array['Marksheets','Income proof','Bonafide certificate','Bank details'],date '2027-02-15',null)
on conflict do nothing;

alter table public.scholarships enable row level security;
alter table public.checklists enable row level security;
alter table public.checklist_items enable row level security;
alter table public.support_tickets enable row level security;
alter table public.ticket_responses enable row level security;
drop policy if exists "authenticated read active scholarships" on public.scholarships;
create policy "authenticated read active scholarships" on public.scholarships for select to authenticated using (is_active);
drop policy if exists "users create own student profile" on public.profiles;
create policy "users create own student profile" on public.profiles for insert to authenticated with check (id = auth.uid() and role = 'STUDENT');
create policy "users read own checklists" on public.checklists for select to authenticated using (user_id = auth.uid());
create policy "users read own checklist items" on public.checklist_items for select to authenticated using (user_id = auth.uid());
create policy "students read own tickets" on public.support_tickets for select to authenticated using (student_id = auth.uid());
create policy "students read ticket responses" on public.ticket_responses for select to authenticated using (exists(select 1 from public.support_tickets t where t.id = ticket_id and t.student_id = auth.uid()));
