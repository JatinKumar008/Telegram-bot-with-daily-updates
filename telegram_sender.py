# telegram_sender.py

from telegram import Bot
import asyncio
from dotenv import load_dotenv
import os
from utils import chunk_text


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

async def send_telegram_message(message):
    chunks = chunk_text(message)


    bot = Bot(token=BOT_TOKEN)

    for chunk in chunks:

        await bot.send_message(
        chat_id=CHAT_ID,
        text=chunk
        )