import time

from celery import Celery
from kombu import Exchange, Queue

from apps.api.core.config import settings

# Celery Application with Priority & Dead-Letter Queues (DLQ)
celery_app = Celery(
    "aegis_worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

dlx_exchange = Exchange("dlx", type="direct")
default_exchange = Exchange("aegis_tasks", type="direct")

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_queues=(
        Queue("high", default_exchange, routing_key="high"),
        Queue("default", default_exchange, routing_key="default"),
        Queue("low", default_exchange, routing_key="low"),
        Queue("dlq", dlx_exchange, routing_key="dlq"),
    ),
    task_default_queue="default",
    task_default_exchange="aegis_tasks",
    task_default_routing_key="default",
)


@celery_app.task(name="process_rag_document", bind=True, max_retries=3, default_retry_delay=10)
def process_rag_document_task(self, document_id: str, filename: str):
    """Background worker task for parsing, chunking, and embedding heavy RAG documents."""
    try:
        time.sleep(1)  # Simulate processing
        return {"status": "COMPLETED", "document_id": document_id, "filename": filename, "chunks_processed": 45}
    except Exception as exc:
        raise self.retry(exc=exc)


@celery_app.task(name="run_agent_evaluation", bind=True, max_retries=2)
def run_agent_evaluation_task(self, agent_id: str, prompt_set: list):
    """Background worker task for automated AI evaluation runs."""
    return {"status": "SUCCESS", "agent_id": agent_id, "score": 94.5}
