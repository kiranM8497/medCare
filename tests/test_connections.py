# from app.vectordb.qdrant_store import client
# from app.vectordb.postgres_store import engine

# print(client.get_collections())

# with engine.connect() as conn:
#     print("✅ PostgreSQL Connected")

from app.config.settings import settings

print(settings.POSTGRES_HOST)
print(settings.POSTGRES_PORT)
print(settings.POSTGRES_DB)
print(settings.POSTGRES_USER)
print(settings.POSTGRES_PASSWORD)