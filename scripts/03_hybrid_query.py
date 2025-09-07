from scripts.utils import search_client
import os

# For demo: we send a dummy zero vector to illustrate the API signature.
# In practice, embed your query text with the same embedding model used for documents.
VECTOR_DIM = 3072

sc = search_client()
results = sc.search(
    search_text="seaside boutique hotel",
    vectors=[{"value": [0.0]*VECTOR_DIM, "k": 5, "fields": "descriptionVector"}],
    select=["hotelId","name","description","rating"],
    top=5,
    include_total_count=True
)

print("Total results:", results.get_count())
for r in results:
    print(f"- {r['name']} (score={r.get('@search.score')})")
