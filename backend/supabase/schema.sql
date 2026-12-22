-- Run this script in Supabase SQL Editor.
create extension if not exists pgcrypto;

create table if not exists public.categories (
  id uuid primary key default gen_random_uuid(),
  name text not null unique,
  slug text not null unique,
  description text not null default '',
  display_order integer not null default 0,
  created_at timestamptz not null default now()
);

create table if not exists public.projects (
  id uuid primary key default gen_random_uuid(),
  category_id uuid references public.categories(id) on delete set null,
  title text not null,
  slug text not null unique,
  description text not null,
  short_description text not null default '',
  technologies text[] not null default '{}',
  thumbnail_url text,
  github_url text,
  demo_url text,
  featured boolean not null default false,
  status text not null default 'draft' check (status in ('draft','published')),
  display_order integer not null default 0,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.skills (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  group_name text not null default 'Other',
  icon text,
  display_order integer not null default 0,
  created_at timestamptz not null default now()
);

create table if not exists public.profile (
  id uuid primary key default gen_random_uuid(),
  name text not null default 'PATIL SANTHOSH',
  role text not null default 'AI Engineer',
  tagline text not null default '',
  about text not null default '',
  location text not null default '',
  email text not null default '',
  avatar_url text,
  resume_url text,
  github_url text,
  linkedin_url text,
  updated_at timestamptz not null default now()
);

create table if not exists public.contact_messages (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  email text not null,
  message text not null,
  is_read boolean not null default false,
  created_at timestamptz not null default now()
);

create index if not exists projects_status_order_idx on public.projects(status, display_order);
create index if not exists projects_category_idx on public.projects(category_id);
create index if not exists messages_created_at_idx on public.contact_messages(created_at desc);

alter table public.categories enable row level security;
alter table public.projects enable row level security;
alter table public.skills enable row level security;
alter table public.profile enable row level security;
alter table public.contact_messages enable row level security;

-- Public visitors can read only published projects and public portfolio content.
create policy "Public read categories" on public.categories for select using (true);
create policy "Public read published projects" on public.projects for select using (status = 'published');
create policy "Public read skills" on public.skills for select using (true);
create policy "Public read profile" on public.profile for select using (true);

-- Writes are intentionally performed by the FastAPI service role after checking ADMIN_USER_ID.
-- Never expose SUPABASE_SERVICE_ROLE_KEY in the frontend.
