from app.services.rag_service import RAGService

rag = RAGService()

response = rag.ask(
    "What is antibiotic stewardship?",
    category="clinical",
)

print("\nANSWER\n")
print(response["answer"])

print("\nSOURCES\n")

for chunk in response["chunks"]:

    print(chunk.file_name)