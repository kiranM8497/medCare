from app.retrieval.bm25_retriever import BM25Retriever

retriever = BM25Retriever()

results = retriever.search(
    "What is antibiotic stewardship?",
    top_k=5,
)

for i, chunk in enumerate(results, start=1):

    print("=" * 60)
    print(f"Rank : {i}")
    print(f"Score: {chunk.score:.2f}")
    print(f"File : {chunk.file_name}")
    print()
    print(chunk.text[:300])