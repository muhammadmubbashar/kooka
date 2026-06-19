"""Centralised application configuration.

Single source of truth for all settings in Kooka. Every layer imports
`settings` from here rather than reading environment variables or
hardcoding values directly.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings, loaded and validated from the environment.

    Values come from environment variables (and a local .env file in
    development). Pydantic validates types at startup, so a
    misconfigured environment fails loudly and immediately rather than
    causing a confusing bug deep in the application later.
    """

    # Application
    app_name: str = "Kooka"
    environment: str = "development"  # development | staging | production
    debug: bool = True

    # Database (used by future ingestion/storage layers)
    database_url: str = "postgresql://localhost:5432/kooka"

    # LLM provider (used by future RAG/agent layers)
    llm_api_key: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


# One shared instance, imported everywhere:
#   from config.settings import settings
settings = Settings()