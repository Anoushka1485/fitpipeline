from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://fitpipeline:fitpipeline@localhost:5432/fitpipeline"
    duckdb_path: str = "./data/fitpipeline.duckdb"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2"
    app_env: str = "development"
    secret_key: str = "change-me-in-production"
    api_port: int = 8000

    class Config:
        env_file = ".env"


settings = Settings()
