from app.services.search_service import SearchService

service = SearchService()

results = service.search(
    "How should antibiotics be used?"
)
print(f"\nFound {len(results)} results\n")
for i, r in enumerate(results, 1):

    print("=" * 70)
    print(f"Rank : {i}")
    print(f"File : {r.file_name}")
    print()
    print(r.text)