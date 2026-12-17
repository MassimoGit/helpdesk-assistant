"""Impostazioni dell'applicazione e connessione al database helpdesk_ai."""
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL, create_engine

BASE = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE / ".env", extra="ignore")

    db_user: str
    db_password: SecretStr
    db_host: str
    db_port: int = 5432
    db_name: str
    db_sslmode: str = "require"
    db_schema: str = "helpdesk_ai"
    db_echo: bool = True
    app_name: str = "Helpdesk assistant"
    app_version: str = "0.7.0"
    openrouter_api_key: SecretStr = SecretStr("")

    @property
    def database_url(self) -> URL:
        """Costruisce l'URL di connessione a PostgreSQL dai campi separati."""
        return URL.create(
            "postgresql+psycopg",
            username=self.db_user,
            password=self.db_password.get_secret_value(),
            host=self.db_host,
            port=self.db_port,
            database=self.db_name,
            query={"sslmode": self.db_sslmode},
        )


settings = Settings()

engine = create_engine(
    settings.database_url,
    connect_args={"options": f"-c search_path={settings.db_schema},public"},
    echo=settings.db_echo,
)


def get_settings() -> Settings:
    """Restituisce le impostazioni correnti dell'app per le routes che usano SettingsDep."""
    return settings
