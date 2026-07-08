from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from app.config.settings import settings

# Create SQLAlchemy Engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=True,          # Prints SQL queries (good for development)
    pool_pre_ping=True  # Checks DB connection before using it
)

# Base class for all ORM models
Base = declarative_base()