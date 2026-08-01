# File: database.py - This file configures the MySQL database connection using SQLAlchemy. It creates the database engine, session factory, declarative base, and provides a database session dependency for FastAPI routes.

# Import Required Libraries
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Load Environment Variables
load_dotenv()


# Read Database Configuration from .env file
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")


# Build Database Connection URL
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


# Create SQLAlchemy Engine - Responsible for establishing the database connection.
engine = create_engine(DATABASE_URL)


# Create Session Factory - Generates database sessions for every request.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base Class - Used by all SQLAlchemy models.
Base = declarative_base()


# Database Dependency - Provides a database session and automatically closes it after each request.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()