from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

class CandidateReply(BaseModel):

    model_config = ConfigDict(extra="forbid")

    intent : Literal[
        "application_status",
        "interview_reschedule",
        "interview_confirmation",
        "salary_enquiry",
        "job_information",
        "withdrawal",
        "urgent_followup",
        "other"
    ]

    reply : str = Field(min_length=1)

    @field_validator("reply")
    @classmethod
    def validate_reply(cls, value: str) -> str:

        value = value.strip()

        if not value:
            raise ValueError("Reply cannot be empty")

        if len(value.split()) >= 50:
            raise ValueError("Reply cannot exceed 50 words")

        return value
    

