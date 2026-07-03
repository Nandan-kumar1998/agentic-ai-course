# 09 — Production-Ready Agent API

**Tier:** Production
**Concept focus:** Deployment, observability, evaluation, safety guardrails

## What you'll build
Take an agent from earlier projects and wrap it as a proper API: authenticated, rate-limited, traced, evaluated against a test set, and containerized.

## Requirements
- [ ] REST API with proper request/response schemas (FastAPI)
- [ ] Tracing/logging of every agent step
- [ ] Small eval set (10-20 cases) with pass/fail scoring, re-runnable
- [ ] Input/output guardrails (prompt injection, PII checks)
- [ ] Dockerfile + deployed somewhere free (Render/Railway/Fly.io)

## Stretch goals
- [ ] A/B test two prompt versions
- [ ] Per-request cost tracking

## Setup
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## What I learned
_(fill this in once done)_
