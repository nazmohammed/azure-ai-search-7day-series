import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents import SearchClient

load_dotenv()

ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
INDEX = os.getenv("AZURE_SEARCH_INDEX", "hotels")
API_KEY = os.getenv("AZURE_SEARCH_API_KEY")

def index_client():
    if not ENDPOINT:
        raise RuntimeError("AZURE_SEARCH_ENDPOINT not set in .env")
    if API_KEY:
        from azure.core.credentials import AzureKeyCredential
        return SearchIndexClient(ENDPOINT, AzureKeyCredential(API_KEY))
    return SearchIndexClient(ENDPOINT, DefaultAzureCredential())

def search_client():
    if not ENDPOINT:
        raise RuntimeError("AZURE_SEARCH_ENDPOINT not set in .env")
    if API_KEY:
        from azure.core.credentials import AzureKeyCredential
        return SearchClient(ENDPOINT, INDEX, AzureKeyCredential(API_KEY))
    return SearchClient(ENDPOINT, INDEX, DefaultAzureCredential())
