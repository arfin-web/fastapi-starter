from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Pydantic reads these values from your .env file automatically.
    If a required value is missing, it throws an error at startup — 
    so you catch config problems immediately.
    """
    DATABASE_URL: str

    # This tells pydantic-settings to read from .env file
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# Create a single instance — import this everywhere
settings = Settings()