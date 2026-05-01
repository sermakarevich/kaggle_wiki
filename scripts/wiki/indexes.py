import json
import sys
from collections import Counter
from pathlib import Path

from . import config
from .normalize import safe_filename

# (output_dir, meta_field, is_list_field)
INDEX_DIMS: list[tuple[str, str, bool]] = [
    ("by_modality",         "data_modality",         False),
    ("by_task",             "task_type",              False),
    ("by_metric",           "metric_normalized",      False),
    ("by_domain",           "domain",                 False),
    ("by_year",             "year",                   False),
    ("by_model_family",     "model_families",         True),
    ("by_framework_family", "framework_families",     True),
    ("by_notebook_purpose", "notebook_purposes",      True),
    ("by_ensembling",       "ensembling_techniques",  True),
]


def _build_dim_index(dim_dir: str, groups: dict) -> None:
    idx_dir = config.WIKI_BASE / dim_dir
    idx_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# {dim_dir}",
        "",
        "| Tag | Competitions |",
        "|---|---|",
    ]
    for key, comps in sorted(groups.items(), key=lambda x: (-len(x[1]), str(x[0]))):
        lines.append(f"| [{key}]({safe_filename(key)}.md) | {len(comps)} |")
    (idx_dir / "index.md").write_text("\n".join(lines) + "\n")


def _build_index_page(dim_dir: str, key, competitions: list[dict]) -> None:
    idx_dir = config.WIKI_BASE / dim_dir
    idx_dir.mkdir(parents=True, exist_ok=True)

    comps = sorted(competitions, key=lambda c: (-c.get("year", 0), -c.get("total_teams", 0)))

    lines = [
        f"# {key} ({len(comps)} competitions)",
        "",
        "| Competition | Year | Modality | Task | Metric | Domain | Prize |",
        "|---|---|---|---|---|---|---|",
    ]
    for c in comps:
        title = c.get("title", c["slug"])
        link = f"[{title}](../competitions/{c['slug']}/summary.md)"
        lines.append(
            f"| {link} | {c.get('year', '?')} | {c.get('data_modality', '-')} | "
            f"{c.get('task_type', '-')} | {c.get('metric_normalized', '-')} | "
            f"{c.get('domain', '-')} | {c.get('prize_tier', '-')} |"
        )

    (idx_dir / f"{safe_filename(key)}.md").write_text("\n".join(lines) + "\n")


def _build_root_index(metas: list[dict]) -> None:
    total = len(metas)
    by_modality = Counter(m.get("data_modality", "unknown") for m in metas)
    by_task = Counter(m.get("task_type", "unknown") for m in metas)

    mod_links = " · ".join(
        f"[{k}](by_modality/{k}.md) ({v})" for k, v in sorted(by_modality.items())
    )
    task_links = " · ".join(
        f"[{k}](by_task/{k}.md) ({v})" for k, v in sorted(by_task.items())
    )

    lines = [
        "# Kaggle Wiki",
        "",
        f"Knowledge base of **{total}** Kaggle competitions.",
        "",
        "## Browse",
        "",
        f"**Modality:** {mod_links}",
        f"**Task:** {task_links}",
        "",
        "| Index | Values |",
        "|---|---|",
        "| [by_modality/](by_modality/index.md) | audio · image · tabular · text · time_series · ... |",
        "| [by_task/](by_task/index.md) | classification · regression · detection · segmentation · ... |",
        "| [by_metric/](by_metric/index.md) | auc · rmse · logloss · map · dice · kappa · ... |",
        "| [by_domain/](by_domain/index.md) | banking · medical_imaging · nlp · ... |",
        "| [by_model_family/](by_model_family/index.md) | tree-based · cnn · transformer · rnn · mlp · diffusion |",
        "| [by_framework_family/](by_framework_family/index.md) | pytorch · tensorflow-keras · huggingface · sklearn · tree-libs |",
        "| [by_notebook_purpose/](by_notebook_purpose/index.md) | baseline · eda · tutorial · ensemble · feature_engineering |",
        "| [by_ensembling/](by_ensembling/index.md) | stacking · blending · pseudo-labeling · tta · weighted-average |",
        "| [by_year/](by_year/index.md) | 2011 → 2026 |",
        "",
        "## All competitions",
        "",
        "| Competition | Year | Modality | Task | Domain | Prize |",
        "|---|---|---|---|---|---|",
    ]
    for m in sorted(metas, key=lambda x: (-x.get("year", 0), -x.get("total_teams", 0))):
        title = m.get("title", m["slug"])
        link = f"[{title}](competitions/{m['slug']}/summary.md)"
        lines.append(
            f"| {link} | {m.get('year', '?')} | {m.get('data_modality', '-')} | "
            f"{m.get('task_type', '-')} | {m.get('domain', '-')} | {m.get('prize_tier', '-')} |"
        )

    (config.WIKI_BASE / "index.md").write_text("\n".join(lines) + "\n")


def rebuild_indexes() -> None:
    comps_dir = config.WIKI_BASE / "competitions"
    if not comps_dir.exists():
        print("No competitions ingested yet.", file=sys.stderr)
        return

    metas = [
        json.loads(meta_file.read_text())
        for comp_dir in sorted(comps_dir.iterdir())
        if (meta_file := comp_dir / "meta.json").exists()
    ]

    print(f"Building indexes for {len(metas)} competitions...")
    for dim_dir, field, is_list in INDEX_DIMS:
        groups: dict = {}
        for m in metas:
            values = m.get(field)
            if is_list:
                for v in (values or []):
                    groups.setdefault(v, []).append(m)
            else:
                v = values if values is not None else "unknown"
                groups.setdefault(v, []).append(m)
        for key, comps in sorted(groups.items(), key=lambda x: str(x[0])):
            _build_index_page(dim_dir, key, comps)
        _build_dim_index(dim_dir, groups)
        print(f"  {dim_dir}: {len(groups)} pages")

    _build_root_index(metas)
    print(f"  index.md: {len(metas)} competitions")
