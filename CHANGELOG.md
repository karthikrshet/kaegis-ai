# Changelog - Kaegis Platform

All notable changes to the Kaegis Platform project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-08-06

### Added
- **Zero-Trust Multi-Tenancy Engine**: `Organization -> Workspace -> Project -> Application -> Resource` hierarchy with mandatory header isolation.
- **Unified LLM Gateway Router**: Multi-provider router supporting OpenAI (gpt-4o), Anthropic (Claude 3.5 Sonnet), Gemini 1.5 Pro, Llama 3, and DeepSeek V3 with native streaming and fallback chains.
- **Enterprise Hybrid RAG**: Multi-format document parser (PDF, DOCX, CSV, MD) with OCR fallback, pgvector/Qdrant similarity search, reranking, and citation extraction.
- **Autonomous Multi-Agent Team**: Specialized agents (Planner, Research, Coding, SQL, Vision, Supervisor) with Model Context Protocol (MCP) tool calling and memory.
- **Visual Graph Workflow Engine**: Node graph execution runner for BPMN conditional logic, triggers, LLM calls, and output actions.
- **SOC AI Threat Firewall & Presidio PII**: Real-time prompt injection firewall, secrets leak scanner (OpenAI/AWS API keys), and Presidio PII auto-redactor.
- **Enterprise Identity & SCIM 2.0**: SAML 2.0 (Okta, Entra ID, Keycloak), OpenID Connect, WebAuthn Passkeys, and SCIM 2.0 User & Group provisioning.
- **Stripe & Razorpay Metered Billing**: Metered AI token billing, GPU execution hours, seat licensing, and GST/VAT invoicing.
- **Observability & MLOps**: OpenTelemetry tracing, Prometheus metrics exporter (`/metrics`), MLflow experiment tracking, and real-time telemetry dashboards.
- **Next.js Enterprise Web Dashboard**: Modern dark zinc design system with Inter typography, Command Palette (`Cmd+K`), Notification Bell, AI Studio, Playground, Dev Portal, and SOC Security Center.
- **Developer Suite**: Aegis CLI (`cli/aegis_cli.py`), TypeScript SDK (`@aegis/sdk`), Python SDK, OpenAPI 3.0 interactive Swagger specs, Terraform IaC, and Kubernetes Helm charts.
