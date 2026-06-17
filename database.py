import logging
from typing import List, TypedDict
from supabase import Client, create_client

logger = logging.getLogger(__name__)

DEFAULT_TABLE_NAME = "contacts"

class Contact(TypedDict):
    id: int
    nome: str
    telefone: str

def get_supabase_client(url: str, key: str) -> Client:
    try:
        client = create_client(url, key)
        logger.info("Cliente Supabase inicializado com sucesso.")
        return client
    except Exception:
        logger.exception("Falha ao inicializar o cliente Supabase.")
        raise

def fetch_contacts(
    client: Client, table_name: str = DEFAULT_TABLE_NAME, limit: int = 3
) -> List[Contact]:
    try:
        response = (
            client.table(table_name)
            .select("id, nome, telefone")
            .limit(limit)
            .execute()
        )
        contacts: List[Contact] = response.data or []

        if contacts:
            logger.info("%d contato(s) encontrado(s) na tabela '%s'.", len(contacts), table_name)
        else:
            logger.warning("Nenhum contato encontrado na tabela '%s'.", table_name)

        return contacts
    except Exception:
        logger.exception("Erro ao buscar contatos na tabela '%s'.", table_name)
        return []