# TeleAssist — Claude Code Project Context

## Project Overview

TeleAssist is a multi-agent AI customer support system built for Nova Telecom, a mid-sized
telecom provider handling ~50,000 customer contacts per day. The system autonomously resolves
billing disputes, network complaints, plan changes, and churn risk scenarios using a
LangGraph-based multi-agent architecture.

This project is being built collaboratively by two developers as a learning exercise to explore:
- Agentic frameworks (LangGraph)
- MLOps (MLflow, Weights & Biases)
- DevOps (Docker, GitHub Actions, Kubernetes)
- AI observability (LangSmith, Arize)

---

## Problem Statement

Nova Telecom's existing rule-based chatbot resolves only 18% of queries without human
escalation. TeleAssist targets ≥60% autonomous resolution by routing customer queries to
specialist agents backed by a RAG knowledge base, mock CRM/billing APIs, and persistent memory.

---

## Architecture

```
Customer Message
      │
      ▼
┌─────────────┐
│  Supervisor  │  ← Classifies intent, routes to specialist
└─────────────┘
   │    │    │    │
   ▼    ▼    ▼    ▼
Billing Network Support Retention   ← Specialist agents
   │    │    │    │
   └────┴────┴────┘
            │
      ┌─────┴──────┐
      │  Shared     │
      │  Tools &    │
      │  RAG KB     │
      └─────────────┘
            │
      ┌─────┴──────┐
      │  Memory     │
      │  Redis +    │
      │  Postgres   │
      └─────────────┘
```

### Agent Responsibilities

| Agent        | Responsibility                                               |
|--------------|--------------------------------------------------------------|
| Supervisor   | Intent classification, routing, escalation after 10 turns   |
| Billing      | Invoice lookup, dispute resolution, apply credits ≤ $20     |
| Network      | Outage check, diagnostics checklist, fault ticket creation  |
| Support      | General FAQs, plan info, device help via RAG                |
| Retention    | Detect churn signals, fetch usage profile, offer deals      |

---

## Tech Stack

| Layer            | Technology                                      |
|------------------|-------------------------------------------------|
| Agent Framework  | LangGraph                                       |
| LLM              | Claude (claude-sonnet-4-20250514)               |
| API Layer        | FastAPI                                         |
| RAG / Embeddings | LangChain + pgvector                            |
| Vector Store     | PostgreSQL with pgvector extension              |
| Short-term Memory| Redis                                           |
| Long-term Memory | PostgreSQL                                      |
| MLOps            | MLflow, Weights & Biases                        |
| Observability    | LangSmith                                       |
| Containerisation | Docker, Docker Compose                          |
| CI/CD            | GitHub Actions                                  |
| Infra (stretch)  | Kubernetes, Terraform                           |
| Frontend (stretch)| Streamlit or Gradio                            |

---

## Directory Structure

```
telecom-agent/
├── .github/workflows/         # CI (tests on PR) and CD (deploy on merge)
├── .devcontainer/             # VS Code Dev Container config
├── agents/                    # One file per specialist agent + supervisor
├── graph/                     # LangGraph state, edges, and graph builder
├── tools/                     # Mock API tools (billing, CRM, network, RAG)
├── rag/                       # Document ingestion, embeddings, retriever
├── memory/                    # Short-term (Redis) and long-term (Postgres)
├── api/                       # FastAPI app, routes, and Pydantic schemas
├── data/                      # Raw docs, processed chunks, mock data
├── evals/                     # Test cases, LangSmith eval runner, metrics
├── mlops/                     # MLflow and W&B tracking wrappers
├── observability/             # LangSmith config and structured logging
├── infra/                     # Terraform and Kubernetes manifests
├── notebooks/                 # Jupyter notebooks for exploration
├── tests/                     # Unit and integration tests
├── scripts/                   # One-off scripts (ingest docs, seed data)
├── docker-compose.yml         # Local stack: app + postgres + redis
├── Dockerfile
└── pyproject.toml
```

---

## Coding Conventions

### General
- Language: **Python 3.11+**
- Dependency manager: **uv** (preferred) or poetry
- Formatter: **ruff format**
- Linter: **ruff check**
- Type hints required on all function signatures
- Docstrings required on all public functions and classes

### Naming
- Files: `snake_case.py`
- Classes: `PascalCase`
- Functions and variables: `snake_case`
- Constants: `UPPER_SNAKE_CASE`
- LangGraph nodes: named as `{agent}_node` e.g. `billing_node`

### Agent Pattern
Every specialist agent must follow this structure:

