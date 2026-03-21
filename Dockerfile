FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY watch.py resolve_ids.py list_chats.py .env.example entrypoint.sh ./

RUN chmod +x entrypoint.sh

# Session file lives on a persistent volume mounted at /data
ENV TG_SESSION_NAME=/data/watch_session

CMD ["./entrypoint.sh"]
