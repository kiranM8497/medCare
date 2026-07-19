from sentence_transformers import SentenceTransformer

from app.config.settings import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class Embedder:

    def __init__(self):

        logger.info(f"Loading {settings.EMBEDDING_MODEL}")

        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)

    def embed_documents(self, chunks):

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.model.encode(
            texts,
            show_progress_bar=True,
            normalize_embeddings=True,
        )

        for chunk, embedding in zip(chunks, embeddings):
            chunk["embedding"] = embedding.tolist()

        return chunks

    def embed_query(self, query: str):

        embedding = self.model.encode(
            query,
            normalize_embeddings=True,
        )

        return embedding.tolist()