"""User management endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import Optional
import math

from app.schemas.user import UserResponse, UserCreate, UserUpdate
from app.schemas.common import PaginatedResponse
from app.services.user_service import UserService
from app.api.deps import (
    get_user_service,
    get_current_user,
    require_admin,
    require_admin_or_moderator,
    check_rate_limit
)
from app.db.models.user import User


router = APIRouter()


@router.get(
    "",
    response_model=PaginatedResponse[UserResponse],
    summary="List all users",
    description="Get a paginated list of all users (admin only)",
    responses={
        200: {"description": "Users retrieved successfully"},
        403: {"description": "Insufficient permissions"}
    },
    dependencies=[Depends(require_admin)]
)
async def list_users(
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Page size"),
    user_service: UserService = Depends(get_user_service)
):
    """List all users with pagination."""
    skip = (page - 1) * size
    users, total = await user_service.list_users(skip=skip, limit=size)
    
    pages = math.ceil(total / size) if total > 0 else 0
    
    return PaginatedResponse(
        data=[UserResponse.from_orm(user) for user in users],
        total=total,
        page=page,
        size=size,
        pages=pages
    )


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
    description="Create a new user (admin only)",
    responses={
        201: {"description": "User created successfully"},
        403: {"description": "Insufficient permissions"},
        409: {"description": "User already exists"}
    },
    dependencies=[Depends(require_admin), Depends(check_rate_limit)]
)
async def create_user(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(require_admin)
):
    """Create a new user."""
    user = await user_service.create_user(user_data)
    return user


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get user by ID",
    description="Get a specific user by their ID",
    responses={
        200: {"description": "User retrieved successfully"},
        404: {"description": "User not found"}
    }
)
async def get_user(
    user_id: str,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    """Get user by ID."""
    user = await user_service.get_user_by_id(user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    summary="Update user",
    description="Update user information",
    responses={
        200: {"description": "User updated successfully"},
        403: {"description": "Insufficient permissions"},
        404: {"description": "User not found"},
        409: {"description": "Email already in use"}
    }
)
async def update_user(
    user_id: str,
    update_data: UserUpdate,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    """Update user information."""
    # Users can update their own profile, admins can update any profile
    if current_user.id != user_id and current_user.role.value != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions"
        )
    
    # Only admins can change roles
    if update_data.role and current_user.role.value != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can change user roles"
        )
    
    user = await user_service.update_user(user_id, update_data)
    return user


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete user",
    description="Soft delete a user (admin only)",
    responses={
        204: {"description": "User deleted successfully"},
        403: {"description": "Insufficient permissions"},
        404: {"description": "User not found"}
    },
    dependencies=[Depends(require_admin)]
)
async def delete_user(
    user_id: str,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(require_admin)
):
    """Delete user (soft delete)."""
    await user_service.delete_user(user_id)
    return None


@router.get(
    "/search",
    response_model=PaginatedResponse[UserResponse],
    summary="Search users",
    description="Search users by name or email",
    responses={
        200: {"description": "Search results retrieved successfully"}
    },
    dependencies=[Depends(require_admin_or_moderator)]
)
async def search_users(
    q: str = Query(..., min_length=1, description="Search query"),
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Page size"),
    user_service: UserService = Depends(get_user_service)
):
    """Search users by name or email."""
    skip = (page - 1) * size
    users, total = await user_service.search_users(query=q, skip=skip, limit=size)
    
    pages = math.ceil(total / size) if total > 0 else 0
    
    return PaginatedResponse(
        data=[UserResponse.from_orm(user) for user in users],
        total=total,
        page=page,
        size=size,
        pages=pages
    )
