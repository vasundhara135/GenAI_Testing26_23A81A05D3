import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api)

response = client.models.generate_content(model="gemini-3.5-flash-lite", contents="Explain Java OOPs in one line")
print(response.text)