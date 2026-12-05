
import time
from app.celery_app import celery_app


@celery_app.task
def test_background_task(name: str):
    print(f"Background task started for {name}")

    time.sleep(5)

    print(f"Background task completed for {name}")

    return {
        "status": "completed",
        "message": f"Hello {name}, your background task is complete!"
    }


@celery_app.task
def failing_background_task():
    raise ValueError("This is a simulated task failure")
