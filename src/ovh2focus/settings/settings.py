from typing import Optional, Annotated, Self, Protocol
from enum import Enum
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator, AliasChoices, SecretStr, Field


class LogLevel(str, Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"


class Settings(BaseSettings):
    """
    Application configuration class loading settings from .env or environment variables.
    """

    # Settings loader config
    model_config = SettingsConfigDict(
        cli_prog_name="ovh2focus",
        case_sensitive=True,
        enable_decoding=False,  # disable JSON parsing
        env_file=".env",
        env_file_encoding="utf-8",  # .env file support
        env_prefix="OVH2FOCUS_",
        env_parse_enum=True,
        extra="ignore",
    )

    # Log settings
    LOG_LEVEL: LogLevel = Field(
        default=LogLevel.INFO,
        description="Set log_level. Valid values are [DEBUG,INFO,WARNING,ERROR]",
        frozen=True,
    )
    # SECRET_KEY: SecretStr = SecretStr("default-secret-key")

# Singleton pattern
def get_settings(*args, **kwargs) -> Settings:
    if not hasattr(get_settings, "instance"):
        get_settings.instance = Settings(*args, **kwargs)
    return get_settings.instance
