from pathlib import Path
import fitz  # PyMuPDF

from app.utils.logger import get_logger

logger = get_logger(__name__)


class PDFLoader:

    def __init__(self, data_dir: str = "data/raw"):
        self.data_dir = Path(data_dir)

    def load_documents(self):

        documents = []

        pdf_files = list(self.data_dir.rglob("*.pdf"))

        logger.info(f"Found {len(pdf_files)} PDF files.")

        for pdf_path in pdf_files:

            try:
                doc = fitz.open(pdf_path)

                text = ""

                for page in doc:
                    text += page.get_text()

                documents.append(
                    {
                        "file_name": pdf_path.name,
                        "category": pdf_path.parent.name,
                        "source": str(pdf_path),
                        "page_count": len(doc),
                        "text": text,
                    }
                )

                logger.info(f"Loaded {pdf_path.name}")

            except Exception as e:
                logger.error(f"Failed loading {pdf_path.name}: {e}")

        return documents