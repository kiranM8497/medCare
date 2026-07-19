from app.embeddings.embedder import Embedder
from app.vectordb.qdrant_store import client
from app.config.settings import settings
from app.models.retrieved_chunk import RetrievedChunk

class Retriever:

    def __init__(self):

        self.embedder = Embedder()

    def search(self, query, top_k=5):

        query_vector = self.embedder.embed_query(query)

        results = client.query_points(
            collection_name=settings.COLLECTION_NAME,
            query=query_vector,
            limit=top_k,
        )

        retrieved = []

        for point in results.points:

            retrieved.append(
                RetrievedChunk(
                text=point.payload["text"],
                score=point.score,
                file_name=point.payload["file_name"],
                category=point.payload["category"],
                source=point.payload["source"],
                )
            )

        return retrieved