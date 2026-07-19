from app.retrieval.retriever import Retriever
from app.reranker.reranker import Reranker

query = "What is antibiotic stewardship?"

retriever = Retriever()
reranker = Reranker()

results = retriever.search(query, top_k=20)

reranked = reranker.rerank(
    query,
    results,
    top_k=5,
)

for i, r in enumerate(reranked, 1):

    print("=" * 70)
    print(f"Rank : {i}")
    print(f"File : {r.payload['file_name']}")
    print()
    print(r.payload["text"][:30])
    print()