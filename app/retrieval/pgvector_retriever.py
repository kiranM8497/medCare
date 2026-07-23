from app.embeddings.embedder import Embedder
from app.vectordb.pgvector_store import PGVectorStore
from app.models.retrieved_chunk import RetrievedChunk


class PGVectorRetriever:

    def __init__(self):

        self.embedder = Embedder()
        self.store = PGVectorStore()

    def search(self, query, top_k=5, category=None):

        query_vector = self.embedder.embed_query(query)

        results = self.store.search(query_vector, top_k,category)

        retrieved = []

        for row in results:

            retrieved.append(
                RetrievedChunk(
                    text=row["text"],
                    score=1 - row["distance"],   # cosine similarity
                    file_name=row["file_name"],
                    category=row["category"],
                    source=f"Page {row['page']}",
                )
            )

        return retrieved