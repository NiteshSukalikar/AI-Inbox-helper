import os

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
model = os.getenv("LLM_MODEL")

if api_key and model != "your_actual_api_key":
    print("Configuration is valid.")
else:
    print("Configuration is invalid. Please check your .env file.")

print('selected model:', model);    