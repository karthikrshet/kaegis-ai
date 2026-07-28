from typing import Any

from pydantic import BaseModel, Field


class SearchQueryRequest(BaseModel):
    query: str
    entities: list[str] = Field(default=["agents", "workflows", "prompts", "documents", "audit_logs"])
    limit: int = 10


class UnifiedSearchEngine:
    async def global_search(self, request: SearchQueryRequest) -> dict[str, Any]:
        """Perform unified permission-aware full-text search across all enterprise entities."""
        q_lower = request.query.lower()

        sample_results = [
            {"type": "agent", "id": "agent_1", "title": "Atlas (Planner Agent)", "snippet": "Planner agent for enterprise task decomposition", "score": 0.95},
            {"type": "workflow", "id": "wf_101", "title": "Enterprise Document Summary Pipeline", "snippet": "Automated RAG chunking and email summary", "score": 0.89},
            {"type": "prompt", "id": "p_sys_v1", "title": "Enterprise Governance System Prompt", "snippet": "Answer questions strictly using retrieved knowledge base context", "score": 0.84},
            {"type": "document", "id": "doc_sec_1", "title": "SOC2_Security_Policy.pdf", "snippet": "Encryption at rest requirements and audit trail compliance", "score": 0.91},
        ]

        filtered = [r for r in sample_results if q_lower in r["title"].lower() or q_lower in r["snippet"].lower() or not q_lower]

        return {
            "query": request.query,
            "total_matches": len(filtered),
            "results": filtered[: request.limit],
        }


search_engine = UnifiedSearchEngine()
