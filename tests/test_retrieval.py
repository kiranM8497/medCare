from app.retrieval.retriever import Retriever

retriever = Retriever()

results = retriever.search(
    "What is VPN policy?"
)

print(f"\nFound {len(results)} results\n")

for i, result in enumerate(results, start=1):

    print("=" * 60)

    print(f"Result {i}")

    print(f"Score: {result.score:.4f}")

    print(f"File: {result.payload['file_name']}")

    print()

    print(result.payload["text"][:300])