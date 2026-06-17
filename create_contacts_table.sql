create table if not exists public.contacts (
    id bigint generated always as identity primary key,
    nome text not null,
    telefone text not null,
    created_at timestamp with time zone not null default now()
);

comment on table public.contacts is 'Contatos que recebem notificações via WhatsApp.';