from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.eval_lab.benchmark import ModelBenchmarkRequest, benchmark_runner

router = APIRouter(prefix="/eval-lab", tags=["AI Evaluation Lab & Benchmarking"])


@router.post("/run")
async def run_model_benchmark(
    request: ModelBenchmarkRequest,
    current_user: User = Depends(require_permission("model.deploy")),
) -> dict[str, Any]:
    """Execute side-by-side LLM benchmark comparing accuracy, hallucination %, toxicity, cost, and latency."""
    return await benchmark_runner.run_benchmark(request)
