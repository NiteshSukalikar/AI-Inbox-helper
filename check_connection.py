import os
import json
import requests

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
model = os.getenv("LLM_MODEL")
base_url = os.getenv("BASE_URL", "https://openrouter.ai/api/v1")

# Validate the API key and model
if not api_key or not model or not base_url:
    raise ValueError("Configuration is invalid. Please check your .env file.")

# Create URL
url = f"{base_url}/chat/completions"

# Prepare headers and payload
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"      
}

# Prepare payload
payload = {
    "model": model,
    "messages": [        
        {"role": "user", "content": "Say hello in one short sentence."}
    ]
}

# Call the API
try:
    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()  # Raise an error for bad responses (4xx or 5xx)
    result = response.json()
    print("API call successful. Response:", json.dumps(result, indent=2, ensure_ascii=False))
    answer = result["choices"][0]["message"]["content"]
    print('model', result.get("model"))
    print(answer)
except requests.exceptions.RequestException as e:
    print(f"API call failed: {e}")
