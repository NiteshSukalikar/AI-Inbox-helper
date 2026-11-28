
from config import Config
from models.schemas import CandidateReply
from services.llm_service import LLMService


class InboxService:

    def __init__(self, llm_service=None):

        self.llm_service = (
            llm_service
            if llm_service is not None
            else LLMService()
        )

        self.system_prompt = (
            Config.PROMPT_PATH.read_text(
                encoding="utf-8"
            )
        )

    def analyze_message(
        self,
        candidate_message: str
    ) -> dict:

        candidate_message = candidate_message.strip()

        if not candidate_message:
            raise ValueError(
                "Candidate message cannot be empty."
            )

        # Call the reusable LLM service
        result = self.llm_service.generate(
            system_prompt=self.system_prompt,
            user_prompt=candidate_message,
            response_schema=(
                CandidateReply.model_json_schema()
            )
        )

        # Validate the AI response
        validated = CandidateReply.model_validate_json(
            result["content"]
        )

        # Return application-ready data
        return {
            "message": candidate_message,
            "intent": validated.intent,
            "reply": validated.reply,
            "status": "pending_review",
            "model": result["model"],
            "provider": result["provider"],
            "usage": result["usage"]
        }
