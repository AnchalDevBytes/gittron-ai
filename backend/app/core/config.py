from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    # Application
    app_name: str = "Gittron AI"
    app_env: Literal["development", "staging", "production", "test"] = "development"
    api_v1_prefix: str = "/api/v1"
    debug: bool = False

    # Database (required — fail fast if missing)
    database_url: str = Field(..., min_length=1)

    # Redis
    redis_url: str = "redis://localhost:6380/0"

    # CORS — comma-separated string in .env (e.g. "https://app.com,http://localhost:3000")
    cors_origins: str = "http://localhost:3000"

    # AI (optional until Phase 5; enforce non-empty when calling Gemini)
    gemini_api_key: SecretStr = SecretStr("")
    gemini_model: str = ""

    @property
    def cors_origins_list(self) -> list[str]:
        return [
            origin.strip().rstrip("/")
            for origin in self.cors_origins.split(",")
            if origin.strip()
        ]
    
    @property 
    def is_production(self) -> bool:
        return self.app_env == "production"

@lru_cache
def get_settings() -> Settings:
    return Settings()
