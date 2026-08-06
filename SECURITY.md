# Security Policy

## Security Model & Zero Trust Architecture

Aegis AI Platform prioritizes enterprise-grade security, data privacy, and strict tenant isolation.

## Security Practices
- **Password Storage**: Argon2id with salt.
- **Data Encryption**: TLS 1.3 in transit, AES-256 for field secrets and database encryption at rest.
- **Tenant Isolation**: Mandatory `organization_id` and `workspace_id` filtering on all datastore queries.
- **PII Protection**: Automated detection and masking for Email, Phone, Credit Card, SSN, and Aadhaar numbers.

## Reporting a Vulnerability

If you discover a potential security vulnerability in Aegis AI Platform, please send an email to **security@aegis.ai**. Do NOT open a public GitHub issue.
