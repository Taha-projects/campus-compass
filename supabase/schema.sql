create extension if not exists vector with schema extensions;

create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  full_name text not null default '',
  role text not null default 'STUDENT' check (role in ('STUDENT','STAFF')),
  course text,
  semester text,
  academic_percentage numeric(5,2) check (academic_percentage between 0 and 100),
  income_range text,
  created_at timestamptz not null default now()
);
create table if not exists public.documents (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  file_name text not null,
  status text not null default 'DRAFT' check (status in ('DRAFT','PUBLISHED')),
  uploaded_by uuid not null references public.profiles(id),
  created_at timestamptz not null default now()
);
create table if not exists public.document_chunks (
  id bigint generated always as identity primary key,
  document_id uuid not null references public.documents(id) on delete cascade,
  page_number integer not null check (page_number > 0),
  content text not null,
  embedding extensions.vector(384) not null
);
create index if not exists document_chunks_embedding_idx on public.document_chunks using hnsw (embedding extensions.vector_cosine_ops);

create or replace function public.create_student_profile()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles(id, full_name, role) values (new.id, coalesce(new.raw_user_meta_data->>'full_name',''), 'STUDENT');
  return new;
end; $$;
drop trigger if exists on_auth_user_created_student on auth.users;
create trigger on_auth_user_created_student after insert on auth.users for each row execute function public.create_student_profile();

create or replace function public.match_published_documents(query_embedding extensions.vector(384), match_count int default 5, similarity_threshold float default 0.25)
returns table(id bigint, document_id uuid, title text, page_number int, content text, similarity float)
language sql stable security invoker set search_path = public, extensions as $$
  select c.id, c.document_id, d.title, c.page_number, c.content, (1 - (c.embedding <=> query_embedding))::float as similarity
  from public.document_chunks c join public.documents d on d.id = c.document_id
  where d.status = 'PUBLISHED' and 1 - (c.embedding <=> query_embedding) >= similarity_threshold
  order by c.embedding <=> query_embedding limit greatest(1, least(match_count, 20));
$$;

alter table public.profiles enable row level security;
alter table public.documents enable row level security;
alter table public.document_chunks enable row level security;
create policy "users read own profile" on public.profiles for select to authenticated using (id = auth.uid());
create policy "users update own non-role profile" on public.profiles for update to authenticated using (id = auth.uid()) with check (id = auth.uid() and role = (select p.role from public.profiles p where p.id = auth.uid()));
create policy "students read published documents" on public.documents for select to authenticated using (status = 'PUBLISHED');
create policy "staff read all documents" on public.documents for select to authenticated using (exists(select 1 from public.profiles p where p.id = auth.uid() and p.role = 'STAFF'));
create policy "students read published chunks" on public.document_chunks for select to authenticated using (exists(select 1 from public.documents d where d.id = document_id and d.status = 'PUBLISHED'));
revoke all on function public.match_published_documents(extensions.vector, int, float) from public, anon;
grant execute on function public.match_published_documents(extensions.vector, int, float) to authenticated, service_role;
