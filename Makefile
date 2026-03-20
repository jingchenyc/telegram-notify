install:
	python3 -m venv .venv
	.venv/bin/pip install -r requirements.txt

resolve:
	.venv/bin/python resolve_ids.py

watch:
	.venv/bin/python watch.py
