from app.models.retrieved_chunk import RetrievedChunk


class PromptBuilder:

    def build(
        self,
        question: str,
        chunks: list[RetrievedChunk],
    ) -> str:

        context = ""

        for i, chunk in enumerate(chunks, start=1):

            context += (
                f"[Document {i}]\n"
                f"Source: {chunk.file_name}\n"
                f"Category: {chunk.category}\n\n"
                f"{chunk.text}\n\n"
                f"{'-'*60}\n\n"
            )

        prompt = f"""
You are an AI assistant for hospital staff.

Use ONLY the information provided in the context.

If the answer cannot be found,
reply exactly:

I don't have enough information in the provided documents.

Never hallucinate.

================ CONTEXT ================

{context}

================ QUESTION ================

{question}

================ ANSWER ================
"""

        return prompt