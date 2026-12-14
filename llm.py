import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)


def prompt(question):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question
    )
    return response.text


def prompt_json(question):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config={
            "response_mime_type": "application/json"
        }
    )
    return json.loads(response.text)


if __name__ == "__main__":
    print(prompt("What is the capital of France?"))