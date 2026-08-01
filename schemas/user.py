# File: user.py - Defines the User database model using SQLAlchemy ORM. It represents the users table and its columns in the MySQL database.


# Import Required Library
from pydantic import BaseModel


# User Registration Schema - Validates the request body for user registration.
class UserCreate(BaseModel):

    username: str
    email: str
    password: str


# User Login Schema - Validates the request body for user authentication.
class UserLogin(BaseModel):

    email: str
    password: str