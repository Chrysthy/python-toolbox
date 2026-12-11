import os
from dotenv import load_dotenv
import asyncio
from telegram import Bot

load_dotenv()
api_key = os.getenv('TELEGRAM_TOKEN')

print(bool(api_key))