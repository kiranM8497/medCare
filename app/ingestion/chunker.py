from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentChunker:

    def __init__(
        self,
        chunk_size=500,
        chunk_overlap=100,
    ):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

    def chunk_documents(self, documents):

        chunks = []

        for doc in documents:

            split_text = self.splitter.split_text(doc["text"])

            for i, chunk in enumerate(split_text):

                chunks.append(
                    {
                        "chunk_id": f'{doc["file_name"]}_{i}',
                        "text": chunk,
                        "file_name": doc["file_name"],
                        "category": doc["category"],
                        "source": doc["source"],
                        "page_count": doc["page_count"],
                    }
                )

        return chunks