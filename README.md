# Accounts Receivable Agent

[![CI](https://github.com/kogunlowo123/accounts-receivable-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/kogunlowo123/accounts-receivable-agent/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

> **Category**: Finance | **Cloud**: MULTI-CLOUD | **LLM**: gpt-4o

Accounts receivable agent that tracks customer invoices, automates collection workflows, predicts payment delays, manages dunning sequences, and optimizes cash collection.

---

## Domain-Specific Tools

| Tool | Description |
|------|-------------|
| `track_receivables` | Track outstanding customer receivables and aging |
| `automate_collections` | Trigger automated collection workflow for overdue invoices |
| `predict_payment_delay` | Predict likelihood and duration of payment delay |
| `send_dunning` | Send dunning notice at appropriate escalation level |
| `generate_ar_report` | Generate accounts receivable aging and DSO report |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/api/v1/accounts-receivable/process` | Process transaction |
| `POST` | `/api/v1/accounts-receivable/analyze` | Analyze data |
| `POST` | `/api/v1/accounts-receivable/validate` | Validate |
| `POST` | `/api/v1/accounts-receivable/report` | Generate report |
| `GET` | `/api/v1/accounts-receivable/audit` | Get audit trail |

## Features

- Accounts
- Receivable
- Compliance
- Reporting

## Integrations

- Netsuite
- Quickbooks
- Xero
- Sap
- Oracle Financials

## Architecture

```
accounts-receivable-agent/
├── src/
│   ├── agent/              # Domain-specific agent logic
│   │   ├── accounts_receivable_agent_agent.py  # Main agent with domain tools
│   │   ├── tools.py        # 5 domain-specific tools
│   │   └── prompts.py      # Expert system prompts
│   ├── api/                # FastAPI routes
│   │   └── routes/
│   │       ├── domain.py   # 5 domain-specific endpoints
│   │       └── health.py   # Health check
│   ├── connectors/         # 5 integration connectors
│   ├── config/             # Settings and configuration
│   ├── models/             # Domain-specific Pydantic schemas
│   ├── rag/                # RAG pipeline
│   ├── mcp/                # MCP server
│   └── a2a/                # Agent-to-agent protocol
├── tests/
├── infrastructure/         # Terraform, K8s, Helm, Docker
├── dashboard/              # Next.js frontend
└── docs/                   # Architecture and deployment docs
```

## Quick Start

```bash
# Install
pip install -e ".[dev]"

# Run
make dev

# Test
make test

# Docker
docker compose up -d
```

## Primary Service

**ERP + Accounting Platform + LLM**

---

Built as part of the Enterprise AI Agent Platform.
