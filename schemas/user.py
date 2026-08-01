# File: user.py - Defines the User database model using SQLAlchemy ORM. It represents the users table and its columns in the MySQL database.


# Import Required Library
from pydantic import BaseModel


# User Registration Schema - Validates the request body for user registration.
class UserCreate(BaseModel):
    username: str
    email: str
    password: str


# User Login Schema - This schema is used when an existing user logs into the application. The user can enter either their username or email along with their password.
class UserLogin(BaseModel):
    username_or_email: str
    password: str