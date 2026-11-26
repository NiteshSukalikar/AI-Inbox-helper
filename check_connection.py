import json

import requests

from config import API_KEY, MODEL, BASE_URL, validate

validate()

# Prepare headers and payload
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

payload = {
    "model": MODEL,
    "messages": [
        {"role": "user", "content": "Say hello in one short sentence."}
    ],
}

# Call the API
try:
    response = requests.post(
        f"{BASE_URL}/chat/completions",
        headers=headers,
        json=payload,
        timeout=60,
    )
    response.raise_for_status()
    result = response.json()

    print("API call successful.")
    answer = result["choices"][0]["message"]["content"]
    print("Model:", result.get("model"))
    print("Response:", answer)

except requests.exceptions.HTTPError as e:
    status = e.response.status_code if e.response is not None else "unknown"
    if status == 401:
        print("❌ Authentication failed. Check your OPENROUTER_API_KEY.")
    elif status == 429:
        print("❌ Rate limited. Wait a moment and retry.")
    else:
        print(f"❌ HTTP error {status}: {e}")

except requests.exceptions.Timeout:
    print("❌ Request timed out after 60 seconds.")

except requests.exceptions.RequestException as e:
    print(f"❌ Network error: {e}")
