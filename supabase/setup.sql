-- Ink nights: one small row per saved thing (a night drawn, a photo, the block, settings). Newest change wins.
create table public.ink_items (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  key text not null check (key ~ '^(n([1-9]|[12][0-9]|3[01])|p([1-9]|[12][0-9]|3[01])|k[0-9]{1,3}|s:[a-z]{1,20}|ui|block)$'),
  value jsonb,
  t bigint not null,
  saved_at timestamptz not null default clock_timestamp(),
  primary key (user_id, key),
  constraint ink_items_size check (value is null or pg_column_size(value) < 3000000)
);
comment on table public.ink_items is 'Backup and sync for the ink-nights app (github.com/avweigel/ink-nights)';
create index ink_items_saved on public.ink_items (user_id, saved_at);
alter table public.ink_items enable row level security;
revoke all on public.ink_items from anon, authenticated;
grant select, insert, update, delete on public.ink_items to authenticated;
create policy ink_items_own on public.ink_items for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- Send changes, get back everything saved since last time. Runs with the caller's own rights.
create function public.ink_sync(items jsonb, since timestamptz default null)
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare stamp timestamptz := clock_timestamp(); result jsonb;
begin
  if auth.uid() is null then raise exception 'Sign in first'; end if;
  insert into public.ink_items as i (user_id, key, value, t)
  select auth.uid(), x.key, x.value, least(x.t, (extract(epoch from stamp) * 1000)::bigint + 60000)
  from jsonb_to_recordset(coalesce(items, '[]'::jsonb)) as x(key text, value jsonb, t bigint)
  order by x.key
  on conflict (user_id, key) do update set value = excluded.value, t = excluded.t, saved_at = clock_timestamp()
  where excluded.t > i.t;
  select jsonb_build_object('now', stamp, 'items', coalesce(jsonb_agg(jsonb_build_object('key', i.key, 'value', i.value, 't', i.t)), '[]'::jsonb))
  into result from public.ink_items i
  where i.user_id = auth.uid() and (since is null or i.saved_at > since - interval '10 seconds');
  return result;
end $$;
revoke all on function public.ink_sync(jsonb, timestamptz) from public, anon;
grant execute on function public.ink_sync(jsonb, timestamptz) to authenticated;

-- Private photo folder. Each person can only reach files under their own id.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('ink-pages', 'ink-pages', false, 3145728, array['image/jpeg']);
create policy ink_pages_read on storage.objects for select to authenticated
  using (bucket_id = 'ink-pages' and (storage.foldername(name))[1] = (select auth.uid())::text);
create policy ink_pages_add on storage.objects for insert to authenticated
  with check (bucket_id = 'ink-pages' and name ~ ('^' || (select auth.uid())::text || '/([1-9]|[12][0-9]|3[01])-[0-9]{10,16}\.jpg$'));
create policy ink_pages_remove on storage.objects for delete to authenticated
  using (bucket_id = 'ink-pages' and (storage.foldername(name))[1] = (select auth.uid())::text);
