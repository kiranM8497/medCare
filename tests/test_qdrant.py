from app.vectordb.qdrant_store import client
from app.config.settings import settings

info = client.get_collection(settings.COLLECTION_NAME)

print(info)