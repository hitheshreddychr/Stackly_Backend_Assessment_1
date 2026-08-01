# File: security.py - Handles application security by providing password hashing, password verification, JWT token generation, JWT validation, and OAuth2-based user authentication.


# Import Required Libraries
from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from core.database import get_db
from models.user import User

from passlib.context import CryptContext
from datetime import datetime, timedelta


# Password Hashing Configuration - Uses bcrypt algorithm to securely hash and verify user passwords.
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


# JWT Configuration - Stores JWT secret key, encryption algorithm, token expiration time, and OAuth2 scheme.
SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/token"
)


# Hash Password - Converts a plain text password into a secure bcrypt hash.
def hash_password(password: str):
    return pwd_context.hash(password)


# Verify Password - Compares the entered password with the stored hashed password.
def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)


# Create Access Token - Generates a JWT access token containing user information and expiration time.
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update(
        {
            "exp": expire
        }
    )
    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return encoded_jwt


# Get Current User - Validates the JWT token, extracts the user email, retrieves the user from the database, and returns the authenticated user.
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid authentication credentials"
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")
        if email is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(
        User.email == email
    ).first()

    if user is None:
        raise credentials_exception
    return user