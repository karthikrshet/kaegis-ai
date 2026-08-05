from typing import Any

import httpx


class AegisClient:
    """Python Client SDK for Aegis AI Platform."""

    def __init__(self, api_key: str, base_url: str = "http://localhost:8000/api/v1", org_id: str = "default-org", workspace_id: str = "default-workspace"):
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "X-API-Key": api_key,
            "X-Organization-ID": org_id,
            "X-Workspace-ID": workspace_id,
            "Content-Type": "application/json",
        }

    def chat_completion(self, prompt: str, model: str = "gpt-4o", provider: str = "openai") -> dict[str, Any]:
        """Execute LLM completion via Aegis Unified LLM Gateway."""
        url = f"{self.base_url}/llm/chat/completions"
        payload = {
            "provider": provider,
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
        }
        with httpx.Client() as client:
            resp = client.post(url, json=payload, headers=self.headers)
            resp.raise_for_status()
            return resp.json()

    def query_rag(self, query: str, collection_name: str = "default_kb") -> dict[str, Any]:
        """Query knowledge base using Hybrid RAG pipeline."""
        url = f"{self.base_url}/rag/query"
        payload = {"query": query, "collection_name": collection_name}
        with httpx.Client() as client:
            resp = client.post(url, json=payload, headers=self.headers)
            resp.raise_for_status()
            return resp.json()

    def run_agent(self, role_type: str, task: str) -> dict[str, Any]:
        """Execute specialized AI agent."""
        url = f"{self.base_url}/agents/execute"
        payload = {"agent_id": f"agent_{role_type}", "role_type": role_type, "task": task}
        with httpx.Client() as client:
            resp = client.post(url, json=payload, headers=self.headers)
            resp.raise_for_status()
            return resp.json()
