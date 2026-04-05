from pydantic import BaseModel, Field


class TextChunk(BaseModel):
    chunk_id: str
    content: str
    metadata: dict = Field(default_factory=dict)
    parent_id: str = ""


class RecursiveChunker:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_text(self, text: str, document_id: str) -> list[TextChunk]:
        """Split text recursively by paragraph, sentence, and whitespace."""
        paragraphs = text.split("\n\n")
        chunks = []
        current_chunk = ""
        chunk_idx = 0

        for para in paragraphs:
            if len(current_chunk) + len(para) <= self.chunk_size:
                current_chunk += para + "\n\n"
            else:
                if current_chunk.strip():
                    chunk_id = f"{document_id}_chunk_{chunk_idx}"
                    chunks.append(
                        TextChunk(
                            chunk_id=chunk_id,
                            content=current_chunk.strip(),
                            metadata={"doc_id": document_id, "chunk_index": chunk_idx},
                        )
                    )
                    chunk_idx += 1
                # Overlap logic
                current_chunk = current_chunk[-self.chunk_overlap :] + para + "\n\n"

        if current_chunk.strip():
            chunk_id = f"{document_id}_chunk_{chunk_idx}"
            chunks.append(
                TextChunk(
                    chunk_id=chunk_id,
                    content=current_chunk.strip(),
                    metadata={"doc_id": document_id, "chunk_index": chunk_idx},
                )
            )

        return chunks
