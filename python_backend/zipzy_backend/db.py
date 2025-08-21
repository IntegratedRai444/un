import os
from typing import Generator
from sqlmodel import SQLModel
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

DEFAULT_DB_URL = "sqlite:///./zipzy.db"
DB_URL = os.environ.get("ZIPZY_DATABASE_URL", DEFAULT_DB_URL)

# For SQLite, check_same_thread must be False for multithreaded FastAPI
engine = create_engine(DB_URL, connect_args={"check_same_thread": False} if DB_URL.startswith("sqlite") else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_all_tables() -> None:
    SQLModel.metadata.create_all(bind=engine)