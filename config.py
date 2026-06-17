import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    supabase_url: str
    supabase_key: str
    zapi_instance_id: str
    zapi_token: str
    zapi_client_token: str
    max_contacts: int = 3

def _get_required_env(var_name: str) -> str:
    value = os.getenv(var_name)
    if not value:
        raise EnvironmentError(f"Variável de ambiente '{var_name}' não definida.")
    return value

def load_settings() -> Settings:
    return Settings(
        supabase_url=_get_required_env("SUPABASE_URL"),
        supabase_key=_get_required_env("SUPABASE_KEY"),
        zapi_instance_id=_get_required_env("ZAPI_INSTANCE_ID"),
        zapi_token=_get_required_env("ZAPI_TOKEN"),
        zapi_client_token=_get_required_env("ZAPI_CLIENT_TOKEN"),
    )