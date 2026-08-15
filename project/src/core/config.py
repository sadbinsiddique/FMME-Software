from pathlib import Path
import os

from dotenv import load_dotenv
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
ROOT_ENV_FILE = Path(__file__).resolve().parents[3] / ".env"

load_dotenv(PROJECT_ENV_FILE)
load_dotenv(ROOT_ENV_FILE, override=False)


def get_value(key: str, default: str) -> str:
    value = os.getenv(key)
    if value is None or value == "":
        return default
    return value


def get_bool_value(key: str, default: bool) -> bool:
    value = os.getenv(key)
    if value is None or value == "":
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def get_int_value(key: str, default: int) -> int:
    value = os.getenv(key)
    if value is None or value == "":
        return default
    return int(value)


class Settings(BaseSettings):
    APP_NAME: str = get_value("APP_NAME", "")
    APP_ENV: str = get_value("APP_ENV", "")
    DEBUG: bool = get_bool_value("DEBUG", "")
    DATABASE_URL: str = get_value("DATABASE_URL", "")
    SECRET_KEY: str = get_value("SECRET_KEY", "")
    ALGORITHM: str = get_value("ALGORITHM", "")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = get_int_value("ACCESS_TOKEN_EXPIRE_MINUTES", "")

    # Kafka
    KAFKA_BOOTSTRAP_SERVERS: str = get_value("KAFKA_BOOTSTRAP_SERVERS", "")
    KAFKA_TOPIC: str = get_value("KAFKA_TOPIC", "")
    KAFKA_CLIENT_ID: str = get_value("KAFKA_CLIENT_ID", "")
    KAFKA_SECURITY_PROTOCOL: str = get_value("KAFKA_SECURITY_PROTOCOL", "")
    KAFKA_SASL_MECHANISM: str = get_value("KAFKA_SASL_MECHANISM", "")
    KAFKA_USERNAME: str = get_value("KAFKA_USERNAME", "")
    KAFKA_PASSWORD: str = get_value("KAFKA_PASSWORD", "")
    KAFKA_SSL_CA_FILE: str = get_value("KAFKA_SSL_CA_FILE", "")

    model_config = SettingsConfigDict(case_sensitive=True, extra="ignore")

    @field_validator("DATABASE_URL")
    @classmethod
    def validate_database_url(cls, value: str) -> str:
        if not value:
            raise ValueError("DATABASE_URL is required for non-SQLite production setup.")

        normalized = value.replace("postgres://", "postgresql://", 1)
        if not normalized.startswith("postgresql://"):
            raise ValueError("DATABASE_URL must be a PostgreSQL connection string.")
        return normalized


settings = Settings()
