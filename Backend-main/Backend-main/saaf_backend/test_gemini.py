import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
print(f"API Key loaded: {'yes' if api_key else 'NO KEY FOUND'}")

try:
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents="Say hello in one sentence"
    )
    print(f"Success: {response.text}")
except Exception as e:
    print(f"Failed: {e}")
