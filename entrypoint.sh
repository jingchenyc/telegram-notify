#!/bin/sh
# If SESSION_BASE64 secret is set, decode it to the session file path
if [ -n "$SESSION_BASE64" ] && [ ! -f "/data/watch_session.session" ]; then
  echo "Decoding session from SECRET..."
  echo "$SESSION_BASE64" | base64 -d > /data/watch_session.session
  echo "Session file written to /data/watch_session.session"
fi

if [ ! -f "/data/watch_session.session" ]; then
  echo "ERROR: No session file found. Set SESSION_BASE64 secret."
  exit 1
fi

exec python watch.py
