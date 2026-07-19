from sqlalchemy import create_engine
from app.config.settings import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


DATABASE_URL = (
    f"postgresql+psycopg://{settings.POSTGRES_USER}:"
    f"{settings.POSTGRES_PASSWORD}@"
    f"{settings.POSTGRES_HOST}:"
    f"{settings.POSTGRES_PORT}/"
    f"{settings.POSTGRES_DB}"
)
print(DATABASE_URL)
engine = create_engine(DATABASE_URL)

logger.info("Connected to PostgreSQL")