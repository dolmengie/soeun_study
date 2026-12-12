-- Brain Survivor: Supabase baseline schema
-- Apply in Supabase SQL Editor. Review RLS policies before production use.

create extension if not exists pgcrypto;

create table if not exists public.rooms (
  id uuid primary key default gen_random_uuid(),
  code text not null unique,
  title text not null,
  host_user_id uuid not null references auth.users(id) on delete cascade,
  status text not null default 'waiting'
    check (status in ('waiting','playing','finished','revealed','closed')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.teams (
  id uuid primary key default gen_random_uuid(),
  room_id uuid not null references public.rooms(id) on delete cascade,
  name text not null,
  sort_order integer not null,
  member_limit integer not null check (member_limit > 0),
  device_user_id uuid references auth.users(id) on delete set null,
  selected_member_ids uuid[] not null default '{}',
  created_at timestamptz not null default now(),
  unique(room_id, sort_order),
  unique(room_id, name)
);

create table if not exists public.team_members (
  id uuid primary key default gen_random_uuid(),
  team_id uuid not null references public.teams(id) on delete cascade,
  display_name text not null,
  sort_order integer not null,
  created_at timestamptz not null default now(),
  unique(team_id, sort_order)
);

create table if not exists public.game_sessions (
  id uuid primary key default gen_random_uuid(),
  room_id uuid not null references public.rooms(id) on delete cascade,
  game_key text not null,
  game_title text not null,
  status text not null default 'playing'
    check (status in ('playing','finished','revealed','cancelled')),
  started_at timestamptz not null default now(),
  finished_at timestamptz,
  revealed_at timestamptz
);

create table if not exists public.game_answer_keys (
  game_session_id uuid primary key references public.game_sessions(id) on delete cascade,
  answer_key jsonb not null,
  created_at timestamptz not null default now()
);

create table if not exists public.team_answers (
  id uuid primary key default gen_random_uuid(),
  game_session_id uuid not null references public.game_sessions(id) on delete cascade,
  team_id uuid not null references public.teams(id) on delete cascade,
  answer jsonb not null,
  submitted_at timestamptz not null default now(),
  is_correct boolean,
  unique(game_session_id, team_id)
);

create index if not exists idx_rooms_status_created on public.rooms(status, created_at desc);
create index if not exists idx_teams_room on public.teams(room_id, sort_order);
create index if not exists idx_game_sessions_room on public.game_sessions(room_id, started_at desc);

alter table public.rooms enable row level security;
alter table public.teams enable row level security;
alter table public.team_members enable row level security;
alter table public.game_sessions enable row level security;
alter table public.team_answers enable row level security;
alter table public.game_answer_keys enable row level security;

drop policy if exists "host only answer keys" on public.game_answer_keys;
create policy "host only answer keys" on public.game_answer_keys
for all using (
  exists (
    select 1 from public.game_sessions gs join public.rooms r on r.id=gs.room_id
    where gs.id=game_session_id and r.host_user_id=auth.uid()
  )
)
with check (
  exists (
    select 1 from public.game_sessions gs join public.rooms r on r.id=gs.room_id
    where gs.id=game_session_id and r.host_user_id=auth.uid()
  )
);

-- Public lobby visibility: only non-closed room summaries are readable.
drop policy if exists "open rooms are visible" on public.rooms;
create policy "open rooms are visible" on public.rooms
for select using (status <> 'closed');

-- A room host can manage only rooms they own.
drop policy if exists "host manages own rooms" on public.rooms;
create policy "host manages own rooms" on public.rooms
for all using (host_user_id = auth.uid())
with check (host_user_id = auth.uid());

-- Team roster is visible for joining an open room; host can manage its roster.
drop policy if exists "roster visible in open rooms" on public.teams;
create policy "roster visible in open rooms" on public.teams
for select using (
  exists (select 1 from public.rooms r where r.id = room_id and r.status <> 'closed')
);

drop policy if exists "host manages teams" on public.teams;
create policy "host manages teams" on public.teams
for all using (
  exists (select 1 from public.rooms r where r.id = room_id and r.host_user_id = auth.uid())
)
with check (
  exists (select 1 from public.rooms r where r.id = room_id and r.host_user_id = auth.uid())
);

drop policy if exists "member roster visible in open rooms" on public.team_members;
create policy "member roster visible in open rooms" on public.team_members
for select using (
  exists (
    select 1 from public.teams t join public.rooms r on r.id=t.room_id
    where t.id=team_id and r.status <> 'closed'
  )
);

drop policy if exists "host manages member roster" on public.team_members;
create policy "host manages member roster" on public.team_members
for all using (
  exists (
    select 1 from public.teams t join public.rooms r on r.id=t.room_id
    where t.id=team_id and r.host_user_id=auth.uid()
  )
)
with check (
  exists (
    select 1 from public.teams t join public.rooms r on r.id=t.room_id
    where t.id=team_id and r.host_user_id=auth.uid()
  )
);

-- Game metadata is visible to room participants. Only the host can mutate it.
drop policy if exists "game sessions visible to room participants" on public.game_sessions;
create policy "game sessions visible to room participants" on public.game_sessions
for select using (
  exists (
    select 1 from public.rooms r
    where r.id=room_id and (
      r.host_user_id=auth.uid() or exists (
        select 1 from public.teams t where t.room_id=r.id and t.device_user_id=auth.uid()
      )
    )
  )
);

drop policy if exists "host manages game sessions" on public.game_sessions;
create policy "host manages game sessions" on public.game_sessions
for all using (
  exists (select 1 from public.rooms r where r.id=room_id and r.host_user_id=auth.uid())
)
with check (
  exists (select 1 from public.rooms r where r.id=room_id and r.host_user_id=auth.uid())
);

-- Answers are readable only by the host and the submitting team's device.
drop policy if exists "team and host read answers" on public.team_answers;
create policy "team and host read answers" on public.team_answers
for select using (
  exists (
    select 1 from public.teams t
    join public.game_sessions gs on gs.id=game_session_id
    join public.rooms r on r.id=gs.room_id
    where t.id=team_id and (
      r.host_user_id=auth.uid() or t.device_user_id=auth.uid()
    )
  )
);

drop policy if exists "team device submits own answer" on public.team_answers;
create policy "team device submits own answer" on public.team_answers
for insert with check (
  exists (
    select 1 from public.teams t
    join public.game_sessions gs on gs.id=game_session_id
    join public.rooms r on r.id=gs.room_id
    where t.id=team_id and t.device_user_id=auth.uid()
      and gs.room_id=t.room_id and gs.status='playing' and r.status='playing'
  )
);

-- NOTE: Team claiming and host state transitions should be exposed as SECURITY DEFINER
-- RPCs with strict validation. Do not grant direct UPDATE on teams or rooms to anon users.
-- Answer correctness must be written only by a trusted server/Edge Function after reveal.

-- Atomically reserve one team for one authenticated device and verify the complete roster.
create or replace function public.claim_team(p_team_id uuid, p_member_ids uuid[])
returns boolean
language plpgsql
security definer
set search_path = public, auth
as $$
declare
  v_team public.teams%rowtype;
  v_room_status text;
  v_valid_count integer;
begin
  if auth.uid() is null then
    raise exception 'Authentication required';
  end if;

  select t.* into v_team
  from public.teams t
  where t.id = p_team_id
  for update;

  if not found then raise exception 'Team not found'; end if;

  select r.status into v_room_status
  from public.rooms r where r.id = v_team.room_id;

  if v_room_status <> 'waiting' then
    raise exception 'Room is not accepting team entries';
  end if;

  if coalesce(array_length(p_member_ids, 1), 0) <> v_team.member_limit then
    raise exception 'Select exactly % team members', v_team.member_limit;
  end if;

  select count(distinct tm.id) into v_valid_count
  from public.team_members tm
  where tm.team_id = p_team_id and tm.id = any(p_member_ids);

  if v_valid_count <> v_team.member_limit then
    raise exception 'Selected members do not match this team roster';
  end if;

  if v_team.device_user_id is not null and v_team.device_user_id <> auth.uid() then
    raise exception 'This team already has an active device';
  end if;

  update public.teams
  set device_user_id = auth.uid(), selected_member_ids = p_member_ids
  where id = p_team_id;

  return true;
end;
$$;

revoke all on function public.claim_team(uuid, uuid[]) from public;
grant execute on function public.claim_team(uuid, uuid[]) to authenticated;
