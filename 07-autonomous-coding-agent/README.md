# 07 — Autonomous Coding Agent

**Tier:** Multi-Agent Systems
**Concept focus:** Agents that write, execute, test, and debug their own code in a loop

## What you'll build
Give it a spec ("write a function that does X, with tests"), and the agent writes code, runs it, reads errors, fixes them, and repeats until tests pass.

## Requirements
- [ ] Sandboxed execution (Docker) — never run agent-generated code unsandboxed
- [ ] Read-eval-fix loop with a hard iteration cap
- [ ] Diff output showing what changed each iteration

## Stretch goals
- [ ] Multi-file project support
- [ ] Add a "planner" that breaks a big spec into subtasks first

## Setup
```bash
pip install -r requirements.txt
python main.py
```

## What I learned
_(fill this in once done)_
