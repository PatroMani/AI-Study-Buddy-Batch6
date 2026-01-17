from google.genai import Client
import os

client = Client(api_key=os.getenv("GEMINI_API_KEY"))

for model in client.models.list():
    print(model.name)