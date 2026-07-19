from sentence_transformers import CrossEncoder
from app.utils.logger import get_logger

logger = get_logger(__name__)


class Reranker:

    def __init__(self):

        logger.info("Loading BAAI/bge-reranker-v2-m3")

        self.model = CrossEncoder(
            "BAAI/bge-reranker-v2-m3",
            trust_remote_code=True,
        )

    def rerank(self, query, results, top_k=5):

        pairs = [
            (query, result.text)
            for result in results
        ]

        scores = self.model.predict(pairs)

        ranked = sorted(
            zip(results, scores),
            key=lambda x: x[1],
            reverse=True,
        )

        return [item[0] for item in ranked[:top_k]]