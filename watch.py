"""
Telegram userbot: watches specified groups for messages from target users
and forwards notifications to your Saved Messages.

Usage:
    cp .env.example .env    # fill in your credentials
    python watch.py
"""

import asyncio
import os
from dotenv import load_dotenv
from telethon import TelegramClient, events
from telethon.sessions import StringSession
from telethon.tl.types import Channel

load_dotenv()

API_ID = int(os.environ["TG_API_ID"])
API_HASH = os.environ["TG_API_HASH"]

# Prefer StringSession (for cloud deployments) over file-based session
_session_string = os.environ.get("TG_SESSION_STRING", "")
SESSION = StringSession(_session_string) if _session_string else os.environ.get("TG_SESSION_NAME", "watch_session")

def _parse_id(s):
    s = s.strip()
    try:
        return int(s)
    except ValueError:
        return s  # keep as username string if not numeric

TARGET_CHATS = [_parse_id(c) for c in os.environ["TARGET_CHATS"].split(",")]
TARGET_USERS = [_parse_id(u) for u in os.environ["TARGET_USERS"].split(",")]
NOTIFY_TO = os.environ.get("NOTIFY_TO", "me")

async def main():
    async with TelegramClient(SESSION, API_ID, API_HASH) as client:
        @client.on(events.NewMessage(chats=TARGET_CHATS, from_users=TARGET_USERS))
        async def handler(event):
            sender = await event.get_sender()
            chat = await event.get_chat()

            sender_name = (
                getattr(sender, "first_name", None)
                or getattr(sender, "username", None)
                or f"id:{getattr(sender, 'id', '?')}"
            )
            chat_title = getattr(chat, "title", None) or getattr(chat, "username", None) or "Unknown"
            text = event.raw_text or "[non-text message]"

            # Build a direct message link (only supported for supergroups/channels)
            # Telethon chat.id is positive — no -100 prefix
            chat_username = getattr(chat, "username", None)
            msg_id = event.id
            if chat_username:
                link = f"https://t.me/{chat_username}/{msg_id}"
            elif isinstance(chat, Channel):
                link = f"https://t.me/c/{chat.id}/{msg_id}"
            else:
                link = None  # basic groups don't support message links

            msg = (
                f"[notify] {sender_name} posted in \"{chat_title}\"\n"
                f"\n{text}"
                + (f"\n\n{link}" if link else "")
            )

            await client.send_message(NOTIFY_TO, msg)
            print(f"[sent] {sender_name} in {chat_title}: {text[:60]!r}")

        me = await client.get_me()
        print(f"Logged in as: {me.first_name} (@{me.username})")

        # Pre-fetch dialog list so Telethon caches all group entities
        print("Loading dialogs...")
        await client.get_dialogs()

        print(f"Watching chats: {TARGET_CHATS}")
        print(f"Target users:   {TARGET_USERS}")
        print(f"Notify to:      {NOTIFY_TO}")
        print("Listening for messages... (Ctrl+C to stop)\n")

        await client.run_until_disconnected()


asyncio.run(main())
