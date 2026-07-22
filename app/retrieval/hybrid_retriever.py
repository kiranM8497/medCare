from app.retrieval.retriever import Retriever
from app.retrieval.bm25_retriever import BM25Retriever


class HybridRetriever:

    def __init__(self):

        self.dense = Retriever()
        self.bm25 = BM25Retriever()

    def search(self, query, top_k=5, category=None):

        dense_results = self.dense.search(query, top_k=top_k, category=category)
        bm25_results = self.bm25.search(query, top_k=top_k)

        fusion_scores = {}

        k = 60

        # Dense Retrieval
        for rank, chunk in enumerate(dense_results, start=1):

            key = chunk.file_name + chunk.text

            if key not in fusion_scores:

                fusion_scores[key] = {
                    "chunk": chunk,
                    "score": 0.0,
                }

            fusion_scores[key]["score"] += 1 / (k + rank)

        # BM25 Retrieval
        for rank, chunk in enumerate(bm25_results, start=1):

            key = chunk.file_name + chunk.text

            if key not in fusion_scores:

                fusion_scores[key] = {
                    "chunk": chunk,
                    "score": 0.0,
                }

            fusion_scores[key]["score"] += 1 / (k + rank)

        ranked = sorted(
            fusion_scores.values(),
            key=lambda x: x["score"],
            reverse=True,
        )

        return [
            item["chunk"]
            for item in ranked[:top_k]
        ]