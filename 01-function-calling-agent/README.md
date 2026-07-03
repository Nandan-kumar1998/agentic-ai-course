# 01 — Function-Calling Tool Agent

**Tier:** Foundations
**Concept focus:** Tool/function calling, JSON schemas, the request → tool-call → execute → respond loop

## What you'll build
A command-line assistant that can check weather, do math, and look up a mock product database — using native function calling (no LangChain, no prompt hacks).

## Requirements
- [ ] Define 3 tools with proper JSON schemas
- [ ] Handle the full loop: model requests tool → execute in Python → return result → model responds
- [ ] Support multi-step tool use (model chains 2 tools to answer one question)
- [ ] Basic error handling (tool fails, or model requests an unknown tool)

## Stretch goals
- [ ] Add a 4th tool calling a real free API (e.g. weather)
- [ ] Support streaming responses

## Setup
```bash
pip install -r requirements.txt
python main.py
```

## What I learned
_(fill this in once done — this is what recruiters actually read)_
