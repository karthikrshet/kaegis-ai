from typing import Any

from pydantic import BaseModel, Field


class DatasetMetadata(BaseModel):
    dataset_id: str
    name: str
    classification: str = Field(default="Confidential", description="Public | Internal | Confidential | Restricted")
    retention_days: int = 365
    encryption_type: str = "AES-256-KMS"


class DataGovernanceCatalog:
    async def get_lineage_graph(self, dataset_id: str) -> dict[str, Any]:
        """Generate automated Data Lineage DAG for dataset transformation tracking."""
        return {
            "dataset_id": dataset_id,
            "nodes": [
                {"id": "source_s3", "label": "S3 Raw Uploads (PDF/CSV)", "type": "datasource"},
                {"id": "ocr_parser", "label": "Document Ingestion & OCR", "type": "transformation"},
                {"id": "presidio_pii", "label": "PII Masking Filter", "type": "security_guard"},
                {"id": "pgvector_index", "label": "pgvector Embeddings Index", "type": "vector_store"},
            ],
            "edges": [
                {"source": "source_s3", "target": "ocr_parser"},
                {"source": "ocr_parser", "target": "presidio_pii"},
                {"source": "presidio_pii", "target": "pgvector_index"},
            ],
        }


data_catalog = DataGovernanceCatalog()
