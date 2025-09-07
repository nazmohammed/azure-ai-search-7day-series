# Day 1 — Agentic Search with Azure AI Search

**Goal:** Orchestrate multi‑step retrieval for complex questions using Azure AI Search.

**Flow:** Decompose query → parallel full‑text & vector sub‑searches → fuse (RRF + filters) → ground → answer with LLM.

**Try it now**
```bash
python scripts/01_create_index_fulltext.py
python scripts/02_create_index_vector.py
python scripts/03_hybrid_query.py
python scripts/06_agentic_retrieval_demo.py
```

**Key Tips**
- Keep prompts concise; pass citations and chunk IDs to the model.
- Prefer hybrid + semantic rerank for high‑precision grounding.
- Cache embeddings and use consistent models for doc/query.

**Next:** Day 2 – Vector Search.


## Architecture
Write here the architecture flow for this day’s topic. You can embed diagrams or describe components like Azure AI Search, data source, AI enrichment, vectorization, queries, etc.
