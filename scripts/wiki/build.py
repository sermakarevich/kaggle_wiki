import json
import shutil
from pathlib import Path

from . import config
from . import ollama
from .normalize import (
    normalize_metric,
    normalize_model_families,
    normalize_framework_families,
    prize_tier,
    safe_filename,
)


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


def _md_has_content(path: Path) -> bool:
    if not path.exists():
        return False
    body_chars = sum(
        len(line)
        for line in path.read_text().splitlines()
        if line.strip()
        and not line.startswith("#")
        and not line.startswith("- **")
        and not line.startswith("---")
    )
    return body_chars >= config.MIN_CONTENT_CHARS


def _nb_ipynb(entry: Path) -> str | None:
    hits = list(entry.glob("*.ipynb"))
    return hits[0].name if hits else None


def _sol_names(sol_src: Path) -> list[str]:
    if not sol_src.is_dir():
        return []
    return sorted(
        e.name for e in sol_src.iterdir()
        if e.is_dir() and _md_has_content(e / "solution.md")
    )


def _nb_entries(nb_src: Path) -> list[tuple[str, str]]:
    if not nb_src.is_dir():
        return []
    entries = []
    for e in sorted(nb_src.iterdir()):
        if not e.is_dir():
            continue
        if not _md_has_content(e / "notebook.md"):
            continue
        ipynb = _nb_ipynb(e)
        if ipynb:
            entries.append((e.name, ipynb))
    return entries


def _check_source(src: Path) -> str | None:
    """Return a skip reason string, or None if the competition is ready to ingest."""
    if not (src / "competition.classification.json").exists():
        return "missing competition.classification.json"
    has_solutions = (src / "aggregated_solutions.json").exists()
    has_notebooks = (src / "aggregated_notebooks.json").exists()
    if not has_solutions and not has_notebooks:
        return "missing both aggregated_solutions.json and aggregated_notebooks.json"

    sol_dir = src / "solutions"
    nb_dir = src / "notebooks"
    for d, fname in [(sol_dir, "solution.md"), (nb_dir, "notebook.md")]:
        if not d.is_dir():
            continue
        for entry in d.iterdir():
            if entry.is_dir() and _md_has_content(entry / fname):
                return None

    return "no meaningful content in solutions or notebooks"


def build_meta(
    slug: str,
    classification: dict,
    competition: dict,
    solutions: dict,
    notebooks: dict,
    model: str,
    use_ollama: bool,
) -> dict:
    date = competition.get("dateEnabled", "")
    year = int(date[:4]) if date and len(date) >= 4 else 0

    reward = competition.get("reward", {})
    prize_usd, tier = prize_tier(reward)

    all_models = list({*solutions.get("models", []), *notebooks.get("models", [])})
    all_frameworks = list({*solutions.get("frameworks_used", []), *notebooks.get("frameworks_used", [])})
    cv_texts = list({*solutions.get("cv_strategies", []), *notebooks.get("cv_strategies", [])})
    ens_texts = list({*solutions.get("ensembling", []), *notebooks.get("ensembling", [])})

    cv_tags, ens_tags = (
        ollama.extract_tags(cv_texts, ens_texts, model) if use_ollama else ([], [])
    )

    return {
        "slug": slug,
        "title": competition.get("title", slug),
        "year": year,
        "prize_usd": prize_usd,
        "prize_tier": tier,
        "total_teams": competition.get("totalTeams", 0),
        "data_modality": classification.get("data_modality", "unknown"),
        "task_type": classification.get("task_type", "unknown"),
        "label_structure": classification.get("label_structure", "unknown"),
        "metric": classification.get("metric", "unknown"),
        "metric_normalized": normalize_metric(classification.get("metric", "")),
        "format": classification.get("format", "standard"),
        "domain": classification.get("domain", "unknown"),
        "description": classification.get("description", ""),
        "data_challenges": classification.get("data_challenges", []),
        "constraints": [c for c in classification.get("constraints", []) if c],
        "model_families": normalize_model_families(all_models),
        "framework_families": normalize_framework_families(all_frameworks),
        "notebook_purposes": sorted({*notebooks.get("common_purposes", [])}),
        "cv_strategies_normalized": cv_tags,
        "ensembling_techniques": ens_tags,
    }


