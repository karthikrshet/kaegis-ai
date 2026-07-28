import hashlib
from typing import Any

from pydantic import BaseModel, Field


class FeatureFlagEvaluationRequest(BaseModel):
    flag_key: str
    user_id: str
    environment: str = "production"
    user_attributes: dict[str, Any] = Field(default_factory=dict)


class FeatureFlagEvaluator:
    def __init__(self):
        # Demo flag registry with percentage rollout & targeting rules
        self.flags = {
            "enable_deepseek_v3": {"percentage": 50, "enabled": True, "kill_switch": False},
            "enable_v2_rag_reranker": {"percentage": 100, "enabled": True, "kill_switch": False},
            "enable_realtime_soc_firewall": {"percentage": 100, "enabled": True, "kill_switch": False},
        }

    def evaluate(self, request: FeatureFlagEvaluationRequest) -> dict[str, Any]:
        """Evaluate feature flag for user using hash-based percentage rollout and kill switches."""
        flag = self.flags.get(request.flag_key)
        if not flag or not flag["enabled"] or flag["kill_switch"]:
            return {"flag_key": request.flag_key, "is_enabled": False, "reason": "DISABLED_OR_KILLED"}

        # Percentage rollout hash calculation
        hash_val = int(hashlib.md5(f"{request.flag_key}:{request.user_id}".encode()).hexdigest(), 16)
        user_bucket = hash_val % 100

        is_enabled = user_bucket < flag["percentage"]
        return {
            "flag_key": request.flag_key,
            "is_enabled": is_enabled,
            "user_bucket": user_bucket,
            "percentage_rollout": flag["percentage"],
            "reason": "TARGETING_MATCH",
        }


feature_flag_evaluator = FeatureFlagEvaluator()
