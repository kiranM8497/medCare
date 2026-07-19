from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

from app.config.settings import settings
from app.utils.logger import get_logger
import uuid
logger = get_logger(__name__)

client = QdrantClient(
    host=settings.QDRANT_HOST,
    port=settings.QDRANT_PORT,
)


class QdrantStore:

    def __init__(self):
        self.collection_name = settings.COLLECTION_NAME

    def create_collection(self):

        collections = [
            c.name for c in client.get_collections().collections
        ]

        if self.collection_name in collections:
            logger.info("Collection already exists.")
            return

        client.create_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE,
            ),
        )

        logger.info(f"Created collection {self.collection_name}")

    # 👇 Create it here (same indentation as create_collection)
    def upload_chunks(self, chunks):

        points = []

        for idx, chunk in enumerate(chunks):

            points.append(
                PointStruct(
                    id=str(uuid.uuid4()),
                    vector=chunk["embedding"],
                    payload={
                        "text": chunk["text"],
                        "file_name": chunk["file_name"],
                        "category": chunk["category"],
                        "source": chunk["source"],
                    },
                )
            )

        client.upsert(
            collection_name=self.collection_name,
            points=points,
        )

        logger.info(f"Uploaded {len(points)} vectors.")