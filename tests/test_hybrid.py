from app.retrieval.hybrid_retriever import HybridRetriever

retriever = HybridRetriever()

results = retriever.search(
    "What is antibiotic stewardship?",
    top_k=5,
)

for i, chunk in enumerate(results, start=1):

    print("=" * 60)
    print(f"Rank : {i}")
    print(f"File : {chunk.file_name}")
    print()
    print(chunk.text[:300])