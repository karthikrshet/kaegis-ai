from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # General Project Metadata
    PROJECT_NAME: str = "Aegis AI Platform"
    TAGLINE: str = "Enterprise AI Operating System for Secure, Responsible, Multi-Agent AI Applications"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = Field(default="development", description="development | staging | production")
    DEBUG: bool = True
    API_V1_STR: str = "/api/v1"

    # Security & Auth
    SECRET_KEY: str = Field(default="AEGIS_SUPER_SECRET_KEY_CHANGE_IN_PRODUCTION_2026_ENTERPRISE_GRADE_32_BYTES!", description="JWT secret key")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 1 day
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:8000"]

    # Databases & Queues
    DATABASE_URL: str = "postgresql+asyncpg://aegis_user:aegis_password@localhost:5432/aegis_db"
    SYNC_DATABASE_URL: str = "postgresql+psycopg2://aegis_user:aegis_password@localhost:5432/aegis_db"
    REDIS_URL: str = "redis://localhost:6379/0"
    MONGO_URL: str = "mongodb://aegis_mongo_user:aegis_mongo_password@localhost:27017"
    RABBITMQ_URL: str = "amqp://aegis_user:aegis_password@localhost:5672/"

    # LLM Gateway API Keys & Endpoints
    OPENAI_API_KEY: str | None = None
    AZURE_OPENAI_API_KEY: str | None = None
    AZURE_OPENAI_ENDPOINT: str | None = None
    AZURE_OPENAI_DEPLOYMENT: str | None = None
    ANTHROPIC_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None
    AWS_REGION: str = "us-east-1"
    AWS_BEDROCK_ACCESS_KEY: str | None = None
    AWS_BEDROCK_SECRET_KEY: str | None = None
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    # Vector Databases
    DEFAULT_VECTOR_DB: str = "pgvector"  # pgvector | qdrant | pinecone | chroma | milvus
    PINECONE_API_KEY: str | None = None
    PINECONE_ENVIRONMENT: str | None = None
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str | None = None
    MILVUS_URI: str = "http://localhost:19530"

    # Observability & MLOps
    MLFLOW_TRACKING_URI: str = "http://localhost:5000"
    ENABLE_OPENTELEMETRY: bool = True
    SENTRY_DSN: str | None = None


settings = Settings()
