# Azure AI Search — 7‑Day Hands‑On Series

This repo accompanies a week‑long LinkedIn series covering **Agentic Search, Vector Search, Full‑Text & Semantic**, **Multimodal**, **Hybrid**, **AI Enrichment**, and **Best Practices** with **Azure AI Search**.

## Quick Start

1) **Clone & Setup**
```bash
git clone <your-fork-url> azure-ai-search-7day-series
cd azure-ai-search-7day-series
cp env.sample .env
python -m venv .venv && source .venv/bin/activate  # Windows: .\.venv\Scripts\activate
pip install -r requirements.txt
```

2) **Smoke Test**
```bash
python scripts/00_setup_service.py
```

3) **Create Full‑Text Index & Load Docs**
```bash
python scripts/01_create_index_fulltext.py
```

4) **Add Vector Fields & Embeddings (HNSW)**
```bash
python scripts/02_create_index_vector.py
```

5) **Hybrid Query, Semantic Rerank, Multimodal Enrichment, Agentic Demo**
```bash
python scripts/03_hybrid_query.py
python scripts/04_semantic_ranking.py
python scripts/05_multimodal_enrichment_skillset.py
python scripts/06_agentic_retrieval_demo.py
```

> **Note**: Some capabilities may be in *preview* in your region. Always check Azure docs for feature availability.

## Repo Layout
```
azure-ai-search-7day-series/
├─ README.md
├─ env.sample
├─ requirements.txt
├─ .vscode/
│  ├─ settings.json
│  └─ tasks.json
├─ data/
│  ├─ hotels.json
│  └─ images/
│     ├─ room1.jpg        (placeholder)
│     └─ lobby.jpg        (placeholder)
├─ scripts/
│  ├─ 00_setup_service.py
│  ├─ 01_create_index_fulltext.py
│  ├─ 02_create_index_vector.py
│  ├─ 03_hybrid_query.py
│  ├─ 04_semantic_ranking.py
│  ├─ 05_multimodal_enrichment_skillset.py
│  ├─ 06_agentic_retrieval_demo.py
│  └─ utils.py
├─ notebooks/
│  ├─ day1_agentic_search.ipynb
│  ├─ day2_vector_search.ipynb
│  ├─ day3_fulltext_semantic.ipynb
│  ├─ day4_multimodal_search.ipynb
│  ├─ day5_hybrid_search.ipynb
│  ├─ day6_ai_enrichment_pipeline.ipynb
│  └─ day7_best_practices.ipynb
└─ blog/
   ├─ day1-agentic-search.md
   ├─ day2-vector-search.md
   ├─ day3-fulltext-semantic.md
   ├─ day4-multimodal-search.md
   ├─ day5-hybrid-search.md
   ├─ day6-ai-enrichment.md
   └─ day7-best-practices.md
```

## Environment

- Python 3.10+
- Azure subscription with **Azure AI Search**
- Optional: Azure OpenAI (or third‑party embeddings) for vectors
- Optional: Azure Storage for knowledge store (AI enrichment)

Configure secrets in `.env` (see `env.sample`).

## License

MIT
