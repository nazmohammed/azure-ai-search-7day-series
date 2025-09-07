import os, json, pathlib
from scripts.utils import index_client
from azure.search.documents.indexes.models import (
    SearchIndex, SimpleField, SearchableField, SearchSuggester, GeoPoint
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
        SimpleField(name="rating", type="Edm.Double", filterable=True, sortable=True),
        SimpleField(name="location", type="Edm.GeographyPoint", filterable=True),
        SearchableField(name="tags", type="Collection(Edm.String)")
    ],
    suggesters=[SearchSuggester(name="sg", source_fields=["name","description"])]
)

try:
    ic.delete_index(index.name)
except Exception:
    pass

ic.create_index(index)
print("Created index:", index.name)

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_API_KEY")
sc = SearchClient(endpoint, "hotels", AzureKeyCredential(key))

docs = json.loads(pathlib.Path("data/hotels.json").read_text())
# Convert WKT POINT -> GeoJSON-like dict for GeographyPoint
for d in docs:
    if isinstance(d.get("location"), str) and d["location"].startswith("POINT("):
        wkt = d["location"].replace("POINT(", "").replace(")", "")
        lon, lat = [float(x.strip()) for x in wkt.split()]
        d["location"] = {"type":"Point","coordinates":[lon, lat]}

res = sc.upload_documents(docs)
print("Uploaded docs:", res)
