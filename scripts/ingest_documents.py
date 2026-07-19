from app.ingestion.loader import PDFLoader
from app.ingestion.chunker import DocumentChunker
from app.embeddings.embedder import Embedder
from app.vectordb.qdrant_store import QdrantStore

loader = PDFLoader()
documents = loader.load_documents()
# print("one example document",documents[0])
print(f"\nLoaded {len(documents)} documents.")

chunker = DocumentChunker()

chunks = chunker.chunk_documents(documents)
embedder = Embedder()
chunks = embedder.embed_documents(chunks)
store = QdrantStore()

store.create_collection()

store.upload_chunks(chunks)

# print(f"Created {len(chunks)} chunks.\n")
# print("\nEmbedding Dimension:", len(chunks[0]["embedding"]))
print("\nFinished uploading to Qdrant.")