-- Supabase table for the Books to Scrape project.
-- Run this once in Supabase: Dashboard -> SQL Editor -> New query -> paste -> Run.

create table if not exists public.books (
  id           bigint generated always as identity primary key,
  title        text not null,
  price        numeric,
  rating       int,
  category     text,
  upc          text unique,      -- unique so re-uploading updates rows instead of duplicating
  in_stock     boolean,
  stock_count  int,
  product_url  text,
  image_url    text,
  description  text
);

-- Row Level Security: Supabase blocks access to the table until policies allow it.
alter table public.books enable row level security;

-- Anyone with the public (anon/publishable) key can READ the books (needed by bookshelf.html).
create policy "Public can read books"
  on public.books for select
  to anon
  using (true);

-- The upload script also uses the public key, so it needs INSERT and UPDATE (for upsert).
-- Note: this means anyone with the public key could also add or change rows.
-- Fine for a class demo; a real app would upload with a server-side key or require login.
create policy "Public can insert books"
  on public.books for insert
  to anon
  with check (true);

create policy "Public can update books"
  on public.books for update
  to anon
  using (true)
  with check (true);
