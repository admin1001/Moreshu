from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "墨枢 Moreshu"
    DATABASE_URL: str = "mysql+pymysql://root:123456@localhost:3306/moreshu?charset=utf8mb4"
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7天
    API_V1_STR: str = "/api/v1"

    class Config:
        env_file = ".env"

settings = Settings()