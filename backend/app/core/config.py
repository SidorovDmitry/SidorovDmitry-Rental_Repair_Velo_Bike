from pydantic_settings import BaseSettings
from typing import Optional
import secrets


class Settings(BaseSettings):
    PROJECT_NAME: str = "Rental_Repair_Velo_Bike"
    VERSION: str = "1.0.0"

    # Database - используем SQLite для разработки
    DATABASE_URL: str = "sqlite:///./test.db"

    # Для PostgreSQL (закомментировано)
    # DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/velo"

    # YooKassa
    YOOKASSA_SHOP_ID: Optional[str] = None
    YOOKASSA_SECRET_KEY: Optional[str] = None

    # JWT
    JWT_SECRET: str = secrets.token_urlsafe(32)
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Admin
    FIRST_SUPERUSER_EMAIL: Optional[str] = "admin@example.com"
    FIRST_SUPERUSER_PASSWORD: Optional[str] = "admin123"

    # CORS
    BACKEND_CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:8000"]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()