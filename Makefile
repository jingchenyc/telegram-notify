install:
	python3 -m venv .venv
	.venv/bin/pip install -r requirements.txt

resolve:
	.venv/bin/python resolve_ids.py

watch:
	.venv/bin/python watch.py

# --- Fly.io deployment ---

deploy:
	fly deploy

logs:
	fly logs

ssh:
	fly ssh console
