import re
from typing import Any

from pydantic import BaseModel


class PIIRedactionRequest(BaseModel):
    text: str
    redact_mask: str = "[PII_REDACTED]"


class PIIRedactionResponse(BaseModel):
    original_text: str
    redacted_text: str
    detected_entities: list[dict[str, Any]]
    pii_found_count: int


class PIISanitizer:
    def __init__(self):
        self.patterns = {
            "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
            "PHONE": r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b",
            "CREDIT_CARD": r"\b(?:\d[ -]*?){13,16}\b",
            "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
            "AADHAAR": r"\b\d{4}\s?\d{4}\s?\d{4}\b",
            "PASSPORT": r"\b[A-PR-WYa-pr-wy][1-9]\ds?\d{4}[1-9]\b",
        }

    def sanitize(self, request: PIIRedactionRequest) -> PIIRedactionResponse:
        text = request.text
        entities_found = []
        redacted_text = text

        for entity_type, pattern in self.patterns.items():
            matches = list(re.finditer(pattern, text))
            for m in matches:
                entities_found.append(
                    {
                        "entity_type": entity_type,
                        "value_preview": m.group(0)[:3] + "***",
                        "start": m.start(),
                        "end": m.end(),
                    }
                )
                redacted_text = re.sub(pattern, f"[{entity_type}_REDACTED]", redacted_text)

        return PIIRedactionResponse(
            original_text=text,
            redacted_text=redacted_text,
            detected_entities=entities_found,
            pii_found_count=len(entities_found),
        )


pii_sanitizer = PIISanitizer()
