from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Central place for all app configuration.

    Pydantic reads these values from environment variables (or a .env file)
    and validates their types automatically. This replaces the pattern of
    scattering `process.env.X` calls throughout a Node app -- here, config
    is a single typed object you import wherever you need it, and the app
    refuses to start if something required is missing or the wrong type.
    """

    database_url: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
