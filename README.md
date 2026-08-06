# Kaegis Platform

> **The Open Enterprise AI Operating System for Building, Deploying, Governing & Scaling Enterprise AI Applications.**

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-kaegis--ai-purple.svg)](https://github.com/karthikrshet/kaegis-ai)
[![Python](https://img.shields.io/badge/Python-3.11+-green.svg)](https://www.python.org/)
[![Next.js](https://img.shields.io/badge/Next.js-14+-black.svg)](https://nextjs.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-blue.svg)](https://www.docker.com/)

The **Kaegis Platform** combines the power of **Azure AI Foundry**, **LangSmith**, **Flowise**, **Open WebUI**, **MLflow**, **Databricks**, and **Grafana** into a single unified open-source ecosystem.

---

## Architectural Architecture

```text
User Request
    │
    ▼
Kaegis API Gateway (SAML 2.0 / SCIM / RBAC)
    │
    ├──────────► Unified LLM Gateway (OpenAI / Claude / Gemini / Llama 3)
    │
    ├──────────► Autonomous Multi-Agent Team (Planner -> Research -> Coding -> Supervisor)
    │
    ├──────────► BPMN Workflow Graph Engine (Node graph execution)
    │
    ├──────────► Enterprise Hybrid RAG (pgvector / Qdrant)
    │
    └──────────► SOC AI Threat Firewall & Presidio PII Redactor
```

---

## Key Features & Enterprise Modules

- ✓ **Unified LLM Gateway**: Multi-provider router supporting OpenAI, Azure OpenAI, Anthropic, Gemini, AWS Bedrock, and Ollama with native streaming and fallback prioritization.
- ✓ **AI Studio & Playground**: Cursor / Claude-style IDE playground for prompt engineering, A/B testing, and model comparison.
- ✓ **Visual Workflow Builder**: n8n / Flowise-style node graph execution runner with status badges and live execution logs.
- ✓ **Autonomous Multi-Agent Framework**: Specialized AI agents (Planner, Research, Coding, SQL, Vision, Supervisor) with Model Context Protocol (MCP) tool calling and memory.
- ✓ **SOC AI Threat Firewall & Security**: Real-time prompt injection firewall, secrets leak prevention (OpenAI/AWS API keys), URL reputation, and Presidio PII auto-redactor.
- ✓ **Enterprise Compliance & Governance**: Automated evidence scorecards for SOC 2 Type II, GDPR, HIPAA, PCI-DSS v4, ISO 27001, and EU AI Act readiness.
- ✓ **Enterprise Billing & Token Metering**: Stripe & Razorpay webhooks, metered AI token consumption, GPU execution hours, seat licensing, and GST/VAT tax calculation.
- ✓ **Observability & MLOps**: OpenTelemetry tracing, Prometheus metrics, MLflow experiment tracking, prompt registry versioning, and real-time telemetry dashboards.
- ✓ **Developer Platform & SDKs**: Command Line Interface (`aegis-cli`), TypeScript SDK (`@aegis/sdk`), Python SDK, OpenAPI specs, and Terraform manifests.

---

## Quick Start (Local Development)

### 1. Launch Local Infrastructure Stack
```bash
make docker-up
```

### 2. Run FastAPI Core Backend
```bash
make install
make dev-api
```
*API Swagger Documentation available at: `http://localhost:8000/docs`*

### 3. Run Next.js Enterprise Dashboard
```bash
make dev-web
```
*Web Application available at: `http://localhost:3000`*

---

## Running Automated Test Suite

```bash
python -m pytest tests/
```

---

## License

Released under the Apache-2.0 License - see the [LICENSE](LICENSE) file for details.
