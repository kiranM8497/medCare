from app.embeddings.embedder import Embedder
from app.vectordb.qdrant_store import client
from app.config.settings import settings
from app.models.retrieved_chunk import RetrievedChunk
from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue,
)
class Retriever:

    def __init__(self):

        self.embedder = Embedder()

    def search(self, query, top_k=5, category=None):

        query_vector = self.embedder.embed_query(query)

        query_filter = None
        if category:

            query_filter = Filter(
                must=[
                    FieldCondition(
                        key="category",
                        match=MatchValue(value=category),
                    )
                ]
            )
        results = client.query_points(
            collection_name=settings.COLLECTION_NAME,
            query=query_vector,
            limit=top_k,
            query_filter=query_filter,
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