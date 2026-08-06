# Aegis AI Platform - System Architecture Specification

```mermaid
graph TD
    Client[Web Dashboard / API / SDK] --> Gateway[FastAPI API Gateway]
    
    subgraph Multi-Tenant Core
        Gateway --> TenantMiddleware[Tenant Isolation Context]
        TenantMiddleware --> Auth[Argon2id / JWT / RBAC Engine]
    end

    subgraph AI Engine Services
        Gateway --> LLMGateway[Unified LLM Gateway]
        Gateway --> RAGEngine[Hybrid RAG Engine]
        Gateway --> AgentEngine[Multi-Agent Orchestrator]
        Gateway --> WorkflowEngine[Visual Graph Runner]
    end

    subgraph Security & Governance
        LLMGateway --> Guardrails[Prompt Injection & PII Redactor]
        RAGEngine --> Evaluator[Hallucination & Bias Scoring]
        Auth --> AuditLog[Immutable Audit Logs]
    end

    subgraph Datastores & Infra
        RAGEngine --> VectorDB[(pgvector / Qdrant / Pinecone)]
        LLMGateway --> Cache[(Redis Cache & Rate Limiter)]
        AuditLog --> PostgreSQL[(PostgreSQL Database)]
        Evaluator --> MLflow[MLflow Server]
    end
```

## Architectural Principles
1. **Clean Architecture & DDD**: Clear separation between API routers, domain logic services, database entities, and infrastructure integrations.
2. **Strict Multi-Tenancy**: Every request is tagged with `X-Organization-ID` and `X-Workspace-ID` headers.
3. **Enterprise Security**: Argon2id password hashing, AES-256 field encryption, presidio PII detection, and OWASP Top 10 mitigation.
