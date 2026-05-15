# summarizer.py

from google import genai
from dotenv import load_dotenv
import os

from prompts import DAILY_DIGEST_PROMPT

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


client = genai.Client(api_key=GEMINI_API_KEY)


def summarize_content(content):

    prompt = DAILY_DIGEST_PROMPT.format(
        content=content
    )

    response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=prompt
)

    return response.text