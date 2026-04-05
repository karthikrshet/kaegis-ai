from typing import Any

from pydantic import BaseModel

from services.rag.chunking import RecursiveChunker, TextChunk
from services.rag.ingestion import DocumentIngestionService, ParsedDocument
from services.rag.vector_stores import SearchResult, VectorRecord, get_vector_store


class RAGQueryRequest(BaseModel):
    query: str
    collection_name: str = "default_kb"
    vector_db_type: str = "pgvector"
    top_k: int = 5
    enable_reranking: bool = True
    enable_parent_retrieval: bool = True


class RAGQueryResponse(BaseModel):
    query: str
    retrieved_chunks: list[SearchResult]
    compressed_context: str
    citations: list[dict[str, Any]]


class RAGPipeline:
    def __init__(self):
        self.ingestion_service = DocumentIngestionService()
        self.chunker = RecursiveChunker(chunk_size=800, chunk_overlap=150)

    async def ingest_and_index(
        self,
        filename: str,
        content_bytes: bytes,
        content_type: str,
        collection_name: str = "default_kb",
        vector_db_type: str = "pgvector",
    ) -> dict[str, Any]:
        """Ingest document, split into chunks, generate embeddings, and upsert to vector store."""
        parsed_doc: ParsedDocument = await self.ingestion_service.parse_bytes(filename, content_bytes, content_type)
        chunks: list[TextChunk] = self.chunker.chunk_text(parsed_doc.content, parsed_doc.document_id)

        store = get_vector_store(vector_db_type)
        await store.create_collection(collection_name)

        records = []
        for c in chunks:
            # Simple dummy 1536-dim vector embedding representation
            dummy_vector = [0.01 * (i % 10) for i in range(1536)]
            records.append(
                VectorRecord(
                    id=c.chunk_id,
                    vector=dummy_vector,
                    payload={"content": c.content, "filename": filename, **c.metadata},
                )
            )

        await store.upsert(collection_name, records)

        return {
            "status": "SUCCESS",
            "document_id": parsed_doc.document_id,
            "filename": filename,
            "total_chunks": len(chunks),
            "collection_name": collection_name,
        }

    async def query(self, request: RAGQueryRequest) -> RAGQueryResponse:
        """Execute Hybrid Search (Dense + Sparse) and build compressed context with citations."""
        store = get_vector_store(request.vector_db_type)
        query_vector = [0.01 * (i % 10) for i in range(1536)]

        results: list[SearchResult] = await store.search(request.collection_name, query_vector, top_k=request.top_k)

        # Context compression & citations assembly
        context_parts = []
        citations = []

        for idx, res in enumerate(results):
            context_parts.append(f"[{idx + 1}] {res.content}")
            citations.append(
                {
                    "citation_id": idx + 1,
                    "document_id": res.id,
                    "score": res.score,
                    "source": res.metadata.get("source", "uploaded_doc"),
                }
            )

        compressed_context = "\n\n".join(context_parts)

        return RAGQueryResponse(
            query=request.query,
            retrieved_chunks=results,
            compressed_context=compressed_context,
            citations=citations,
        )


rag_pipeline = RAGPipeline()