```python
from graph.state import TeleAssistState

def billing_node(state: TeleAssistState) -> TeleAssistState:
    """
    Handles billing disputes and invoice queries.
    Updates state with response and next routing decision.
    """
    ...
    return updated_state
```

### Tools Pattern
Every tool must be decorated with `@tool` from LangChain and include a clear docstring:

```python
from langchain_core.tools import tool

@tool
def get_customer_invoices(customer_id: str) -> list[dict]:
    """
    Retrieves the last 3 invoices for a given customer ID.
    Returns a list of invoice dicts with date, amount, and status.
    """
    ...
```

### State Schema
All agents share a single `TeleAssistState` TypedDict defined in `graph/state.py`.
Never pass state outside of LangGraph nodes — always read from and write to state.

### Error Handling
- All tool calls must be wrapped in try/except
- Agents must never crash the graph — catch exceptions and update state with an error message
- Escalation is triggered automatically after 10 turns or on unhandled errors

---

## Environment Variables

Copy `.env.example` to `.env` before running locally. Never commit `.env`.

```
ANTHROPIC_API_KEY=            # Required — Claude API key
LANGSMITH_API_KEY=            # Required — LangSmith tracing
LANGSMITH_PROJECT=teleassist
MLFLOW_TRACKING_URI=          # Optional — MLflow server URI
WANDB_API_KEY=                # Optional — Weights & Biases
POSTGRES_URL=                 # PostgreSQL connection string
REDIS_URL=                    # Redis connection string
```

---

## Running Locally

```bash
# 1. Start infrastructure
docker compose up -d

# 2. Install dependencies
uv sync

# 3. Ingest knowledge base documents
python scripts/ingest_docs.py

# 4. Seed mock CRM and billing data
python scripts/seed_mock_data.py

# 5. Start the FastAPI server
uvicorn api.main:app --reload

# 6. Run tests
pytest tests/
```

---

## API

### POST /chat

**Request**
```json
{
  "customer_id": "CUST-001",
  "message": "I have an unexpected charge on my bill",
  "session_id": "sess-abc123"
}
```

**Response**
```json
{
  "response": "I can see an additional $15 roaming charge on your October invoice...",
  "agent": "billing",
  "turn": 2,
  "escalated": false
}
```

### GET /health
Returns `200 OK` with service status.

---

## Success Criteria

| Metric                       | Target   |
|------------------------------|----------|
| Autonomous resolution rate   | ≥ 60%    |
| Average response latency     | < 5 sec  |
| Correct agent routing        | ≥ 85%    |
| RAG retrieval relevance score| ≥ 0.75   |

---

## Mock Data Contracts

All external APIs are mocked in `tools/`. Mocks must match these schemas:

**Customer (CRM)**
```json
{
  "customer_id": "CUST-001",
  "name": "Jane Smith",
  "plan": "5G Unlimited Plus",
  "tenure_months": 36,
  "status": "active"
}
```

**Invoice (Billing)**
```json
{
  "invoice_id": "INV-2024-10",
  "customer_id": "CUST-001",
  "amount": 89.99,
  "date": "2024-10-01",
  "status": "paid",
  "line_items": []
}
```

**Outage (Network)**
```json
{
  "outage_id": "OUT-445",
  "area_code": "TX-75001",
  "status": "active",
  "type": "5G degradation",
  "eta_resolution": "2024-10-15T18:00:00Z"
}
```

---

## Escalation Rules

The supervisor must escalate to a human agent when:
1. Conversation exceeds **10 turns** without resolution
2. Customer credit request exceeds **$20**
3. An agent raises an **unhandled exception**
4. Customer explicitly requests a **human agent**

---

## Stretch Goals (Do After Core is Working)

- [ ] Human-in-the-loop node in LangGraph for escalation approval
- [ ] GitHub Actions CI pipeline running pytest on every PR
- [ ] Docker Compose full local deployment
- [ ] Streamlit or Gradio demo frontend
- [ ] Kubernetes deployment manifests
- [ ] Terraform for cloud infrastructure

---

## Collaboration Notes

- Branch strategy: `main` is protected. All work on feature branches e.g. `feat/billing-agent`
- PRs require at least one review before merge
- Commit style: conventional commits e.g. `feat:`, `fix:`, `chore:`, `docs:`
- Each developer picks a vertical slice to own end-to-end (e.g. one owns billing + network, other owns retention + support + RAG)
- Stand up notes go in `docs/standups/` as markdown files

---

*Last updated: April 2026*
