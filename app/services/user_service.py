"""User service for business logic."""

from typing import List, Optional
from datetime import datetime
from sqlalchemy import select, func, or_
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.db.models.user import User, UserRole
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import get_password_hash, verify_password
from app.core.logging import security_logger


class UserService:
    """User service for managing user operations."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_user(self, user_data: UserCreate) -> User:
        """Create a new user."""
        # Check if user already exists
        existing_user = await self.get_user_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )
        
        # Create user
        user = User(
            email=user_data.email.lower(),
            name=user_data.name,
            password_hash=get_password_hash(user_data.password),
            role=UserRole.USER
        )
        
        self.db.add(user)
        await self.db.flush()
        await self.db.refresh(user)
        
        security_logger.info(f"User created: {user.id} ({user.email})")
        
        return user
    
    async def get_user_by_id(self, user_id: str) -> Optional[User]:
        """Get user by ID."""
        result = await self.db.execute(
            select(User).where(User.id == user_id, User.is_active == True)
        )
        return result.scalar_one_or_none()
    
    async def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        result = await self.db.execute(
            select(User).where(User.email == email.lower())
        )
        return result.scalar_one_or_none()
    
    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate user with email and password."""
        user = await self.get_user_by_email(email)
        
        if not user:
            security_logger.warning(f"Failed login attempt for non-existent user: {email}")
            return None
        
        if not user.is_active:
            security_logger.warning(f"Failed login attempt for inactive user: {email}")
            return None
        
        if not verify_password(password, user.password_hash):
            security_logger.warning(f"Failed login attempt for user: {email} (invalid password)")
            return None
        
        # Update last login
        user.last_login = datetime.utcnow()
        await self.db.flush()
        
        security_logger.info(f"Successful login: {user.id} ({user.email})")
        
        return user
    
    async def update_user(self, user_id: str, update_data: UserUpdate) -> User:
        """Update user information."""
        user = await self.get_user_by_id(user_id)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Check if email is being changed and if it's already in use
        if update_data.email and update_data.email.lower() != user.email:
            existing_user = await self.get_user_by_email(update_data.email)
            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Email already in use"
                )
            user.email = update_data.email.lower()
        
        if update_data.name:
            user.name = update_data.name
        
        if update_data.role:
            user.role = update_data.role
        
        user.updated_at = datetime.utcnow()
        await self.db.flush()
        await self.db.refresh(user)
        
        security_logger.info(f"User updated: {user.id} ({user.email})")
        
        return user
    
    async def delete_user(self, user_id: str) -> bool:
        """Soft delete user."""
        user = await self.get_user_by_id(user_id)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        user.is_active = False
        user.updated_at = datetime.utcnow()
        await self.db.flush()
        
        security_logger.info(f"User deleted (soft): {user.id} ({user.email})")
        
        return True
    
    async def list_users(self, skip: int = 0, limit: int = 10) -> tuple[List[User], int]:
        """List users with pagination."""
        # Get total count
        count_result = await self.db.execute(
            select(func.count(User.id)).where(User.is_active == True)
        )
        total = count_result.scalar()
        
        # Get users
        result = await self.db.execute(
            select(User)
            .where(User.is_active == True)
            .order_by(User.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        users = result.scalars().all()
        
        return list(users), total
    
    async def search_users(self, query: str, skip: int = 0, limit: int = 10) -> tuple[List[User], int]:
        """Search users by name or email."""
        search_pattern = f"%{query}%"
        
        # Get total count
        count_result = await self.db.execute(
            select(func.count(User.id))
            .where(
                User.is_active == True,
                or_(
                    User.name.ilike(search_pattern),
                    User.email.ilike(search_pattern)
                )
            )
        )
        total = count_result.scalar()
        
        # Get users
        result = await self.db.execute(
            select(User)
            .where(
                User.is_active == True,
                or_(
                    User.name.ilike(search_pattern),
                    User.email.ilike(search_pattern)
                )
            )
            .order_by(User.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        users = result.scalars().all()
        
        return list(users), total
