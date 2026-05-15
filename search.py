# search.py

from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_topic(topic, max_results=5):

    response = client.search(
        query=topic,
        max_results=max_results
    )

    return response["results"]

# search.py

def format_results(results):

    formatted = ""

    for r in results:

        formatted += f"""
TITLE: {r.get('title', '')}

CONTENT:
{r.get('content', '')}

URL:
{r.get('url', '')}

-------------------
"""

    return formatted