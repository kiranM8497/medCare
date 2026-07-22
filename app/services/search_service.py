from app.retrieval.retriever import Retriever
from app.reranker.reranker import Reranker


class SearchService:

    def __init__(self, retriever=None):

        self.retriever = retriever or Retriever()
        self.reranker = Reranker()

    def search(self, query, retrieve_k=20, final_k=5,category=None):

        retrieved = self.retriever.search(
            query,
            top_k=retrieve_k,
            category=category,
        )

        reranked = self.reranker.rerank(
            query,
            retrieved,
            top_k=final_k,
        )

        return reranked