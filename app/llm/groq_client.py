from groq import Groq

from app.config.settings import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class GroqClient:

    def __init__(self):

        logger.info("Initializing Groq client")

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def generate(self, prompt: str):

        response = self.client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an AI assistant for hospital staff. "
                        "Answer ONLY from the provided context. "
                        "If the answer is not present, say you don't know."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],

            temperature=0.2,
        )

        return response.choices[0].message.content