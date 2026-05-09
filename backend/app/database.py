# Database setup using SQLAlchemy async engine
# -------------------------------------
# Defines the Base class and the async session factory.

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import settings

# Create async engine
engine = create_async_engine(settings.DATABASE_URL, echo=False)

# Async session local
SessionLocal = sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)

# Base class for models
Base = declarative_base()
