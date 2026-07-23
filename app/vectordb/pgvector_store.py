from sqlalchemy import create_engine, text
from app.config.settings import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


DATABASE_URL = (
    f"postgresql+psycopg://"
    f"{settings.POSTGRES_USER}:"
    f"{settings.POSTGRES_PASSWORD}@"
    f"{settings.POSTGRES_HOST}:"
    f"{settings.POSTGRES_PORT}/"
    f"{settings.POSTGRES_DB}"
)


class PGVectorStore:

    def __init__(self):
        self.engine = create_engine(DATABASE_URL)
        logger.info("Connected to PostgreSQL")
        
        
    def upload_chunks(self, chunks):

        with self.engine.begin() as conn:

            for chunk in chunks:

                embedding = "[" + ",".join(map(str, chunk["embedding"])) + "]"

                conn.execute(
                    text("""
                        INSERT INTO document_chunks
                        (id, text, file_name, category, page, embedding)
                        VALUES
                        (:id, :text, :file_name, :category, :page, :embedding)
                        ON CONFLICT (id) DO NOTHING
                    """),
                    {
                        "id": chunk["chunk_id"],
                        "text": chunk["text"],
                        "file_name": chunk["file_name"],
                        "category": chunk["category"],
                        "page": chunk["page_count"],
                        "embedding": embedding,
                    }
                )

        logger.info(f"Uploaded {len(chunks)} chunks to PostgreSQL")    
        
    def search(self, query_embedding, top_k=20, category=None):

        embedding = "[" + ",".join(map(str, query_embedding)) + "]"

        with self.engine.connect() as conn:

            if category:

                result = conn.execute(
                    text("""
                        SELECT
                            id,
                            text,
                            file_name,
                            category,
                            page,
                            embedding <=> CAST(:embedding AS vector) AS distance
                        FROM document_chunks
                        WHERE category = :category
                        ORDER BY embedding <=> CAST(:embedding AS vector)
                        LIMIT :top_k
                    """),
                    {
                        "embedding": embedding,
                        "category": category,
                        "top_k": top_k,
                    },
                )

            else:

                result = conn.execute(
                    text("""
                        SELECT
                            id,
                            text,
                            file_name,
                            category,
                            page,
                            embedding <=> CAST(:embedding AS vector) AS distance
                        FROM document_chunks
                        ORDER BY embedding <=> CAST(:embedding AS vector)
                        LIMIT :top_k
                    """),
                    {
                        "embedding": embedding,
                        "top_k": top_k,
                    },
                )

            return result.mappings().all()    
        
        
        