import os
from pathlib import Path

SOURCE_BASE = Path(os.environ.get("KAGGLE_SOURCE_DIR", ""))
WIKI_BASE = Path(__file__).parent.parent.parent / "wiki"
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/chat")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "gemma4:latest")
OLLAMA_TIMEOUT = int(os.environ.get("OLLAMA_TIMEOUT", "180"))
OLLAMA_TEMPERATURE = float(os.environ.get("OLLAMA_TEMPERATURE", "0.2"))
MIN_CONTENT_CHARS = int(os.environ.get("MIN_CONTENT_CHARS", "100"))
