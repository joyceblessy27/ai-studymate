import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

client = genai.Client(api_key=api_key)

for attempt in range(1, 4):                      # try up to 3 times
    try:
        response = client.models.generate_content(
            model=model, contents="Explain RAG in one line."
        )
        print(response.text)
        break
    except Exception as e:
        print(f"Attempt {attempt} failed: {e}")
        time.sleep(5)                            # wait 5 seconds, then retry