from app.retrieval.pgvector_retriever import PGVectorRetriever

retriever = PGVectorRetriever()

results = retriever.search(
    "What is antibiotic stewardship?",
    top_k=5,
)

print()

for i, chunk in enumerate(results, start=1):

    print("=" * 60)

    print(f"Rank : {i}")
    print(f"Score: {chunk.score:.4f}")
    print(f"File : {chunk.file_name}")

    print()
    print(chunk.text[:300])