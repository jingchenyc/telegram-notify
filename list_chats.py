"""
List all dialogs (groups, channels, private chats) your account has joined.

Usage:
    python list_chats.py
"""
import asyncio
import os
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import Channel, Chat

load_dotenv()

API_ID = int(os.environ["TG_API_ID"])
API_HASH = os.environ["TG_API_HASH"]
SESSION_NAME = os.environ.get("TG_SESSION_NAME", "watch_session")


async def main():
    async with TelegramClient(SESSION_NAME, API_ID, API_HASH) as client:
        async for dialog in client.iter_dialogs():
            entity = dialog.entity
            if isinstance(entity, (Channel, Chat)):
                print(f"id={dialog.id}  title={dialog.title!r}  username={getattr(entity, 'username', None)}")


asyncio.run(main())
