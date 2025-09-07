from scripts.utils import index_client, search_client

ic = index_client()
print("Connected. Indexes:", [x.name for x in ic.list_indexes()])

sc = search_client()
print("Ready to query index:", sc.index_name)
