from scripts.utils import search_client

# Note: Ensure your index has a semantic configuration named 'default' in the portal or via ARM
sc = search_client()
results = sc.search(
    search_text="family friendly hotel with pool near the beach",
    query_type="semantic",
    query_language="en-us",
    semantic_configuration_name="default",
    top=5
)

for r in results:
    print(f"- {r.get('name')} (rerankerScore={r.get('@search.rerankerScore')})")
