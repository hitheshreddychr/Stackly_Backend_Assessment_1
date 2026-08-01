# File: users.py - Implements user-related APIs. These endpoints are protected using JWT authentication and can only be accessed by authenticated users.


# Import Required Libraries
from fastapi import APIRouter, Depends

from core.security import get_current_user
from models.user import User


# User Router - Defines the API endpoints for user-related operations. It uses FastAPI's APIRouter to group all user-related routes under the /users prefix.
router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# Get Current User - Returns the authenticated user's profile information after validating the JWT token.
@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user)
):

    return {
        "user_id": current_user.id,
        "username": current_user.username,
        "email": current_user.email
    }