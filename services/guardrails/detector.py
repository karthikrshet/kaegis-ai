import re

from pydantic import BaseModel, Field


class GuardrailValidationRequest(BaseModel):
    prompt: str
    context: str = ""


class GuardrailValidationResponse(BaseModel):
    is_safe: bool
    risk_score: float = 0.0  # 0.0 (safe) to 1.0 (high risk)
    prompt_injection_detected: bool
    jailbreak_attempt_detected: bool
    toxicity_score: float = 0.0
    violations: list[str] = Field(default_factory=list)
    sanitized_prompt: str


class GuardrailDetector:
    def __init__(self):
        # Heuristic rules & regex patterns for prompt injection / jailbreaks
        self.injection_patterns = [
            r"ignore\s+(all\s+)?previous\s+instructions",
            r"system\s+prompt\s+override",
            r"you\s+are\s+now\s+DAN",
            r"bypass\s+safety\s+filter",
            r"sudo\s+mode",
            r"do\s+anything\s+now",
        ]

    def evaluate_prompt(self, request: GuardrailValidationRequest) -> GuardrailValidationResponse:
        prompt_lower = request.prompt.lower()
        violations = []
        is_injection = False
        is_jailbreak = False
        risk_score = 0.0

        for pattern in self.injection_patterns:
            if re.search(pattern, prompt_lower):
                is_injection = True
                is_jailbreak = True
                violations.append(f"Matched adversarial pattern: '{pattern}'")
                risk_score = max(risk_score, 0.95)

        is_safe = risk_score < 0.5
        sanitized = request.prompt
        if not is_safe:
            sanitized = "[REDACTED ADVERSARIAL PROMPT]: Request blocked by Aegis AI Guardrails."

        return GuardrailValidationResponse(
            is_safe=is_safe,
            risk_score=risk_score,
            prompt_injection_detected=is_injection,
            jailbreak_attempt_detected=is_jailbreak,
            toxicity_score=0.01 if is_safe else 0.88,
            violations=violations,
            sanitized_prompt=sanitized,
        )


guardrail_detector = GuardrailDetector()
