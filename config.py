
import os

from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


class Config:

    API_KEY = os.getenv("OPENROUTER_API_KEY")

    BASE_URL = os.getenv(
        "LLM_BASE_URL",
        "https://openrouter.ai/api/v1"
    )

    MODEL = os.getenv(
        "LLM_MODEL",
        "openrouter/free"
    )

    TIMEOUT = 60

    TEMPERATURE = 0.1

    PROMPT_PATH = (
        BASE_DIR / "prompts" / "inbox_prompt.txt"
    )

    @classmethod
    def validate(cls):

        if not cls.API_KEY:
            raise ValueError(
                "OpenRouter API key is missing."
            )

        if cls.BASE_URL.rstrip("/") != "https://openrouter.ai/api/v1":
            raise ValueError(
                "Invalid OpenRouter base URL."
            )

        if (
            cls.MODEL != "openrouter/free"
            and not cls.MODEL.endswith(":free")
        ):
            raise ValueError(
                "Only free LLM models are allowed."
            )

        if not cls.PROMPT_PATH.is_file():
            raise ValueError(
                "Inbox prompt file is missing."
            )
