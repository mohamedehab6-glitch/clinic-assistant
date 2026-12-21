from pathlib import Path

from pydantic import FilePath, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.core.enums import LogLevel

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    """All settings, checked when the app starts."""

    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", extra="ignore", validate_default=True)

    LOG_LEVEL: LogLevel = LogLevel.INFO
    LLM_BASE_URL: str
    LLM_API_KEY: SecretStr
    LLM_MODEL: str
    CLINIC_INFO_PATH: FilePath = BASE_DIR / "clinic_info.md"
