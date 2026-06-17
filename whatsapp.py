import logging
import requests

logger = logging.getLogger(__name__)

ZAPI_BASE_URL = "https://api.z-api.io"
REQUEST_TIMEOUT_SECONDS = 15

def build_zapi_url(instance_id: str, token: str) -> str:
    return f"{ZAPI_BASE_URL}/instances/{instance_id}/token/{token}/send-text"

def send_whatsapp_message(
    phone: str, message: str, instance_id: str, token: str, client_token: str
) -> bool:
    url = build_zapi_url(instance_id, token)
    headers = {"Content-Type": "application/json", "Client-Token": client_token}
    payload = {"phone": phone, "message": message}

    try:
        response = requests.post(
            url, json=payload, headers=headers, timeout=REQUEST_TIMEOUT_SECONDS
        )
        response.raise_for_status()
        logger.info("Mensagem enviada com sucesso para %s.", phone)
        return True
    except requests.exceptions.RequestException as e:
        logger.error("Falha no envio para %s: %s", phone, e)
        return False