from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import get_current_user, require_permission
from apps.api.models.user import User
from services.jobs.manager import job_manager

router = APIRouter(prefix="/jobs", tags=["Background Job Infrastructure & Celery Workers"])


@router.post("/enqueue")
async def enqueue_background_job(
    task_name: str,
    queue: str = "default",
    payload: dict[str, Any] | None = None,
    current_user: User = Depends(require_permission("workflow.execute")),
) -> dict[str, Any]:
    """Enqueue background async job into Celery priority queues (high, default, low)."""
    return await job_manager.enqueue_job(task_name, queue, payload)


@router.get("/status/{job_id}")
async def get_job_status(
    job_id: str,
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """Check status of background job."""
    return await job_manager.get_job_status(job_id)


@router.get("/telemetry")
async def get_worker_telemetry(
    current_user: User = Depends(require_permission("audit.read")),
) -> dict[str, Any]:
    """Get Celery worker health, active queues, and Dead-Letter Queue (DLQ) status."""
    return await job_manager.get_worker_telemetry()
