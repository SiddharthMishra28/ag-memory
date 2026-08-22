# Agent Memory POC

A small Java 21/Spring Boot service that gives coding agents durable, tenant-isolated memory through REST, a Python client, shell CLI, or optional MCP. It uses one SQLite database, FTS5 lexical indexing, and persisted float embeddings with cosine vector retrieval. The vector payload table is deliberately compatible with `sqlite-vec` deployments; the built-in Java search keeps the default image self-contained and runnable without a native extension.

## Start

```bash
docker compose up --build
# or: mvn spring-boot:run
```

SQLite persists at `./data/memory.db`. The default deterministic `mock` embedder requires no key. Configure an OpenAI-compatible service with `EMBEDDING_PROVIDER=openai-compatible`, `EMBEDDING_BASE_URL`, `EMBEDDING_API_KEY`, and `EMBEDDING_MODEL`.

## REST

```bash
curl -X POST localhost:8080/api/memory/remember -H 'Content-Type: application/json' \
  -d '{"tenantId":"demo","type":"LESSON","title":"Kafka startup","content":"Kafka consumers must wait for broker readiness.","sourceType":"AGENT","importance":0.8,"confidence":0.9}'
curl -X POST localhost:8080/api/memory/search -H 'Content-Type: application/json' \
  -d '{"tenantId":"demo","query":"Kafka consumer startup","topK":5}'
curl -X POST localhost:8080/api/memory/context -H 'Content-Type: application/json' \
  -d '{"tenantId":"demo","task":"Fix failing Kafka integration tests","topK":8}'
```

Search results include semantic/lexical scores, confidence, importance, provenance, validity, and concise reasons. Current requests exclude expired, archived, and superseded memories; use `asOf` on search for historical queries.

## Coding-agent integrations

**OpenCode-style:** call `POST /api/memory/context` before implementation, inject `prompt` into the agent, then call `/api/memory/action`, `/outcome`, and `/feedback` after validation.

**Python:**
```python
from agent_memory import MemoryClient
memory = MemoryClient("http://localhost:8080", "demo")
prompt_context = memory.context("Implement authentication for the Spring Boot service")
memory.record_action("task-123", "git", "implemented authentication", True)
memory.feedback("task-123", "Reuse the existing security filter")
```

**Shell:**
```bash
./cli/memory.py remember 'Production deployments require approval'
./cli/memory.py search 'deployment approval'
./cli/memory.py context 'Deploy service X'
./cli/memory.py lesson 'Kafka consumer failed because broker was not ready'
./cli/memory.py feedback task-123 'Use a readiness check before consumer startup'
```

**MCP:** install `mcp`, then run `python mcp/server.py`. It exposes `memory_search`, `memory_remember`, `memory_context`, `memory_record_action`, `memory_record_feedback`, and `memory_record_lesson` over stdio.

## API and lifecycle

Core endpoints: remember, observe (creates a `CANDIDATE`), search, context, action, outcome, feedback, lesson, requirements, archive, and supersede. Exact normalized SHA-256 duplicates are deduplicated per tenant and increase evidence count rather than creating another embedding. Requirements are represented relationally and as high-priority `REQUIREMENT` memories. Classifications (`PUBLIC`, `INTERNAL`, `CONFIDENTIAL`) are metadata only in this POC.

## Deliberate scope

This POC intentionally does not include Redis, PostgreSQL, Kafka, object storage, distributed locks, full RBAC, event buses, Kubernetes, or autonomous consolidation.
