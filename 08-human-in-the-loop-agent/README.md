# 08 — Human-in-the-Loop Business Process Agent

**Tier:** Multi-Agent Systems
**Concept focus:** Production-grade safety patterns — approval gates, escalation, interrupts

## What you'll build
A customer-support/order-processing agent that handles routine cases autonomously but pauses and asks a human before anything risky (refunds over $X, account changes, etc.).

## Requirements
- [ ] Clear policy logic: what the agent can decide alone vs. what needs approval
- [ ] Working pause -> notify human -> resume with human's answer flow
- [ ] Full audit log of every decision and approval (SQLite)

## Stretch goals
- [ ] Simple web UI (Streamlit) for the human approver

## Setup
```bash
pip install -r requirements.txt
python main.py
```

## What I learned
_(fill this in once done)_
