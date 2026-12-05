
from fastapi import APIRouter, Depends, HTTPException, Request
from redis import Redis
from redis.exceptions import RedisError

from app.schemas.health import HealthResponse


router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


def get_redis(request: Request) -> Redis:
    return request.app.state.redis


@router.get("/", response_model=HealthResponse)
def health_check():
    return {
        "status": "healthy",
        "message": "Application is running",
        "application": "Async Document Processing API"
    }


@router.get("/redis")
def redis_health(
    redis: Redis = Depends(get_redis)
):
    try:
        redis.ping()

        return {
            "status": "healthy",
            "message": "Redis connection successful"
        }

    except RedisError:
        raise HTTPException(
            status_code=503,
            detail="Redis connection failed"
        )
