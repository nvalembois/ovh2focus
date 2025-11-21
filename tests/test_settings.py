import os
import pytest
from unittest import mock
from pydantic_settings import BaseSettings
from typing import Any, Dict, Self

from ovh2focus.settings.settings import Settings, LogLevel, get_settings


class ValueSetting:
    value: str
    result: Any
    default: Any

    def __init__(self, value: str, result: Any, default: Any) -> Self:
        self.value = value
        self.result = result
        self.default = default


SETTINGS: Dict[str, ValueSetting] = {
    "LOG_LEVEL": ValueSetting("DEBUG", LogLevel.DEBUG, LogLevel.INFO),
}


def validate_default(settings: Settings, config: Dict[str, ValueSetting]) -> None:
    assert isinstance(settings, BaseSettings)
    key: str
    result: ValueSetting
    for key, result in config.items():
        assert getattr(settings, key, "key not found") == result.default


def validate_settings(settings: Settings, config: Dict[str, ValueSetting]) -> None:
    assert isinstance(settings, BaseSettings)
    key: str
    result: ValueSetting
    for key, result in config.items():
        assert getattr(settings, key, "key not found") == result.result


def test_settings_defaults() -> None:
    """Test the default settings results."""
    settings = Settings()
    validate_default(settings, SETTINGS)


@mock.patch.dict(os.environ, {f"OVH2FOCUS_{key}": value.value for key, value in SETTINGS.items()})
def test_settings_from_env() -> None:
    """Test the settings from env."""
    settings = Settings()
    validate_settings(settings, SETTINGS)


DOTENV_FILE_PATH: str = "tests/tests.env"


@pytest.fixture
def configure_dotenv():
    """Crée le fichier dotenv pour les tests"""
    # Setup
    with open(file=DOTENV_FILE_PATH, mode="w") as file:
        for key, result in SETTINGS.items():
            file.write(f"OVH2FOCUS_{key}={result.value}\n")
    # Test
    yield DOTENV_FILE_PATH
    # Cleanup
    os.remove(DOTENV_FILE_PATH)


def test_settings_from_dotenv(configure_dotenv) -> None:
    """Test the settings from env."""
    settings = Settings(_env_file=configure_dotenv, _env_file_encoding="utf-8")
    validate_settings(settings, SETTINGS)

def test_settings_singleton(configure_dotenv) -> None:
    """Test the settings from singleton using dotenv."""
    settings = get_settings(_env_file=configure_dotenv, _env_file_encoding="utf-8")
    validate_settings(settings, SETTINGS)
    settings = get_settings()
    validate_settings(settings, SETTINGS)

if __name__ == "__main_":
    unittest.main()
