# Day 2 — Vector Search (HNSW)

**Goal:** Add vector fields and query with embeddings.

**Steps**
1. Create vector-enabled index.
2. Generate embeddings (Azure OpenAI or other).
3. Upload docs with vector fields.
4. Query by vector or **hybrid** (BM25 + vector).

**Run**
```bash
python scripts/02_create_index_vector.py
```

**Notes**
- Use HNSW for scale; tune `m`, `efConstruction`, and query `k` vs latency.
- Ensure the same embedding model for doc and query vectors.


## Architecture
Write here the architecture flow for this day’s topic. You can embed diagrams or describe components like Azure AI Search, data source, AI enrichment, vectorization, queries, etc.
