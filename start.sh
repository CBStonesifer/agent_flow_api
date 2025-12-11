#!/bin/bash

cd "$(dirname "$0")"

if [ ! -d ".venv" ]; then
    echo "Virtual environment not found. Creating one..."
    uv venv
fi

source .venv/bin/activate

uv sync

echo "Starting Agent Flow API server on http://localhost:8000"
python main.py
