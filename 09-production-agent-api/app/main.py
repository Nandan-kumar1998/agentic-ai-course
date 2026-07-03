"""
Project 9: Production Agent API
FastAPI wrapper around an agent, with tracing, evals, and guardrails.

TODO:
1. Define request/response schemas
2. Wire in the agent (reuse from an earlier project)
3. Add tracing (LangSmith) and input/output guardrails
4. Write an eval script (separate file) that scores against test cases
"""
from fastapi import FastAPI

app = FastAPI(title="Agentic AI Course - Production Agent API")


@app.get("/health")
def health():
    return {"status": "ok"}
