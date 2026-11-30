from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    PROJECT_NAME : str = "Hybrid Product Search"

    DATABASE_URL : str = ""

    CORS_ORIGIN : list[str] = []

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()    

