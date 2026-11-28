## Reusable LLM Service and Application Architecture

### Objective

Refactor the existing AI integration into reusable components to prepare the application for CSV processing and the Streamlit user interface.

### Implementation

- Centralized application configuration.
- Separated LLM communication from recruitment-specific business logic.
- Introduced constructor dependency injection.
- Preserved structured output and Pydantic validation.
- Introduced pending review status for generated replies.
- Created independent unit tests using a fake LLM service.

### Key Learnings

- Separation of concerns improves maintainability.
- A reusable AI service can support multiple business modules.
- Dependency injection enables isolated testing.
- Application-controlled review states are safer than allowing an AI model to approve its own output.
- Unit testing application logic does not require live AI inference.

### Actual Observations

- Live API test result: [Record actual result]
- Unit tests passed: [Record actual count]
- Unit tests failed: [Record actual count]
- AI code review findings: [Record actual findings]
- Improvements accepted or rejected: [Record decisions and reasons]

### Next Steps

Implement CSV input validation, batch candidate message processing and intent-based grouping.