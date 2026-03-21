# telegram-notify

A Telegram userbot that watches specified groups for messages from target users and forwards notifications to your Saved Messages (or any chat you choose).

Built with [Telethon](https://github.com/LonamiWebs/Telethon). Deployed on [Fly.io](https://fly.io) (free tier).

---

## How it works

`watch.py` runs as a Telegram client under your own account. When a target user posts in one of the watched groups, it immediately forwards you a notification with the sender's name, group name, message text, and a direct link to the message.

---

## Prerequisites

- Python 3.10+
- A Telegram account
- API credentials from [my.telegram.org](https://my.telegram.org)

---

## Local setup

**1. Clone the repo**

```bash
git clone git@github.com:jingchenyc/telegram-notify.git
cd telegram-notify
```

**2. Install dependencies**

```bash
make install
```

**3. Configure environment**

```bash
cp .env.example .env
```

Edit `.env` and fill in your values:

| Variable | Description |
|---|---|
| `TG_API_ID` | Your Telegram API ID (from my.telegram.org) |
| `TG_API_HASH` | Your Telegram API hash |
| `TG_SESSION_NAME` | Session file name (default: `watch_session`) |
| `TARGET_CHATS` | Comma-separated group usernames or numeric IDs to watch |
| `TARGET_USERS` | Comma-separated usernames or numeric IDs to track |
| `NOTIFY_TO` | Where to send notifications (`me` for Saved Messages, or a username/ID) |

**4. Find chat and user IDs**

List all groups your account has joined:
```bash
python list_chats.py
```

Resolve usernames to numeric IDs (more reliable for watching):
```bash
make resolve
```

**5. Run locally**

```bash
make watch
```

On first run, Telethon will prompt you to log in (phone number + verification code). A `.session` file is saved locally for subsequent runs.

---

## Deploy to Fly.io (free)

The bot runs 24/7 on Fly.io's free tier using a `shared-cpu-1x 256MB` machine.

**1. Install flyctl and log in**

```bash
brew install flyctl
fly auth login
```

**2. Create the app**

```bash
fly launch --no-deploy
```

**3. Generate a StringSession from your local session**

```bash
python -c "
import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
from dotenv import load_dotenv
load_dotenv('.env')
import os

async def main():
    async with TelegramClient(os.environ['TG_SESSION_NAME'], int(os.environ['TG_API_ID']), os.environ['TG_API_HASH']) as client:
        print(StringSession.save(client.session))

asyncio.run(main())
"
```

**4. Set secrets**

```bash
fly secrets set \
  TG_API_ID=your_api_id \
  TG_API_HASH=your_api_hash \
  TG_SESSION_STRING="1BVts..." \
  TARGET_CHATS="-1001234567890" \
  TARGET_USERS="123456789" \
  NOTIFY_TO=me
```

**5. Deploy**

```bash
make deploy
```

**6. Check logs**

```bash
make logs
```

You should see:
```
Logged in as: Your Name (@username)
Loading dialogs...
Watching chats: [...]
Target users:   [...]
Listening for messages... (Ctrl+C to stop)
```

---

## Project structure

```
telegram-notify/
├── watch.py          # Main watcher — monitors groups and sends notifications
├── resolve_ids.py    # Helper to look up numeric IDs for chats and users
├── list_chats.py     # Helper to list all joined groups/channels
├── entrypoint.sh     # Docker entrypoint
├── Dockerfile        # Container definition for Fly.io
├── fly.toml          # Fly.io app config
├── .env.example      # Environment variable template
├── requirements.txt  # Python dependencies
└── Makefile          # Convenience commands (install, watch, deploy, logs)
```

---

## Updating target users or chats

No redeploy needed — just update the secret and the machine restarts automatically:

```bash
fly secrets set TARGET_USERS="new_user_id"
fly secrets set TARGET_CHATS="-1001234567890,-1009876543210"
```

---

## Notes

- Message links are only generated for supergroups and channels. Basic groups do not support direct message links.
- The `.session` file and `.env` are excluded from version control — keep them private.
- `TG_SESSION_STRING` takes priority over `TG_SESSION_NAME` when set.
