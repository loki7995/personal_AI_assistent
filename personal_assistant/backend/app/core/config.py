from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Personal AI Assistant API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Database Settings
    SQLALCHEMY_DATABASE_URL: str = "sqlite:///./assistant.db"
    
    # Application Defaults
    DEFAULT_PAGE_LIMIT: int = 45

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()   