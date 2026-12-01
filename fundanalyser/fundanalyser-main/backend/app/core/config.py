import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "FundWise - Mutual Fund Portfolio Intelligence"
    API_V1_STR: str = "/api/v1"
    ENV: str = os.getenv("ENV", "development")
    
    # LLM Settings
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "mock")  # mock, openai, gemini, grok
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GROK_API_KEY: str = os.getenv("GROK_API_KEY", "")
    LLM_MODEL_NAME: str = os.getenv("LLM_MODEL_NAME", "grok-2-latest")
    
    # Timeout and retry settings
    EXTERNAL_API_TIMEOUT_SECONDS: float = 4.0
    LLM_TIMEOUT_SECONDS: float = 10.0
    MAX_RETRIES: int = 2
    
    # Data Provider settings
    MFAPI_BASE_URL: str = "https://api.mfapi.in/mf"
    
    model_config = SettingsConfigDict(case_sensitive=True)

settings = Settings()
