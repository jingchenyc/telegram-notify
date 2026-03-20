# telegram-notify

A lightweight Telegram userbot that watches specified groups for messages from target users and forwards notifications to your Saved Messages (or any chat you choose).

Built with [Telethon](https://github.com/LonamiWebs/Telethon).

---

## How it works

`watch.py` runs as a Telegram client under your own account. When a target user posts in one of the watched groups, it immediately sends you a notification containing the sender's name, group name, message text, and a direct link to the message.

---

## Prerequisites

- Python 3.10+
- A Telegram account
- API credentials from [my.telegram.org](https://my.telegram.org)

---

## Setup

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

**4. (Optional) Resolve IDs**

If you only know usernames but want to use numeric IDs (more reliable), run:

```bash
make resolve
```

This prints the numeric IDs for all entries in `TARGET_CHATS` and `TARGET_USERS`.

**5. List your chats**

To browse all groups/channels your account has joined:

```bash
python list_chats.py
```

---

## Running

```bash
make watch
```

On first run, Telethon will prompt you to log in (phone number + verification code). A `.session` file is saved locally for subsequent runs.

Press `Ctrl+C` to stop.

---

## Project structure

```
telegram-notify/
├── watch.py          # Main watcher — monitors groups and sends notifications
├── resolve_ids.py    # Helper to look up numeric IDs for chats and users
├── list_chats.py     # Helper to list all joined groups/channels
├── .env.example      # Environment variable template
├── requirements.txt  # Python dependencies
└── Makefile          # Convenience commands
```

---

## Notes

- Message links are only generated for supergroups and channels. Basic groups do not support direct message links.
- The `.session` file and `.env` are excluded from version control — keep them private.
