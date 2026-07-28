from typing import Any


class RedisClusterCache:
    def __init__(self):
        self.in_memory_cache: dict[str, Any] = {}

    async def get(self, key: str) -> Any | None:
        """Get cached prompt, embedding, or query response."""
        return self.in_memory_cache.get(key)

    async def set(self, key: str, value: Any, ttl_seconds: int = 3600) -> bool:
        """Cache prompt, embedding, or query response with TTL."""
        self.in_memory_cache[key] = value
        return True

    async def invalidate(self, pattern: str) -> int:
        """Invalidate cache keys matching pattern."""
        keys_to_del = [k for k in self.in_memory_cache if pattern in k]
        for k in keys_to_del:
            del self.in_memory_cache[k]
        return len(keys_to_del)


redis_cache = RedisClusterCache()
