# File: auth.py - Implements all authentication-related APIs. Handles user registration, user login, JWT access token generation, and OAuth2 authentication for Swagger UI.


# Import Required Libraries
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import or_

from core.database import get_db
from core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from models.user import User
from schemas.user import UserCreate, UserLogin


# Authentication Router - Defines the API endpoints for user registration, login, and token generation. It uses FastAPI's APIRouter to group all authentication-related routes under the /auth prefix.
router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# Authentication Home Endpoint - Used to verify that the authentication router is active.
@router.get("/")
def auth_home():
    return {
        "message": "Authentication Route Working"
    }


# Register User - Creates a new user account, hashes the user's password, stores the user in the database, and returns the newly created user ID.
@router.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "user_id": new_user.id
    }


# Login User - Authenticates the user using email and password. Returns a JWT access token upon successful authentication.
@router.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

# Search for the user using either the username or the email.
    existing_user = db.query(User).filter(
        or_(
            User.username == user.username_or_email,
            User.email == user.username_or_email
            )
            ).first()

    if not existing_user:
        return {
            "message": "User not found"
        }

    if not verify_password(
        user.password,
        existing_user.password
    ):
        return {
            "message": "Incorrect password"
        }

    access_token = create_access_token(
        {
            "sub": existing_user.email
        }
    )

    return {
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "user_id": existing_user.id,
            "username": existing_user.username,
            "email": existing_user.email
        }
    }


# OAuth2 Token Endpoint - Generates a JWT access token for Swagger UI using the OAuth2 Password Flow. Validates user credentials and returns the access token upon successful authentication.
@router.post("/token")
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

# Search for the user using either the username or the email.
    existing_user = db.query(User).filter(
        or_(
            User.username == form_data.username,
            User.email == form_data.username
            )
            ).first()

    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username/email or password"
        )

    if not verify_password(
        form_data.password,
        existing_user.password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    access_token = create_access_token(
        {
            "sub": existing_user.email
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }