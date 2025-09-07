# Day 5 — Hybrid Search (BM25 + Vector + RRF)

**Goal:** Fuse keyword and vector signals in a single request.

**Run**
```bash
python scripts/03_hybrid_query.py
```

**Tips**
- Use **RRF** to combine text and vector results fairly.
- Add **semantic ranking** when queries are natural language.
- Avoid `orderby` when optimizing for relevance score.


## Architecture
Write here the architecture flow for this day’s topic. You can embed diagrams or describe components like Azure AI Search, data source, AI enrichment, vectorization, queries, etc.
