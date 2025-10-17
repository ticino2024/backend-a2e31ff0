"""User profile endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.user import UserResponse, ProfileUpdate
from app.services.user_service import UserService
from app.api.deps import get_user_service, get_current_user
from app.db.models.user import User


router = APIRouter()


@router.get(
    "",
    response_model=UserResponse,
    summary="Get current user profile",
    description="Get the profile of the currently authenticated user",
    responses={
        200: {"description": "Profile retrieved successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def get_profile(current_user: User = Depends(get_current_user)):
    """Get current user profile."""
    return current_user


@router.put(
    "",
    response_model=UserResponse,
    summary="Update current user profile",
    description="Update the profile of the currently authenticated user",
    responses={
        200: {"description": "Profile updated successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def update_profile(
    profile_data: ProfileUpdate,
    current_user: User = Depends(get_current_user),
    user_service: UserService = Depends(get_user_service)
):
    """Update current user profile."""
    from app.schemas.user import UserUpdate
    
    # Convert ProfileUpdate to UserUpdate
    update_data = UserUpdate(name=profile_data.name)
    
    user = await user_service.update_user(current_user.id, update_data)
    return user


@router.post(
    "/avatar",
    summary="Upload profile avatar",
    description="Upload a profile avatar for the current user",
    responses={
        200: {"description": "Avatar uploaded successfully"},
        401: {"description": "Not authenticated"}
    }
)
async def upload_avatar(current_user: User = Depends(get_current_user)):
    """Upload profile avatar."""
    # This is a placeholder for avatar upload functionality
    # In production, you would handle file upload and storage here
    
    return {
        "message": "Avatar upload endpoint - implementation pending",
        "user_id": current_user.id
    }
