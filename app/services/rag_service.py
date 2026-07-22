from app.services.search_service import SearchService
from app.prompts.rag_prompt import PromptBuilder
from app.llm.groq_client import GroqClient
from app.retrieval.retriever import Retriever
from app.retrieval.pgvector_retriever import PGVectorRetriever
from app.retrieval.hybrid_retriever import HybridRetriever
class RAGService:

    def __init__(self):

        # self.search_service = SearchService(
        # retriever=Retriever()
        # )
        # self.search_service = SearchService(
        # retriever=PGVectorRetriever()
        # )
        self.search_service = SearchService(
        retriever=HybridRetriever()
        )
        self.prompt_builder = PromptBuilder()
        self.llm = GroqClient()

    def ask(self, question: str,category=None,):

        chunks = self.search_service.search(
            question,
            retrieve_k=20,
            final_k=5,
            category=None,
        )

        prompt = self.prompt_builder.build(
            question,
            chunks,
        )
        # print(f"\nPrompt:\n{prompt}\n")
        answer = self.llm.generate(prompt)

        return {
            "answer": answer,
            "chunks": chunks,
        }

        