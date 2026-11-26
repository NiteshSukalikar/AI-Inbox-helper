# Day 1 — Project Foundation, LLM Integration, and Structured Validation

## Objective

Build a lightweight AI-powered recruitment inbox assistant that classifies candidate messages and generates draft replies, using free cloud-hosted language models — without requiring local model installation or expensive hardware.

---

## Work Completed

### Environment and Configuration

- Configured Python and an isolated virtual environment.
- Installed all required project dependencies.
- Configured OpenRouter API integration with environment-based secret management.
- Verified successful cloud LLM connectivity.

### Classification and Prompt Engineering

- Defined eight candidate intent categories.
- Implemented recruitment-specific system prompts in a dedicated prompt file, separate from application logic.
- Implemented candidate intent classification and draft reply generation.
- Tested all eight intent categories against hand-crafted sample messages.

### Structured Outputs and Response Validation

- Introduced a Pydantic response model as a single source of truth for schema generation and local validation.
- Defined allowed candidate intent categories using a typed `Literal` field.
- Added required-field and custom business-rule validation (non-empty reply, word-count limit).
- Generated a JSON Schema from the Pydantic model and configured schema-based structured output requests through OpenRouter.
- Validated that the API respects the schema contract under the `require_parameters` provider setting.

---

## Problems Encountered

The initial OpenRouter API request failed with a DNS resolution error because the configured API base URL was incorrect.

**Resolution:** Corrected the base URL to `https://openrouter.ai/api/v1`. Connectivity was confirmed immediately after the update.

---

## Observations

### Cloud LLM Integration

| Metric | Value |
|---|---|
| Model | `recursive/flint-v1.0:free` |
| Input tokens | 9 |
| Completion tokens | 151 |
| Reasoning tokens | 142 |
| Total tokens | 160 |
| API cost | $0.00 (free-tier model) |
| Sample response | "Hello there!" |

The model consumed significantly more reasoning tokens than expected for a simple greeting. This highlighted the importance of model selection and token efficiency — reasoning-capable models are well-suited for complex classification tasks but carry overhead even on trivial prompts.

### Intent Classification Results

| Metric | Value |
|---|---|
| Total test cases | 8 |
| Passed | 8 |
| Failed | 0 |
| Sample accuracy | 100% |

All eight candidate messages were classified into their expected intent categories. These results are encouraging but not conclusive. Further testing is required with ambiguous messages, multi-intent messages, and prompt-injection attempts before drawing broader conclusions.

### Structured Output Validation Results

| Test Case | Result |
|---|---|
| Valid response | [Record result] |
| Invalid intent | [Record result] |
| Missing reply field | [Record result] |
| Null reply | [Record result] |
| Empty reply | [Record result] |
| Unexpected field | [Record result] |
| Live structured LLM response | [Record result] |

---

## Engineering Decisions

| Decision | Rationale |
|---|---|
| OpenRouter for model access | Avoids local model installation; provides access to multiple free-tier models via a single API. |
| Direct REST API integration | Chosen over an SDK wrapper to build a concrete understanding of the underlying HTTP communication layer. |
| Environment variables for secrets | Separates API credentials from source code; prevents accidental exposure in version control. |
| System prompt in a dedicated file | Keeps prompt logic decoupled from application code, making iteration faster without touching Python files. |
| Low temperature setting (`0.1`) | Reduces response variability and improves classification consistency across repeated runs. |
| Pydantic for schema and validation | Acts as a single source of truth — the same model generates the JSON Schema sent to the API and validates the response locally, eliminating duplicated validation logic. |
| Mandatory human review by design | All draft replies require human approval before sending; the system makes no autonomous decisions. |

---

## AI-First Development Approach

ChatGPT was used throughout the day to assist with technology selection, implementation planning, API troubleshooting, prompt design, and technical learning. This accelerated delivery while maintaining a clear understanding of each design choice.

Rather than installing a large model locally, cloud-hosted inference was selected based on hardware constraints and the goal of keeping the development environment lightweight.

---

## Key Learnings

- Cloud LLM integration via REST API
- DNS resolution and API base URL configuration
- Environment variable management for secure credential handling
- System prompt and user prompt design
- Intent classification and intent taxonomy design
- Token consumption and the cost of reasoning in capable models
- JSON Schema generation from Pydantic models
- Schema-enforced structured outputs via OpenRouter
- Local response validation with Pydantic field validators
- The distinction between structural validity and factual accuracy

---

## Current Limitations

- Pydantic validation is implemented but not yet covered by automated tests.
- The `confidence` field is defined in the system prompt but is not currently part of the response schema — this mismatch is a known open item.
- Model selection is not fixed; a different free-tier model could change classification behaviour.
- Input processing handles one message at a time; batch processing is not yet implemented.
- The human approval workflow is designed for but not yet implemented.

---

## Next Steps

- Resolve the `confidence` field mismatch between the system prompt and the response schema.
- Add automated tests to cover Pydantic schema validation edge cases.
- Extract the AI integration into a reusable LLM service module.
- Implement CSV-based batch candidate message processing.
