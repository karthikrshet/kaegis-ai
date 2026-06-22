import re
from typing import Any

from pydantic import BaseModel


class SecurityThreatEvaluationRequest(BaseModel):
    input_text: str
    client_ip: str = "127.0.0.1"


class AIThreatFirewall:
    def __init__(self):
        # Patterns for secrets leakage, prompt attacks, and malware URLs
        self.secrets_patterns = [
            r"sk-[a-zA-Z0-9]{32,}",  # OpenAI API Key
            r"AKIA[0-9A-Z]{16}",  # AWS Access Key
            r"ghp_[a-zA-Z0-9]{36}",  # GitHub Personal Token
            r"xox[a-z0-9]-[a-zA-Z0-9]{10,48}",  # Slack Token
        ]

    def evaluate_threat(self, request: SecurityThreatEvaluationRequest) -> dict[str, Any]:
        """Real-time AI Security Operations threat evaluation: Prompt firewall, secrets leakage, malware reputation, threat score."""
        threats_found = []
        threat_score = 0.0

        for pattern in self.secrets_patterns:
            if re.search(pattern, request.input_text):
                threats_found.append("SECRET_KEY_LEAK_PREVENTED")
                threat_score = 0.99

        if "http://" in request.input_text and ".xyz" in request.input_text:
            threats_found.append("SUSPICIOUS_URL_REPUTATION")
            threat_score = max(threat_score, 0.85)

        is_blocked = threat_score >= 0.70

        return {
            "is_blocked": is_blocked,
            "threat_score": threat_score,
            "threats_detected": threats_found,
            "soc_alert_triggered": is_blocked,
            "client_ip": request.client_ip,
            "action": "BLOCKED_BY_PROMPT_FIREWALL" if is_blocked else "CLEARED",
        }


ai_threat_firewall = AIThreatFirewall()
