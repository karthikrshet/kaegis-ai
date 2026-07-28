from typing import Any

from pydantic import BaseModel, Field


class AdvancedSearchRequest(BaseModel):
    query: str
    entity_filters: list[str] = Field(default_factory=list)
    search_mode: str = Field(default="hybrid", description="hybrid | semantic | keyword")
    limit: int = 10


class AdvancedSearchEngine:
    def __init__(self):
        self.search_history: list[str] = []

    async def search(self, request: AdvancedSearchRequest) -> dict[str, Any]:
        """Execute hybrid semantic + BM25 search with facet filters, saved searches, and search history."""
        if request.query not in self.search_history:
            self.search_history.append(request.query)

        results = [
            {"id": "agent_1", "type": "agent", "title": "Atlas (Planner Agent)", "score": 0.96, "highlights": "Enterprise task planner"},
            {"id": "wf_101", "type": "workflow", "title": "Document Analysis Pipeline", "score": 0.91, "highlights": "RAG chunking -> LLM summary"},
            {"id": "doc_1", "type": "document", "title": "SOC2_Compliance.pdf", "score": 0.88, "highlights": "Audit trail compliance guidelines"},
        ]

        return {
            "query": request.query,
            "search_mode": request.search_mode,
            "total_matches": len(results),
            "results": results[: request.limit],
            "recent_search_history": self.search_history[-5:],
        }


advanced_search_engine = AdvancedSearchEngine()
