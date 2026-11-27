from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "calculator-mcp"
    DEBUG: bool = False

    SOVEREIGNEG_BASE_URL: str = "https://backend.sovereigneg.com/v1"
    SOVEREIGNEG_API_KEY: SecretStr
    MODEL_NAME: str = "SovereignEG/Qwen3.8-27B-FP8"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @field_validator("DEBUG", mode="before")
    @classmethod
    def parse_debug(cls, value):
        if isinstance(value, str):
            return value.strip().lower() in {"1", "true", "yes", "on"}
        return value


settings = Settings()
