default:
    @just --list

# Ingest a single competition by slug
ingest slug:
    uv run scripts/ingest.py --slug {{slug}}

# Ingest all competitions (with Ollama AI summaries)
ingest-all:
    uv run scripts/ingest.py --all

# Ingest all competitions without Ollama (fast, no AI summaries)
ingest-all-fast:
    uv run scripts/ingest.py --all --no-ollama

# Rebuild index markdown files without re-ingesting competitions
rebuild-indexes:
    uv run scripts/ingest.py --rebuild-indexes
