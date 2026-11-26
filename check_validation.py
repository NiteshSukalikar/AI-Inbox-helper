from pydantic import ValidationError
from models.schemas import CandidateReply

ai_response = """
{
    "intent": "salary_enquiry",
    "reply": "Thank you. We will confirm the salary details."
}
"""

try:
    result = CandidateReply.model_validate_json(ai_response);

    print("Validation successful!")
    print("Intent:", result.intent)
    print("Reply:", result.reply)

except ValidationError as error:

    print("Validation failed!")
    print(error)