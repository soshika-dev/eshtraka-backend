"""Centralised configuration using Pydantic settings (v2)."""

from functools import lru_cache
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Load .env automatically (v2 style)
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # App
    app_env: str = Field("development", alias="APP_ENV")
    app_debug: bool = Field(False, alias="APP_DEBUG")
    app_host: str = Field("0.0.0.0", alias="APP_HOST")
    app_port: int = Field(8000, alias="APP_PORT")

    # Provide dev-safe defaults so startup doesn't fail without .env
    secret_key: str = Field("change_me", alias="SECRET_KEY")
    jwt_secret: str = Field("change_me_too", alias="JWT_SECRET")

    allowed_origins: str = Field("*", alias="ALLOWED_ORIGINS")
    default_locale: str = Field("fa-IR", alias="DEFAULT_LOCALE")

    # Database
    db_host: str = Field("localhost", alias="DB_HOST")
    db_port: int = Field(3306, alias="DB_PORT")
    db_name: str = Field("shop", alias="DB_NAME")
    db_user: str = Field("shop", alias="DB_USER")
    db_password: str = Field("", alias="DB_PASSWORD")
    db_pool_size: int = Field(10, alias="DB_POOL_SIZE")
    db_echo: bool = Field(False, alias="DB_ECHO")

    # Redis
    redis_enabled: bool = Field(False, alias="REDIS_ENABLED")
    redis_host: str = Field("localhost", alias="REDIS_HOST")
    redis_port: int = Field(6379, alias="REDIS_PORT")
    redis_db: int = Field(0, alias="REDIS_DB")
    redis_url: Optional[str] = Field(None, alias="REDIS_URL")

    # Celery
    celery_enabled: bool = Field(False, alias="CELERY_ENABLED")
    celery_broker_url: str = Field("redis://localhost:6379/1", alias="CELERY_BROKER_URL")
    celery_result_backend: str = Field("redis://localhost:6379/2", alias="CELERY_RESULT_BACKEND")

    # Rate limiting
    rate_limit_enabled: bool = Field(True, alias="RATE_LIMIT_ENABLED")
    rate_limit_per_minute: int = Field(60, alias="RATE_LIMIT_PER_MINUTE")

    # OTP
    otp_ttl_seconds: int = Field(180, alias="OTP_TTL_SECONDS")
    otp_max_attempts: int = Field(5, alias="OTP_MAX_ATTEMPTS")

    # Payments
    payment_provider: str = Field("dummy", alias="PAYMENT_PROVIDER")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
