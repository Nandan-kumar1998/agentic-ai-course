# Agentic AI Course — Beginner to Advanced (10 Projects)

A self-paced, project-based path to learning agentic AI: from raw function-calling loops built by hand, up to a deployed multi-agent production system.

## Progress Tracker

| # | Project | Tier | Status | Key Concepts |
|---|---|---|---|---|
| 01 | [Function-Calling Tool Agent](./01-function-calling-agent) | Foundations | ⬜ Not started | Tool schemas, function-calling loop |
| 02 | [ReAct Reasoning Agent](./02-react-agent) | Foundations | ⬜ Not started | Reason→Act→Observe loop |
| 03 | [RAG Knowledge Assistant](./03-rag-knowledge-assistant) | Framework Fundamentals | ⬜ Not started | RAG, vector DB, memory |
| 04 | [Multi-Tool Planning Agent](./04-multi-tool-planning-agent) | Framework Fundamentals | ⬜ Not started | LangGraph state graphs, routing |
| 05 | [Browser Automation Agent](./05-browser-automation-agent) | Framework Fundamentals | ⬜ Not started | Web browsing, action-taking |
| 06 | [Multi-Agent Content Team](./06-multi-agent-content-team) | Multi-Agent Systems | ⬜ Not started | Agent orchestration, handoffs |
| 07 | [Autonomous Coding Agent](./07-autonomous-coding-agent) | Multi-Agent Systems | ⬜ Not started | Self-correcting code loop, sandboxing |
| 08 | [Human-in-the-Loop Agent](./08-human-in-the-loop-agent) | Multi-Agent Systems | ⬜ Not started | Approval gates, audit logs |
| 09 | [Production Agent API](./09-production-agent-api) | Production | ⬜ Not started | Deployment, tracing, evals, guardrails |
| 10 | [Capstone Project](./10-capstone) | Production | ⬜ Not started | Full-stack, deployed, multi-agent product |

Update the Status column as you go: ⬜ Not started → 🟨 In progress → ✅ Done

## Tech Stack

| Layer | Tool |
|---|---|
| LLM API | Anthropic API (Claude) |
| Agent framework | LangGraph |
| Multi-agent | CrewAI / LangGraph multi-agent |
| Vector DB | Chroma |
| Browser automation | Playwright |
| Deployment | FastAPI + Docker + Render/Railway |
| Observability | LangSmith |

## How to use this repo

1. Each numbered folder is a standalone project with its own `README.md` and `requirements.txt`
2. Work through them in order — each builds on concepts from the last
3. Copy `.env.example` to `.env` in the root (and per-project if needed) and add your API keys — **never commit `.env`**
4. Commit as you build, not just at the end — the commit history is part of the portfolio value

## Setup

```bash
git clone <your-repo-url>
cd agentic-ai-course
cp .env.example .env   # add your API keys
```

Then `cd` into whichever project you're working on and follow its own README.
