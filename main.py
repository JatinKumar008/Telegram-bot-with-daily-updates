# main.py

import asyncio

from topics import TOPICS
from search import search_topic, format_results
from summary import summarize_content
from telegram_sender import send_telegram_message

async def run_agent():

    final_digest = ""

    for topic in TOPICS:

        print(f"Searching topic: {topic}")

        results = search_topic(topic)

        formatted_content = format_results(results)

        summary = summarize_content(
            formatted_content
        )

        final_digest += f"""

========================
TOPIC: {topic}
========================

{summary}

"""

    await send_telegram_message(final_digest)

asyncio.run(run_agent())