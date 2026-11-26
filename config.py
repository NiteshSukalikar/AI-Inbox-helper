"""Shared configuration for the AI Inbox Helper project."""

import os

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("LLM_MODEL")
BASE_URL = os.getenv("LLM_BASE_URL", "https://openrouter.ai/api/v1")

VALID_INTENTS = {
    "application_status",
    "interview_reschedule",
    "interview_confirmation",
    "salary_enquiry",
    "job_information",
    "withdrawal",
    "urgent_followup",
    "other",
}

MAX_INPUT_LENGTH = 2000


def validate():
    """Raise ValueError if required environment variables are missing."""
    missing = []
    if not API_KEY:
        missing.append("OPENROUTER_API_KEY")
    if not MODEL:
        missing.append("LLM_MODEL")
    if missing:
        raise ValueError(
            f"Missing env vars: {', '.join(missing)}. Check your .env file."
        )
