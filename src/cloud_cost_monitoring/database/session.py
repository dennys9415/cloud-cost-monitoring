"""Database session management."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from typing import Generator

from .models import Base

# Global variables
engine = None
SessionLocal = None

async def init_db(database_url: str):
    """Initialize database connection."""
    global engine, SessionLocal
    
    engine = create_engine(database_url)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    # Create tables
    Base.metadata.create_all(bind=engine)

def get_db() -> Generator:
    """Get database session."""
    if SessionLocal is None:
        raise RuntimeError("Database not initialized")
    
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()