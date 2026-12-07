
import os
from google import genai
from dotenv import load_dotenv
from google.genai import types
# Load environment variables
load_dotenv()

# Get environment variables
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is missing from .env")

# Initialize Gemini client
client = genai.Client(
    api_key=GOOGLE_API_KEY,
    http_options=types.HttpOptions(
        timeout=120000
    )
)
PROMPT = """
Generate an ideal Dockerfile for {language} with best practices.
Just share the Dockerfile without any explanation.

Include:
- Base image
- Installing dependencies
- Setting working directory
- Adding source code
- Running the application
"""

def generate_dockerfile(language):
    try:
        print(f"Generating Dockerfile for {language}...")

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=PROMPT.format(language=language)
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response")

        return response.text

    except Exception as error:
        print(f"Gemini API error: {error}")
        return None

if __name__ == '__main__':
    language = input("Enter the programming language: ")
    dockerfile = generate_dockerfile(language)
    print("\nGenerated Dockerfile:\n")
    print(dockerfile)