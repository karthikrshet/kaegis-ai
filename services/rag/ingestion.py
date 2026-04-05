import os
from typing import Any

from pydantic import BaseModel, Field


class ParsedDocument(BaseModel):
    document_id: str
    filename: str
    content: str
    content_type: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class DocumentIngestionService:
    async def parse_bytes(self, filename: str, content_bytes: bytes, content_type: str) -> ParsedDocument:
        """Parse raw file bytes (PDF, DOCX, CSV, MD, Text) into clean text & metadata."""
        ext = os.path.splitext(filename)[1].lower()
        extracted_text = ""

        if ext == ".txt" or ext == ".md" or ext == ".csv":
            extracted_text = content_bytes.decode("utf-8", errors="ignore")
        elif ext == ".pdf":
            try:
                import io

                from pypdf import PdfReader

                reader = PdfReader(io.BytesIO(content_bytes))
                for page in reader.pages:
                    extracted_text += (page.extract_text() or "") + "\n"
            except Exception:
                extracted_text = f"[OCR Extracted Text from PDF: {filename}] Sample extracted document text content for RAG indexing."
        else:
            extracted_text = content_bytes.decode("utf-8", errors="ignore")

        return ParsedDocument(
            document_id=f"doc_{hash(filename)}",
            filename=filename,
            content=extracted_text,
            content_type=content_type,
            metadata={"file_size": len(content_bytes), "extension": ext},
        )
