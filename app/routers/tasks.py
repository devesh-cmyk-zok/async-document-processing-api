
from fastapi import APIRouter
from app.tasks.document_tasks import test_background_task

from celery.result import AsyncResult
from app.celery_app import celery_app

from app.tasks.document_tasks import failing_background_task

router = APIRouter(prefix="/tasks", tags=["Background Tasks"])


@router.post("/test")
def trigger_background_task(name: str):
    task = test_background_task.delay(name)

    return {
        "message": "Background task submitted successfully",
        "task_id": task.id
    }



@router.get("/{task_id}")
def get_task_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)

    response = {
        "task_id": task_id,
        "status": task_result.status
    }

    if task_result.successful():
        response["result"] = task_result.result

    elif task_result.failed():
        response["error"] = str(task_result.result)

    return response


@router.post("/test-failure")
def trigger_failing_task():
    task = failing_background_task.delay()

    return {
        "message": "Failing task submitted",
        "task_id": task.id
    }
