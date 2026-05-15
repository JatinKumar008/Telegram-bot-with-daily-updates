# summarize.py

from tavily import TavilyClient
from google import genai
from dotenv import load_dotenv
import os

from telegram import Bot
import nest_asyncio
import asyncio

# Load environment variables
load_dotenv()

# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# Initialize Tavily
tavily = TavilyClient(api_key=TAVILY_API_KEY)

# Search latest AI news/frameworks
results = tavily.search(
    query="latest updates on AI on 14 May 2026",
    search_depth="advanced",
    max_results=5
)

# Build content string
content = ""

for r in results["results"]:
    content += f"""
Title: {r.get('title', '')}

Content:
{r.get('content', '')}

URL:
{r.get('url', '')}

-------------------
"""

# Prompt
prompt = f"""
You are an AI news editor.

Create a concise daily digest from the following articles.

Requirements:
- Use bullet points
- Keep it short and informative
- Mention important launches/tools
- Avoid repetition

Articles:

{content}
"""

# Generate summary
response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=prompt
)

# Output
print(response.text)



nest_asyncio.apply()

BOT_TOKEN = "8452216464:AAHU544q5-QGakwgZax64VYHwtW8W3EYQPc"
CHAT_ID = "1157675285"

async def send():
    bot = Bot(token=BOT_TOKEN)

    await bot.send_message(
        chat_id=CHAT_ID,
        text=f'{response.text}'
    )

asyncio.run(send())