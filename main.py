"""
Ponto de entrada da aplicação.
Orquestra o fluxo de busca de contatos no Supabase e envio via Z-API.
"""

import logging
import sys

from config import Settings, load_settings
from database import Contact, fetch_contacts, get_supabase_client
from whatsapp import send_whatsapp_message

MESSAGE_TEMPLATE = "Olá, {nome}! Tudo bem com você?"

logger = logging.getLogger(__name__)


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def build_message(nome: str) -> str:
    return MESSAGE_TEMPLATE.format(nome=nome)


def process_contact(contact: Contact, settings: Settings) -> bool:
    contact_id = contact.get("id")
    nome = contact.get("nome") or "Contato"
    telefone = contact.get("telefone")

    if not telefone:
        logger.warning(
            "Contato '%s' (id=%s) não possui telefone. Pulando envio.",
            nome,
            contact_id,
        )
        return False

    mensagem = build_message(nome)

    return send_whatsapp_message(
        phone=telefone,
        message=mensagem,
        instance_id=settings.zapi_instance_id,
        token=settings.zapi_token,
        client_token=settings.zapi_client_token,
    )


def main() -> None:
    configure_logging()
    logger.info("Iniciando processo de envio de mensagens via WhatsApp.")

    try:
        settings = load_settings()
    except EnvironmentError as exc:
        logger.critical("Erro de configuração: %s", exc)
        sys.exit(1)

    try:
        supabase_client = get_supabase_client(
            settings.supabase_url, settings.supabase_key
        )
    except Exception:
        logger.critical("Falha ao conectar ao Supabase.")
        sys.exit(1)

    contacts = fetch_contacts(supabase_client, limit=settings.max_contacts)

    if not contacts:
        logger.warning("Nenhum contato encontrado. Encerrando.")
        return

    total = len(contacts)
    sucesso = sum(1 for contact in contacts if process_contact(contact, settings))

    logger.info("Processo finalizado: %d/%d mensagem(ns) enviada(s).", sucesso, total)


if __name__ == "__main__":
    main()