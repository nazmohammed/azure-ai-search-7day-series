import os, json, pathlib, requests
from scripts.utils import index_client
from azure.search.documents.indexes.models import (
    SearchIndex, SimpleField, SearchableField, VectorSearch, HnswAlgorithmConfiguration,
    VectorSearchProfile, VectorField
)
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential

ic = index_client()

index = SearchIndex(
    name="hotels",
    fields=[
        SimpleField(name="hotelId", type="Edm.String", key=True),
        SearchableField(name="name", type="Edm.String"),
        SearchableField(name="description", type="Edm.String"),
        VectorField(name="descriptionVector", dimensions=3072, profile_name="vprof")
    ],
    vector_search=VectorSearch(
        algorithms=[HnswAlgorithmConfiguration(name="hnsw")],
        profiles=[VectorSearchProfile(name="vprof", algorithm_configuration_name="hnsw")]
    )
)

try:
    ic.delete_index(index.name)
except Exception:
    pass

ic.create_index(index)
print("Created vector index:", index.name)

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_API_KEY")
sc = SearchClient(endpoint, "hotels", AzureKeyCredential(key))
docs = json.loads(pathlib.Path("data/hotels.json").read_text())

AOAI = os.getenv("AZURE_OPENAI_ENDPOINT")
MODEL = os.getenv("AZURE_OPENAI_EMBED_MODEL", "text-embedding-3-large")
KEY = os.getenv("AZURE_OPENAI_API_KEY")
if not (AOAI and KEY):
    raise RuntimeError("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required to embed.")

def embed(text):
    url = f"{AOAI}/openai/deployments/{MODEL}/embeddings?api-version=2024-02-15-preview"
    r = requests.post(url, headers={"api-key": KEY, "Content-Type":"application/json"}, json={"input": text})
    r.raise_for_status()
    return r.json()["data"][0]["embedding"]

for d in docs:
    d["descriptionVector"] = embed(d["description"])

res = sc.upload_documents(docs)
print("Uploaded docs w/ vectors:", res)
