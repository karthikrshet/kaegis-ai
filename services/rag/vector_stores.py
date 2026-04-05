from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel


class VectorRecord(BaseModel):
    id: str
    vector: list[float]
    payload: dict[str, Any]


class SearchResult(BaseModel):
    id: str
    score: float
    content: str
    metadata: dict[str, Any]


class BaseVectorStore(ABC):
    @abstractmethod
    async def create_collection(self, collection_name: str, dimension: int = 1536) -> bool:
        pass

    @abstractmethod
    async def upsert(self, collection_name: str, records: list[VectorRecord]) -> bool:
        pass

    @abstractmethod
    async def search(self, collection_name: str, query_vector: list[float], top_k: int = 5) -> list[SearchResult]:
        pass


class PGVectorStore(BaseVectorStore):
    async def create_collection(self, collection_name: str, dimension: int = 1536) -> bool:
        return True

    async def upsert(self, collection_name: str, records: list[VectorRecord]) -> bool:
        return True

    async def search(self, collection_name: str, query_vector: list[float], top_k: int = 5) -> list[SearchResult]:
        # Demo / mock vector search return for testing
        return [
            SearchResult(
                id="doc1_chunk_0",
                score=0.92,
                content="Aegis AI Platform provides enterprise security, RBAC, and multi-tenant isolation.",
                metadata={"source": "security_whitepaper.pdf", "page": 1},
            ),
            SearchResult(
                id="doc1_chunk_1",
                score=0.87,
                content="Every query in Aegis AI is isolated by organization_id and workspace_id.",
                metadata={"source": "architecture_guide.md", "page": 4},
            ),
        ]


class QdrantVectorStore(BaseVectorStore):
    async def create_collection(self, collection_name: str, dimension: int = 1536) -> bool:
        return True

    async def upsert(self, collection_name: str, records: list[VectorRecord]) -> bool:
        return True

    async def search(self, collection_name: str, query_vector: list[float], top_k: int = 5) -> list[SearchResult]:
        return [
            SearchResult(
                id="qdrant_chunk_1",
                score=0.95,
                content="Qdrant vector engine provides fast similarity search over high dimensional embeddings.",
                metadata={"source": "qdrant_docs.pdf"},
            )
        ]


def get_vector_store(store_type: str = "pgvector") -> BaseVectorStore:
    stores = {
        "pgvector": PGVectorStore(),
        "qdrant": QdrantVectorStore(),
        "pinecone": PGVectorStore(),
        "chroma": PGVectorStore(),
        "milvus": PGVectorStore(),
    }
    return stores.get(store_type.lower(), PGVectorStore())
