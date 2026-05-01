#!/usr/bin/env python3
"""
Ingest Kaggle competition data from aikaggler into kaggle_wiki.

Usage:
    python scripts/ingest.py --slug home-credit-default-risk
    python scripts/ingest.py --all
    python scripts/ingest.py --all --no-ollama        # fast, no AI summaries
    python scripts/ingest.py --all --workers 4        # parallel Ollama calls
    python scripts/ingest.py --rebuild-indexes        # rebuild markdown without re-ingesting

Environment variables:
    KAGGLE_SOURCE_DIR      path to aikaggler/data directory (required for --slug / --all)
    OLLAMA_URL             Ollama API endpoint (default: http://localhost:11434/api/chat)
    OLLAMA_MODEL           model name (default: gemma4:latest)
    OLLAMA_TIMEOUT         request timeout in seconds (default: 180)
    OLLAMA_TEMPERATURE     sampling temperature (default: 0.2)
    MIN_CONTENT_CHARS      min body chars to include a solution/notebook (default: 100)
"""

import argparse
import os
import sys
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed

from wiki import build, config, indexes


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Ingest Kaggle competitions into kaggle_wiki",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--slug", metavar="SLUG", help="Ingest a single competition")
    group.add_argument("--all", action="store_true", help="Ingest all competitions")
    group.add_argument("--rebuild-indexes", action="store_true", help="Rebuild index pages from existing meta.json files")
    parser.add_argument("--model", default=config.OLLAMA_MODEL, help=f"Ollama model (default: {config.OLLAMA_MODEL})")
    parser.add_argument("--no-ollama", action="store_true", help="Skip AI generation — use raw JSON summaries")
    parser.add_argument("--force", action="store_true", help="Re-ingest already-processed competitions")
    parser.add_argument("--workers", type=int, default=1, metavar="N", help="Parallel workers for Ollama calls (default: 1)")
    parser.add_argument("--verbose", action="store_true", help="Print full tracebacks on errors")
    return parser.parse_args()


def _print_result(slug: str, status: str, reason: str, index: int, total: int, mode: str) -> None:
    prefix = f"[{index}/{total}] {slug} ({mode}) ..."
    if status == "done":
        print(f"{prefix} done")
    elif reason == "already ingested":
        print(f"{prefix} skip (already ingested)")
    else:
        print(f"{prefix} skip ({reason})")


def _run_one(slug: str, model: str, force: bool, use_ollama: bool, verbose: bool) -> tuple[str, str, str]:
    """Returns (slug, status, reason)."""
    try:
        status, reason = build.ingest_competition(slug, model, force, use_ollama)
        return slug, status, reason
    except Exception as exc:
        if verbose:
            traceback.print_exc()
        return slug, "error", str(exc)


def main() -> None:
    args = parse_args()
    use_ollama = not args.no_ollama

    if args.rebuild_indexes:
        indexes.rebuild_indexes()
        return

    if not os.environ.get("KAGGLE_SOURCE_DIR"):
        sys.exit("Error: set KAGGLE_SOURCE_DIR to your aikaggler/data directory")

    slugs: list[str] = (
        [args.slug] if args.slug
        else sorted(d.name for d in config.SOURCE_BASE.iterdir() if d.is_dir())
    )

    total = len(slugs)
    counts: dict[str, int] = {"done": 0, "skipped": 0, "error": 0}
    mode = "ollama" if use_ollama else "no-ollama"

    if args.workers > 1:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = {
                pool.submit(_run_one, slug, args.model, args.force, use_ollama, args.verbose): (i, slug)
                for i, slug in enumerate(slugs, 1)
            }
            completed = 0
            for future in as_completed(futures):
                completed += 1
                slug, status, reason = future.result()
                i = futures[future][0]
                _print_result(slug, status, reason, i, total, mode)
                counts[status] = counts.get(status, 0) + 1
    else:
        for i, slug in enumerate(slugs, 1):
            _, status, reason = _run_one(slug, args.model, args.force, use_ollama, args.verbose)
            _print_result(slug, status, reason, i, total, mode)
            counts[status] = counts.get(status, 0) + 1

    print(
        f"\nDone: {counts['done']}  |  "
        f"Skipped: {counts['skipped']}  |  "
        f"Errors: {counts['error']}"
    )
    if counts["done"] > 0:
        indexes.rebuild_indexes()


if __name__ == "__main__":
    main()
