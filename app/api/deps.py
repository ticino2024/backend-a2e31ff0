"""Shared API dependencies."""

from typing import Generator, List
from fastapi import Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.core.security import get_current_user_id
from app.services.user_service import UserService
from app.services.redis_service import redis_service
from app.db.models.user import User, UserRole
from app.core.config import settings


async def get_user_service(db: AsyncSession = Depends(get_db)) -> UserService:
    """Get user service dependency."""
    return UserService(db)


async def get_current_user(
    user_id: str = Depends(get_current_user_id),
    user_service: UserService = Depends(get_user_service)
) -> User:
    """Get current authenticated user."""
    user = await user_service.get_user_by_id(user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )
    
    return user


def require_role(required_roles: List[UserRole]):
    """Dependency to require specific roles."""
    async def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in required_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return current_user
    
    return role_checker


async def check_rate_limit(request: Request):
    """Check rate limiting for requests."""
    if not settings.RATE_LIMIT_ENABLED:
        return
    
    # Get client IP
    client_ip = request.client.host
    
    # Create rate limit key
    rate_key = f"rate_limit:{request.url.path}:{client_ip}"
    
    # Check rate limit
    is_limited = await redis_service.check_rate_limit(
        rate_key,
        limit=settings.RATE_LIMIT_PER_MINUTE,
        window=60
    )
    
    if is_limited:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded. Please try again later."
        )


# Role-based dependencies
require_admin = require_role([UserRole.ADMIN])
require_admin_or_moderator = require_role([UserRole.ADMIN, UserRole.MODERATOR])
