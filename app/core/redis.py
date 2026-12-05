
from redis import Redis
from app.core.config import settings


def create_redis_client():
    redis_client = Redis.from_url(
        settings.REDIS_URL,
        decode_responses=True
    )

    return redis_client
