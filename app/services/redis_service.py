"""Redis service for caching and rate limiting."""

import redis.asyncio as redis
from typing import Optional, Any
import json
from app.core.config import settings


class RedisService:
    """Redis service for caching operations."""
    
    def __init__(self):
        self.redis: Optional[redis.Redis] = None
    
    async def connect(self):
        """Connect to Redis."""
        self.redis = await redis.from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True
        )
    
    async def disconnect(self):
        """Disconnect from Redis."""
        if self.redis:
            await self.redis.close()
    
    async def get(self, key: str) -> Optional[Any]:
        """Get value from cache."""
        if not self.redis:
            return None
        
        value = await self.redis.get(key)
        if value:
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                return value
        return None
    
    async def set(self, key: str, value: Any, ttl: int = settings.CACHE_TTL) -> bool:
        """Set value in cache with TTL."""
        if not self.redis:
            return False
        
        if isinstance(value, (dict, list)):
            value = json.dumps(value)
        
        await self.redis.setex(key, ttl, value)
        return True
    
    async def delete(self, key: str) -> bool:
        """Delete key from cache."""
        if not self.redis:
            return False
        
        await self.redis.delete(key)
        return True
    
    async def exists(self, key: str) -> bool:
        """Check if key exists in cache."""
        if not self.redis:
            return False
        
        return await self.redis.exists(key) > 0
    
    async def increment(self, key: str, amount: int = 1) -> int:
        """Increment counter."""
        if not self.redis:
            return 0
        
        return await self.redis.incrby(key, amount)
    
    async def expire(self, key: str, ttl: int) -> bool:
        """Set TTL for key."""
        if not self.redis:
            return False
        
        await self.redis.expire(key, ttl)
        return True
    
    async def check_rate_limit(self, key: str, limit: int, window: int = 60) -> bool:
        """Check if rate limit is exceeded."""
        if not self.redis:
            return False
        
        # Get current count
        current = await self.redis.get(key)
        
        if current is None:
            # First request
            await self.redis.setex(key, window, 1)
            return False
        
        current_count = int(current)
        
        if current_count >= limit:
            return True  # Rate limit exceeded
        
        # Increment counter
        await self.redis.incr(key)
        return False


# Global Redis service instance
redis_service = RedisService()
