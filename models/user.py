# File: user.py - Defines the User database model using SQLAlchemy ORM. It represents the users table and its columns in the MySQL database.


# Import Required Libraries
from sqlalchemy import Column, Integer, String

from core.database import Base


# User Model - Represents the users table in the MySQL database.
class User(Base):
    __tablename__ = "users"

    # Primary Key
    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # User's Name
    username = Column(
        String(100),
        nullable=False
    )

    # User Email
    email = Column(
        String(100),
        unique=True,
        nullable=False
    )

    # Hashed Password
    password = Column(
        String(255),
        nullable=False
    )