def build_summary_md(
    meta: dict,
    ai_summary: str,
    solutions: dict,
    notebooks: dict,
    sol_names: list[str],
    nb_entries: list[tuple[str, str]],
) -> str:
    prize_str = f"${meta['prize_usd']:,}" if meta["prize_usd"] else "no prize"

    tag_links = " · ".join(
        f"[{key}](../../{dim}/{safe_filename(key)}.md)"
        for dim, key in [
            ("by_modality", meta["data_modality"]),
            ("by_task",     meta["task_type"]),
            ("by_metric",   meta["metric_normalized"]),
            ("by_domain",   meta["domain"]),
            ("by_year",     str(meta["year"])),
        ]
    )
    model_links = " · ".join(
        f"[{f}](../../by_model_family/{safe_filename(f)}.md)"
        for f in meta.get("model_families", [])
    )
    fw_links = " · ".join(
        f"[{f}](../../by_framework_family/{safe_filename(f)}.md)"
        for f in meta.get("framework_families", [])
    )

    lines = [
        f"# {meta['title']} ({meta['year']})",
        "",
        (
            f"**Modality:** {meta['data_modality']} · "
            f"**Task:** {meta['task_type']} · "
            f"**Metric:** {meta['metric_normalized']} · "
            f"**Domain:** {meta['domain']} · "
            f"**Prize:** {prize_str} · "
            f"**Teams:** {meta['total_teams']:,}"
        ),
        "",
        ai_summary,
        "",
        "---",
        "",
        f"**Tags:** {tag_links}",
    ]

    if model_links:
        lines.append(f"**Models:** {model_links}")
    if fw_links:
        lines.append(f"**Frameworks:** {fw_links}")

    sol_summary = solutions.get("overall_summary", "")
    nb_summary = notebooks.get("overall_summary", "")
    if sol_summary or sol_names:
        lines += ["", "## Solutions Summary ([solutions.json](solutions.json))"]
        if sol_names:
            lines += [""] + [f"- [{n}](solutions/{n}/solution.md)" for n in sol_names]
        if sol_summary:
            lines += ["", sol_summary]
    if nb_summary or nb_entries:
        lines += ["", "## Notebooks Summary ([notebooks.json](notebooks.json))"]
        if nb_entries:
            lines += [""] + [f"- [{name}](notebooks/{name}/{ipynb})" for name, ipynb in nb_entries]
        if nb_summary:
            lines += ["", nb_summary]

    return "\n".join(lines) + "\n"


def ingest_competition(
    slug: str, model: str, force: bool, use_ollama: bool
) -> tuple[str, str]:
    """Returns (status, reason) where status is 'done' | 'skipped' | 'error'."""
    src = config.SOURCE_BASE / slug
    if not src.exists():
        return "skipped", "source directory not found"

    skip_reason = _check_source(src)
    if skip_reason:
        return "skipped", skip_reason

    dst = config.WIKI_BASE / "competitions" / slug
    if dst.exists() and not force:
        return "skipped", "already ingested"

    dst.mkdir(parents=True, exist_ok=True)

    classification = _load_json(src / "competition.classification.json")
    competition = _load_json(src / "competition.json")
    solutions = _load_json(src / "aggregated_solutions.json")
    notebooks = _load_json(src / "aggregated_notebooks.json")

    meta = build_meta(slug, classification, competition, solutions, notebooks, model, use_ollama)
    (dst / "meta.json").write_text(json.dumps(meta, indent=2))

    for src_name, dst_name in [
        ("aggregated_solutions.json", "solutions.json"),
        ("aggregated_notebooks.json", "notebooks.json"),
    ]:
        if (src / src_name).exists():
            shutil.copy(src / src_name, dst / dst_name)

    ai_summary = (
        ollama.generate_summary(meta, solutions, notebooks, model)
        if use_ollama
        else (
            solutions.get("overall_summary")
            or notebooks.get("overall_summary")
            or meta.get("description", "")
        )
    )

    sol_src = src / "solutions"
    nb_src = src / "notebooks"

    (dst / "summary.md").write_text(
        build_summary_md(
            meta, ai_summary, solutions, notebooks,
            _sol_names(sol_src),
            _nb_entries(nb_src),
        )
    )

    if sol_src.is_dir():
        sol_dst = dst / "solutions"
        sol_dst.mkdir(exist_ok=True)
        for entry in sorted(sol_src.iterdir()):
            if not entry.is_dir():
                continue
            entry_dst = sol_dst / entry.name
            entry_dst.mkdir(exist_ok=True)
            for fname in ("analysis.json", "solution.md"):
                if (entry / fname).exists():
                    shutil.copy(entry / fname, entry_dst / fname)

    if nb_src.is_dir():
        nb_dst = dst / "notebooks"
        nb_dst.mkdir(exist_ok=True)
        for entry in sorted(nb_src.iterdir()):
            if not entry.is_dir():
                continue
            entry_dst = nb_dst / entry.name
            entry_dst.mkdir(exist_ok=True)
            if (entry / "analysis.json").exists():
                shutil.copy(entry / "analysis.json", entry_dst / "analysis.json")
            for ipynb in entry.glob("*.ipynb"):
                shutil.copy(ipynb, entry_dst / ipynb.name)

    return "done", ""
