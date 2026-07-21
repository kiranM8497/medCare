from app.ingestion.loader import PDFLoader
from app.ingestion.chunker import DocumentChunker
from app.embeddings.embedder import Embedder
from app.vectordb.qdrant_store import QdrantStore
from app.vectordb.pgvector_store import PGVectorStore

loader = PDFLoader()

documents = loader.load_documents()

print(f"\nLoaded Documents: {len(documents)}")

if documents:
    print("\n========== SAMPLE DOCUMENT ==========")
    print("File      :", documents[0]["file_name"])
    print("Category  :", documents[0]["category"])
    print("Pages     :", documents[0]["page_count"])
    print("Characters:", len(documents[0]["text"]))

chunker = DocumentChunker()

chunks = chunker.chunk_documents(documents)

print(f"\nCreated Chunks: {len(chunks)}")

if chunks:
    print("\n========== SAMPLE CHUNK ==========")
    print("Chunk ID :", chunks[0]["chunk_id"])
    print("Length   :", len(chunks[0]["text"]))

embedder = Embedder()

chunks = embedder.embed_documents(chunks)

print("\n========== EMBEDDINGS ==========")
print("Embedding Dimension:", len(chunks[0]["embedding"]))
print("Total Embeddings   :", len(chunks))

store = QdrantStore()

store.create_collection()

store.upload_chunks(chunks)

pg = PGVectorStore()
# print(type(chunks[0]))
# print(chunks[0])
pg.upload_chunks(chunks)
print("\n========== UPLOAD ==========")
print(f"Uploaded {len(chunks)} vectors to Qdrant.")
print(f"Uploaded {len(chunks)} vectors to PostgreSQL.")

print("\nFinished uploading documents.")