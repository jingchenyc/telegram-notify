#!/bin/sh
# Wait for session file to be uploaded before starting the bot
if [ ! -f "/data/watch_session.session" ]; then
  echo "Session file not found at /data/watch_session.session"
  echo "Please upload it with: fly sftp shell -> put watch_session.session /data/watch_session.session"
  echo "Sleeping until session file appears..."
  while [ ! -f "/data/watch_session.session" ]; do
    sleep 10
  done
  echo "Session file found, starting bot..."
fi

exec python watch.py
