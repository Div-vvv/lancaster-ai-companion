import logging
import google.generativeai as genai
from .config import settings

logger = logging.getLogger(__name__)

# Load Gemini key safely
gemini_key = getattr(settings, "gemini_api_key", None)

if gemini_key:
    genai.configure(api_key=gemini_key)
else:
    logger.error("GEMINI_API_KEY is missing in your .env file")


def call_ai(prompt: str) -> str:
    """
    Calls Google Gemini 1.5 Flash to generate a study plan.
    Safe + simple + reliable for demo.
    """
    try:
        logger.info("Calling Gemini AI...")

        model = genai.GenerativeModel("gemini-2.5-flash")

        response = model.generate_content(prompt)

        # Gemini returns a response object with .text
        if hasattr(response, "text") and response.text:
            return response.text.strip()

        return "No response generated."

    except Exception as e:
        logger.exception("Gemini API error: %s", e)
        raise RuntimeError("AI_SERVICE_ERROR")
