# 03 — RAG Knowledge Assistant

**Tier:** Framework Fundamentals
**Concept focus:** Retrieval-Augmented Generation, vector databases, persistent conversational memory

## What you'll build
"Chat with your notes/PDFs" — upload documents, ask questions, and the agent remembers earlier turns plus pulls relevant chunks from your documents, with citations.

## Requirements
- [ ] Document ingestion + chunking pipeline
- [ ] Vector similarity search wired in as a tool
- [ ] Conversation memory that persists across a session
- [ ] Citations — agent states which document/chunk it used

## Stretch goals
- [ ] Add re-ranking
- [ ] Support multiple document types (PDF, markdown, web pages)

## Setup
```bash
pip install -r requirements.txt
python ingest.py      # index your documents
python main.py        # chat with them
```

## What I learned
_(fill this in once done)_
