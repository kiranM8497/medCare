from rank_bm25 import BM25Okapi

from app.ingestion.loader import PDFLoader
from app.ingestion.chunker import DocumentChunker
from app.models.retrieved_chunk import RetrievedChunk


class BM25Retriever:

    def __init__(self):

        loader = PDFLoader()
        docs = loader.load_documents()

        chunker = DocumentChunker()
        chunks = chunker.chunk_documents(docs)

        self.documents = []

        tokenized = []

        for chunk in chunks:

            self.documents.append(
                {
                    "text": chunk["text"],
                    "file_name": chunk["file_name"],
                    "category": chunk["category"],
                    "source": chunk["source"],
                }
            )

            tokenized.append(
                chunk["text"].lower().split()
            )

        self.bm25 = BM25Okapi(tokenized)
    
    def search(self, query, top_k=5):

        tokenized_query = query.lower().split()
       
        scores = self.bm25.get_scores(tokenized_query)

        
        ranked = sorted(
            zip(self.documents, scores),
            key=lambda x: x[1],
            reverse=True,
        )
        retrieved = []

        for doc, score in ranked[:top_k]:

            retrieved.append(
                RetrievedChunk(
                    text=doc["text"],
                    score=float(score),
                    file_name=doc["file_name"],
                    category=doc["category"],
                    source=doc["source"],
                )
            )

        return retrieved    