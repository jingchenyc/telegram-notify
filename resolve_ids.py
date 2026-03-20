"""
Run this script first to confirm chat IDs and user IDs, then copy them into .env.

Usage:
    python resolve_ids.py
"""

import asyncio
import os
from dotenv import load_dotenv
from telethon import TelegramClient

load_dotenv()

API_ID = int(os.environ["TG_API_ID"])
API_HASH = os.environ["TG_API_HASH"]
SESSION_NAME = os.environ.get("TG_SESSION_NAME", "watch_session")
TARGET_CHATS = [c.strip() for c in os.environ["TARGET_CHATS"].split(",")]
TARGET_USERS = [u.strip() for u in os.environ["TARGET_USERS"].split(",")]

async def main():
    async with TelegramClient(SESSION_NAME, API_ID, API_HASH) as client:
        me = await client.get_me()
        print(f"Logged in as: {me.first_name} (@{me.username})\n")

        print("=== CHATS ===")
        for chat_input in TARGET_CHATS:
            try:
                entity = await client.get_entity(chat_input)
                print(f"  input:    {chat_input!r}")
                print(f"    id       = {entity.id}")
                print(f"    title    = {getattr(entity, 'title', None)}")
                print(f"    username = {getattr(entity, 'username', None)}")
            except Exception as e:
                print(f"  input: {chat_input!r}  ERROR: {e}")

        print("\n=== USERS ===")
        for user_input in TARGET_USERS:
            try:
                entity = await client.get_entity(user_input)
                print(f"  input:    {user_input!r}")
                print(f"    id         = {entity.id}")
                print(f"    first_name = {getattr(entity, 'first_name', None)}")
                print(f"    username   = {getattr(entity, 'username', None)}")
            except Exception as e:
                print(f"  input: {user_input!r}  ERROR: {e}")


asyncio.run(main())
