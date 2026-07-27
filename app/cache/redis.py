import json
from functools import lru_cache

from redis import Redis

from app.core.config import get_settings


@lru_cache
def get_redis() -> Redis:
    return Redis.from_url(get_settings().redis_url, decode_responses=True)


class SessionCache:
    key = "sessions:all"
    def get(self) -> list[dict] | None:
        value = get_redis().get(self.key)
        return json.loads(value) if value else None
    def set(self, value: list[dict]) -> None:
        get_redis().setex(self.key, get_settings().session_cache_ttl_seconds, json.dumps(value, default=str))
    def invalidate(self) -> None: get_redis().delete(self.key)
