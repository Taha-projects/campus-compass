create extension if not exists pgcrypto;

create table if not exists public.ai_usage_logs (
  id uuid primary key default gen_random_uuid(),
  user_id uuid null references auth.users(id) on delete set null,
  endpoint text not null check (endpoint in ('chat','checklist')),
  model text not null,
  prompt_tokens integer not null default 0 check (prompt_tokens >= 0),
  completion_tokens integer not null default 0 check (completion_tokens >= 0),
  total_tokens integer not null default 0 check (total_tokens >= 0),
  estimated_cost_usd numeric(10,6) not null default 0 check (estimated_cost_usd >= 0),
  created_at timestamptz not null default now()
);

create index if not exists ai_usage_logs_created_at_idx on public.ai_usage_logs(created_at desc);
create index if not exists ai_usage_logs_endpoint_idx on public.ai_usage_logs(endpoint, created_at desc);
alter table public.ai_usage_logs enable row level security;
drop policy if exists "staff can read ai usage logs" on public.ai_usage_logs;
create policy "staff can read ai usage logs" on public.ai_usage_logs
  for select to authenticated
  using (exists(select 1 from public.profiles p where p.id = auth.uid() and p.role = 'STAFF'));
revoke insert, update, delete on public.ai_usage_logs from anon, authenticated;
grant select on public.ai_usage_logs to authenticated;
