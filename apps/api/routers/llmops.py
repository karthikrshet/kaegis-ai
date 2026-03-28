from typing import Any

from fastapi import APIRouter, Depends, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from apps.api.middleware.auth import get_current_user, require_permission
from apps.api.models.user import User
from services.llmops.prompts import PromptTemplateRecord, prompt_registry
from services.mlops.mlflow_client import mlflow_tracker
from services.monitoring.metrics import metrics_collector

router = APIRouter(prefix="/ops", tags=["LLMOps, MLOps & Observability"])


@router.post("/prompts/register")
async def register_prompt_template(
    name: str,
    template: str,
    variables: list[str],
    current_user: User = Depends(require_permission("prompt.create")),
) -> PromptTemplateRecord:
    """Register and version control a new prompt template."""
    return prompt_registry.register_prompt(name=name, template=template, variables=variables, author=current_user.full_name)


@router.get("/prompts/{name}")
async def get_prompt_template(
    name: str,
    current_user: User = Depends(get_current_user),
) -> PromptTemplateRecord:
    """Get latest version of a registered prompt template."""
    return prompt_registry.get_latest(name)


@router.post("/experiments/log")
async def log_mlflow_experiment(
    experiment_name: str,
    run_name: str,
    params: dict[str, Any],
    metrics: dict[str, float],
    current_user: User = Depends(require_permission("model.deploy")),
):
    """Log an evaluation or fine-tuning run to MLflow experiment tracking."""
    return mlflow_tracker.log_experiment_run(experiment_name, run_name, params, metrics)


@router.get("/metrics/summary")
async def get_observability_summary(
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """Get real-time system performance, token cost, and latency metrics."""
    return metrics_collector.get_dashboard_summary()


@router.get("/prometheus")
async def get_prometheus_metrics():
    """Prometheus metrics endpoint for scraping."""
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
