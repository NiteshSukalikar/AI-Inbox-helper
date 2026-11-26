from config import API_KEY, MODEL

if API_KEY and API_KEY != "your_api_key_here" and MODEL:
    print("Configuration is valid.")
else:
    print("Configuration is invalid. Please check your .env file.")

print("Selected model:", MODEL)
