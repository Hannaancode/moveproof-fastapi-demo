#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
printf '\nOpen http://127.0.0.1:8000 in your browser. Ctrl+C to stop.\n'
python -m uvicorn main:app --host 127.0.0.1 --port 8000
