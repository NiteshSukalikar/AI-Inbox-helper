import pytest

from services.inbox_service import InboxService


class FakeLLMService:

    def generate(
        self,
        system_prompt,
        user_prompt,
        response_schema
    ):

        return {
            "content": """
            {
                "intent": "salary_enquiry",
                "reply": "Thank you for your interest."
            }
            """,
            "model": "fake-test-model",
            "provider": "local-test",
            "usage": {
                "total_tokens": 0,
                "cost": 0
            }
        }


def test_analyze_message():

    service = InboxService(FakeLLMService())

    result = service.analyze_message(
        "What is the salary range?"
    )

    assert result["intent"] == "salary_enquiry"

    assert result["status"] == "pending_review"

    assert result["usage"]["cost"] == 0


def test_empty_message():

    service = InboxService(FakeLLMService())

    with pytest.raises(ValueError):

        service.analyze_message("   ")