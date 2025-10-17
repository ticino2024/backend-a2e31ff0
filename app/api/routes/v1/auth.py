"""Authentication endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from datetime import timedelta

from app.schemas.user import (
    UserCreate,
    UserResponse,
    UserLogin,
    TokenResponse,
    TokenRefresh,
    PasswordReset,
    PasswordResetConfirm
)
from app.services.user_service import UserService
from app.api.deps import get_user_service, check_rate_limit
from app.core.security import create_access_token, create_refresh_token, verify_token
from app.core.config import settings


router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Create a new user account with email and password",
    responses={
        201: {"description": "User created successfully"},
        409: {"description": "User already exists"},
        422: {"description": "Validation error"}
    },
    dependencies=[Depends(check_rate_limit)]
)
async def register(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service)
):
    """Register a new user."""
    user = await user_service.create_user(user_data)
    return user


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="User login",
    description="Authenticate user with email and password and return JWT tokens",
    responses={
        200: {"description": "Login successful"},
        401: {"description": "Invalid credentials"},
        422: {"description": "Validation error"}
    },
    dependencies=[Depends(check_rate_limit)]
)
async def login(
    login_data: UserLogin,
    user_service: UserService = Depends(get_user_service)
):
    """Authenticate user and return JWT tokens."""
    user = await user_service.authenticate_user(login_data.email, login_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create tokens
    access_token = create_access_token(data={"sub": user.id})
    refresh_token = create_refresh_token(data={"sub": user.id})
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )


@router.post(
    "/refresh",
    response_model=TokenResponse,
    summary="Refresh access token",
    description="Get a new access token using a refresh token",
    responses={
        200: {"description": "Token refreshed successfully"},
        401: {"description": "Invalid or expired refresh token"}
    }
)
async def refresh_token(token_data: TokenRefresh):
    """Refresh access token using refresh token."""
    # Verify refresh token
    payload = verify_token(token_data.refresh_token, token_type="refresh")
    user_id = payload.get("sub")
    
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    # Create new tokens
    access_token = create_access_token(data={"sub": user_id})
    new_refresh_token = create_refresh_token(data={"sub": user_id})
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=new_refresh_token,
        token_type="bearer",
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )


@router.post(
    "/forgot-password",
    status_code=status.HTTP_200_OK,
    summary="Request password reset",
    description="Send password reset email to user",
    responses={
        200: {"description": "Password reset email sent (if user exists)"},
        422: {"description": "Validation error"}
    },
    dependencies=[Depends(check_rate_limit)]
)
async def forgot_password(
    reset_data: PasswordReset,
    user_service: UserService = Depends(get_user_service)
):
    """Request password reset."""
    # Get user by email
    user = await user_service.get_user_by_email(reset_data.email)
    
    # Always return success even if user doesn't exist (security best practice)
    # In production, you would send an email with reset token here
    
    return {"message": "If the email exists, a password reset link has been sent"}


@router.post(
    "/reset-password",
    status_code=status.HTTP_200_OK,
    summary="Reset password",
    description="Reset user password using reset token",
    responses={
        200: {"description": "Password reset successful"},
        401: {"description": "Invalid or expired reset token"},
        422: {"description": "Validation error"}
    }
)
async def reset_password(reset_data: PasswordResetConfirm):
    """Reset user password."""
    # In production, you would verify the reset token and update the password
    # For now, this is a placeholder implementation
    
    return {"message": "Password reset successful"}
