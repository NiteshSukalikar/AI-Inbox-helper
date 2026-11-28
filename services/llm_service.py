import requests
from config import Config

class LLMService:

    def __init__(self):

        Config.validate()

        self.api_key = Config.API_KEY
        self.model = Config.MODEL

        self.url = (
            f"{Config.BASE_URL.rstrip('/')}"
            "/chat/completions"
        )

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        response_schema: dict
    ) -> dict:

        headers = {
            "Authorization": f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }

        payload = {
            "model": self.model,

            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],

            "temperature": Config.TEMPERATURE,

            "response_format": {
                "type": "json_schema",
                "json_schema": {
                    "name": "structured_response",
                    "strict": True,
                    "schema": response_schema
                }
            },

            "provider": {
                "require_parameters": True
            }
        }

        response = requests.post(
            self.url,
            headers=headers,
            json=payload,
            timeout=Config.TIMEOUT
        )

        response.raise_for_status()

        result = response.json()

        if result.get("error"):
            raise ValueError("LLM returned an API error.")

        choices = result.get("choices", [])

        if not choices:
             raise ValueError("LLM returned no choices.")

        choices = choices[0]
        message = choices.get("message", {})

        if (
            message.get("refusal")
            or choices.get("finish_reason") != "stop"
        ):
            raise ValueError(
                "LLM response was refused or incomplete."
            )

        content = message.get("content")

        if not isinstance(content, str) or not content.strip():
            raise ValueError("LLM returned empty content.")

        return {
            "content": content,
            "model": result.get("model"),
            "provider": result.get("provider"),
            "usage": result.get("usage", {})
        }