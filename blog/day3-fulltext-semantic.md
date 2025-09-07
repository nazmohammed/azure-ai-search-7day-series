# Day 3 — Full‑Text & Semantic Ranking

**Goal:** Combine classic relevance with **semantic** understanding.

**Run**
```bash
python scripts/01_create_index_fulltext.py
python scripts/04_semantic_ranking.py
```

**Notes**
- Lucene: filters, facets, fuzzy, phrase queries.
- Enable a semantic configuration (e.g., `default`) on the index.
- Use semantic reranker to improve precision for natural language queries.


## Architecture
Write here the architecture flow for this day’s topic. You can embed diagrams or describe components like Azure AI Search, data source, AI enrichment, vectorization, queries, etc.
