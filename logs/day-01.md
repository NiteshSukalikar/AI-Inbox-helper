# Day 1 — Project Foundation, LLM Integration and Prompt Engineering

## Objective

Set up a lightweight AI-powered recruitment inbox assistant using free cloud-hosted LLMs without requiring local model installation or expensive hardware.

## Work Completed

- Configured Python and an isolated virtual environment.
- Installed required project dependencies.
- Configured OpenRouter API integration.
- Implemented environment-based configuration and secure API key management.
- Verified successful cloud LLM connectivity.
- Implemented recruitment-specific system prompts.
- Defined eight candidate intent categories.
- Implemented candidate intent classification and draft reply generation.
- Separated prompt instructions from application logic.
- Tested all eight intent categories.

## Problems Encountered

The initial OpenRouter API request failed with a DNS resolution error because the configured API hostname was incorrect.

## Resolution

Corrected the API base URL to:

https://openrouter.ai/api/v1

Successfully verified the connection after updating the configuration.

## Actual Observations

### Cloud LLM Integration

- Model: recursive/flint-v1.0:free
- Input tokens: 9
- Completion tokens: 151
- Reasoning tokens: 142
- Total tokens: 160
- API cost: $0
- Response: Hello there!

The model consumed significantly more reasoning tokens than expected for a simple greeting. This highlighted the importance of model selection and token efficiency.

### Intent Classification Evaluation

- Total test cases: 8
- Passed: 8
- Failed: 0
- Classification accuracy on this sample: 100%

The AI successfully classified the eight tested candidate messages into their expected categories. Further testing with ambiguous, multi-intent and unexpected messages is required before drawing broader conclusions.

## AI-First Development Approach

Used ChatGPT to assist with technology selection, implementation planning, API troubleshooting, prompt design and technical learning.

Rather than installing a large AI model locally, selected cloud-hosted inference based on hardware constraints.

## Engineering Decisions

- Selected OpenRouter to avoid local model installation.
- Selected REST API integration to understand the underlying communication process.
- Used environment variables to separate secrets from source code.
- Maintained system prompts in a separate text file for easier iteration.
- Used a low temperature setting to reduce response variability.
- Designed the application around mandatory human review.

## Key Learnings

- Cloud LLM integration
- REST API communication
- DNS resolution
- Environment variables
- System prompts and user prompts
- Intent classification
- Intent taxonomy design
- Token consumption
- Prompt engineering
- Basic AI evaluation

## Current Limitations

- AI-generated JSON is not yet validated.
- Model selection is not fixed.
- Error handling requires improvement.
- Multiple-message processing is not implemented.
- Human approval workflow is not implemented.

## Next Steps

- Implement structured JSON outputs.
- Introduce Pydantic validation.
- Create a reusable LLM service.
- Implement CSV-based candidate message processing.