import json
import sys

from pydantic import ValidationError
from models.schemas import CandidateReply

from pathlib import Path

from config import API_KEY, MODEL, BASE_URL, VALID_INTENTS, MAX_INPUT_LENGTH, validate

# --- Lazy import: requests is heavy, validate config first ---
validate()

import requests

# Locate project root directory
BASE_DIR = Path(__file__).resolve().parent

# Read AI instructions from the prompt file
system_prompt = (BASE_DIR / "prompts" / "inbox_prompt.txt").read_text(encoding="utf-8")

# Accept a candidate message
candidate_message = input("Enter the message to classify: ").strip()

# --- Input sanitisation ---
if not candidate_message:
    print("⚠ Empty input. Nothing to classify.")
    sys.exit(0)

if len(candidate_message) > MAX_INPUT_LENGTH:
    print(
        f"⚠ Input too long ({len(candidate_message)} chars). "
        f"Truncating to {MAX_INPUT_LENGTH}."
    )
    candidate_message = candidate_message[:MAX_INPUT_LENGTH]

# Prepare the payload for the API request
payload = {
    "model": MODEL,
    "messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": candidate_message},
    ],
    "temperature": 0.1,
    "max_tokens": 256,
    "response_format": {
        "type": "json_schema",
        "json_schema": {
            "name": "candidate_reply",
            "strict": True,
            "schema": CandidateReply.model_json_schema()
        }
    },

    "provider": {
        "require_parameters": True
    }
}

# Send the request to the OpenRouter API
try:
    response = requests.post(
        f"{BASE_URL}/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=60,
    )
    response.raise_for_status()
    result = response.json()

except requests.exceptions.HTTPError as e:
    status = e.response.status_code if e.response is not None else "unknown"
    if status == 401:
        print("❌ Authentication failed. Check your OPENROUTER_API_KEY.")
    elif status == 429:
        print("❌ Rate limited. Wait a moment and retry.")
    elif status == 402:
        print("❌ Insufficient credits on OpenRouter.")
    else:
        print(f"❌ HTTP error {status}: {e}")
    sys.exit(1)

except requests.exceptions.Timeout:
    print("❌ Request timed out after 60 seconds.")
    sys.exit(1)

except requests.exceptions.RequestException as e:
    print(f"❌ Network error: {e}")
    sys.exit(1)

# --- Guard against API-level errors ---
if "error" in result:
    print("❌ API returned an error:", result["error"])
    sys.exit(1)

# --- Extract and validate the AI answer ---
try:
    answer = result["choices"][0]["message"]["content"]

    validated_response = CandidateReply.model_validate_json(answer)

    print("\nValidated Response:")
    print(validated_response.model_dump_json(indent=4))

    print("\nIntent:", validated_response.intent)
    print("Reply:", validated_response.reply)


except (KeyError, IndexError, TypeError, ValidationError):
    print("❌ Unexpected API response shape:")
    print(json.dumps(result, indent=2))
    sys.exit(1)

# try:
#     parsed = json.loads(answer)
#     intent = parsed["intent"]
#     reply = parsed["reply"]
# except (json.JSONDecodeError, KeyError, TypeError) as e:
#     print(f"⚠ Could not parse model output: {e}")
#     print("Raw output:", answer)
#     sys.exit(1)

# --- Validate intent ---
# if intent not in VALID_INTENTS:
#     print(f"⚠ WARNING: Model returned unknown intent: '{intent}'")

# # --- Display results ---
# print("\nModel:", result.get("model"))
# print(f"\nIntent: {intent}")
# print(f"Confidence: {parsed.get('confidence', 'N/A')}")
# print(f"\nDraft Reply:\n{reply}")

# print("\nToken Usage:")
# print(json.dumps(result.get("usage", {}), indent=4))
