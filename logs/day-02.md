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

## CSV Batch Processing and Intent Grouping

### Objective

Extend the AI Inbox Helper from single-message processing to multiple candidate messages using CSV input.

### Implementation

- Introduced Pandas for CSV data processing.
- Created synthetic candidate messages.
- Implemented reusable batch processing functionality.
- Added CSV structure and duplicate identifier validation.
- Reused the existing InboxService and LLMService.
- Implemented individual record failure isolation.
- Added intent-based grouping and processing summaries.
- Created independent unit tests.

### Engineering Decisions

Selected sequential processing to keep the MVP simple and reduce request bursts against the free LLM API.

Limited the batch size to 20 records to manage initial API usage.

Reused existing AI services instead of duplicating integration logic.

### Actual Observations

- Total candidate messages tested: [Actual count]
- Successfully processed: [Actual count]
- Failed messages: [Actual count]
- Unprocessed messages: [Actual count]
- Correct intent classifications: [Actual count]
- Unit tests passed: [Actual count]
- Unit tests failed: [Actual count]
- API errors encountered: [Actual observation]
- Processing duration: [Actual duration]
- AI code review findings: [Actual findings]

### Key Learnings

- Pandas DataFrames and CSV processing.
- Sequential batch processing.
- Data validation and failure isolation.
- Service reuse and dependency injection.
- Intent-based grouping.
- Latency, throughput, and API quota considerations.

### Next Steps

Build a Streamlit user interface for CSV upload, batch processing, grouped results, and human review.

