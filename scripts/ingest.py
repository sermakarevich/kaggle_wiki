#!/usr/bin/env python3
"""
Ingest Kaggle competition data from aikaggler into kaggle_wiki.

Usage:
    python scripts/ingest.py --slug home-credit-default-risk
    python scripts/ingest.py --all
    python scripts/ingest.py --all --no-ollama       # fast, no AI summaries
    python scripts/ingest.py --rebuild-indexes       # rebuild markdown without re-ingesting
"""

import argparse
import json
import re
import shutil
import sys
import urllib.request
from pathlib import Path
from typing import Any

SOURCE_BASE = Path("/home/sergii/kaggle/aikaggler/data")
WIKI_BASE = Path(__file__).parent.parent / "wiki"
OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "gemma4:latest"

# ─── Normalization tables ────────────────────────────────────────────────────

METRIC_NORM: dict[str, str] = {
    "area under receiver operating characteristic curve": "auc",
    "mean columnwise area under receiver operating characteristic curve": "auc",
    "roc auc": "auc",
    "auc": "auc",
    "log loss": "logloss",
    "multiclass loss": "logloss",
    "multiclass loss (deprecated)": "logloss",
    "binary log loss": "logloss",
    "root mean squared error": "rmse",
    "mean weighted columnwise root mean squared error": "rmse",
    "mean columnwise root mean squared error": "rmse",
    "root mean squared logarithmic error": "rmsle",
    "mean absolute error": "mae",
    "mean squared error": "mse",
    "map@{k}": "map",
    "mean average precision at k": "map",
    "mean average precision": "map",
    "googlelobalap": "map",
    "categorization accuracy": "accuracy",
    "accuracy": "accuracy",
    "f-score beta (micro)": "f1",
    "f-score (micro)": "f1",
    "f-score beta (macro)": "f1",
    "f-score (macro)": "f1",
    "dice": "dice",
    "quadraticweightedkappa": "kappa",
    "custom metric": "custom",
}


def normalize_metric(raw: str) -> str:
    return METRIC_NORM.get(raw.lower().strip(), "other")


# Ordered: first matching family wins per model string
MODEL_FAMILY_RULES: list[tuple[str, list[str]]] = [
    ("transformer", [
        "transformer", "bert", "deberta", "roberta", "gpt", "t5", "xlm", "electra",
        "distilbert", "wav2vec", "vit", "swin", "deit", "clip", "whisper", "llama",
        "mistral", "gemma", "bloom", "falcon", "phi-", "qwen", "mixtral", "bart",
        "pegasus", "layoutlm", "longformer", "bigbird", "albert", "camembert",
    ]),
    ("diffusion", ["diffusion", "ddpm", "ddim", "score-based"]),
    ("cnn", [
        "resnet", "efficientnet", "densenet", "inception", "vgg", "alexnet", "mobilenet",
        "convnext", "regnet", "seresnext", "nfnet", "unet", "u-net", "yolo", "detr",
        "fasterrcnn", "maskrcnn", "retinanet", "squeezenet",
    ]),
    ("rnn", ["lstm", "gru", "bilstm", "bidirectional lstm", "seq2seq"]),
    ("tree-based", [
        "lightgbm", "lgbm", "xgboost", "xgb", "catboost", "extratrees", "extra trees",
        "random forest", "randomforest", "gradient boost", "gbm", "gbdt", "fastrgf",
    ]),
    ("classical-ml", [
        "logistic regression", "logisticregression", "ridge", "lasso",
        "linear regression", "linearregression", "svm", "svr", "knn", "naive bayes",
        "bayesianridge", "elasticnet", "bayesian",
    ]),
    ("mlp", ["mlp", "neural network", "fully connected", "feedforward", "ann"]),
]

FRAMEWORK_NORM: dict[str, str] = {
    # pytorch ecosystem
    "pytorch": "pytorch", "torch": "pytorch", "timm": "pytorch",
    "lightning": "pytorch", "pytorch lightning": "pytorch",
    "torchvision": "pytorch", "torchaudio": "pytorch", "kornia": "pytorch",
    # tensorflow / keras
    "tensorflow": "tensorflow-keras", "keras": "tensorflow-keras",
    # sklearn
    "sklearn": "sklearn", "scikit-learn": "sklearn",
    # huggingface
    "transformers": "huggingface", "huggingface": "huggingface",
    "peft": "huggingface", "accelerate": "huggingface",
    "sentence-transformers": "huggingface", "trl": "huggingface",
    "bitsandbytes": "huggingface",
    # tree libraries
    "lightgbm": "tree-libs", "xgboost": "tree-libs", "catboost": "tree-libs",
    # cv libs
    "opencv": "cv-libs", "albumentations": "cv-libs", "pillow": "cv-libs",
    "imageio": "cv-libs", "skimage": "cv-libs",
    # audio libs
    "librosa": "audio-libs", "audiomentations": "audio-libs", "soundfile": "audio-libs",
}

_SKIP_FRAMEWORKS = frozenset({
    "pandas", "numpy", "scipy", "matplotlib", "seaborn", "plotly",
    "tqdm", "kaggle", "gc", "os", "sys", "json", "pickle", "pil",
    "collections", "itertools", "functools", "pathlib",
})


def normalize_model_families(models: list[str]) -> list[str]:
    families: set[str] = set()
    for model in models:
        m = model.lower()
        matched = False
        for family, patterns in MODEL_FAMILY_RULES:
            if any(p in m for p in patterns):
                families.add(family)
                matched = True
                break
        if not matched:
            families.add("other")
    if len(families) > 1:
        families.discard("other")
    return sorted(families)


def normalize_framework_families(frameworks: list[str]) -> list[str]:
    families: set[str] = set()
    for fw in frameworks:
        key = fw.lower().strip()
        if key in _SKIP_FRAMEWORKS:
            continue
        if key in FRAMEWORK_NORM:
            families.add(FRAMEWORK_NORM[key])
        else:
            # substring fallback for things like "PyTorch Lightning"
            for known, family in FRAMEWORK_NORM.items():
                if known in key:
                    families.add(family)
                    break
    return sorted(families)


def prize_tier(reward: dict[str, Any]) -> tuple[int, str]:
    if reward.get("id") != "USD":
        return 0, "no-prize"
    qty = int(reward.get("quantity", 0))
    if qty >= 100_000:
        return qty, "100k-plus"
    if qty >= 50_000:
        return qty, "50k-100k"
    if qty >= 10_000:
        return qty, "10k-50k"
    return qty, "under-10k"


# ─── Ollama client ───────────────────────────────────────────────────────────

def ollama_chat(prompt: str, model: str, system: str = "") -> str:
    messages: list[dict] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": 0.2},
    }).encode()
    req = urllib.request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read())["message"]["content"].strip()


# ─── AI generation ───────────────────────────────────────────────────────────

_SUMMARY_SYSTEM = (
    "You are a technical wiki author. Write concise, information-dense summaries "
    "for a Kaggle competition knowledge base. No fluff, no headers, plain prose only."
)


def generate_competition_summary(meta: dict, solutions: dict, notebooks: dict, model: str) -> str:
    sol_sum = solutions.get("overall_summary", "")
    nb_sum = notebooks.get("overall_summary", "")
    prompt = (
        f"Competition: {meta['title']} ({meta['year']})\n"
        f"Task: {meta['task_type']} | Modality: {meta['data_modality']} | "
        f"Domain: {meta['domain']} | Metric: {meta['metric']}\n\n"
        f"Solutions summary: {sol_sum}\n\n"
        f"Notebooks summary: {nb_sum}\n\n"
        "Write exactly 2-3 sentences: what the competition was, what winning approaches did, "
        "and the single most important technical insight. No markdown, plain text."
    )
    return ollama_chat(prompt, model, system=_SUMMARY_SYSTEM)


_TAG_SYSTEM = (
    "You extract structured tags from free-text descriptions. "
    "Respond ONLY with a valid JSON object, no explanation, no markdown."
)

_CV_TAGS = [
    "stratified-kfold", "group-kfold", "time-based", "loo",
    "adversarial-validation", "hold-out", "kfold",
]
_ENSEMBLE_TAGS = [
    "stacking", "blending", "weighted-average", "tta",
    "pseudo-labeling", "bagging",
]


def extract_strategy_tags(
    cv_texts: list[str], ensemble_texts: list[str], model: str
) -> tuple[list[str], list[str]]:
    if not cv_texts and not ensemble_texts:
        return [], []
    prompt = (
        f"CV strategy descriptions: {json.dumps(cv_texts[:6])}\n"
        f"Ensembling descriptions: {json.dumps(ensemble_texts[:6])}\n\n"
        f"Valid CV tags: {_CV_TAGS}\n"
        f"Valid ensemble tags: {_ENSEMBLE_TAGS}\n\n"
        'Return JSON exactly: {"cv": [...], "ensembling": [...]}'
    )
    try:
        raw = ollama_chat(prompt, model, system=_TAG_SYSTEM)
        match = re.search(r'\{[^{}]*\}', raw, re.DOTALL)
        if match:
            parsed = json.loads(match.group())
            cv = [t for t in parsed.get("cv", []) if t in _CV_TAGS]
            ens = [t for t in parsed.get("ensembling", []) if t in _ENSEMBLE_TAGS]
            return cv, ens
    except Exception:
        pass
    return [], []


# ─── Summary page builder ────────────────────────────────────────────────────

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
        f"[{key}](../../{dim}/{_safe(key)}.md)"
        for dim, key in [
            ("by_modality",  meta["data_modality"]),
            ("by_task",      meta["task_type"]),
            ("by_metric",    meta["metric_normalized"]),
            ("by_domain",    meta["domain"]),
            ("by_year",      str(meta["year"])),
        ]
    )
    model_links = " · ".join(
        f"[{f}](../../by_model_family/{_safe(f)}.md)"
        for f in meta.get("model_families", [])
    )
    fw_links = " · ".join(
        f"[{f}](../../by_framework_family/{_safe(f)}.md)"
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


# ─── Meta builder ────────────────────────────────────────────────────────────

def _load_json(path: Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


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

    if use_ollama:
        cv_tags, ens_tags = extract_strategy_tags(cv_texts, ens_texts, model)
    else:
        cv_tags, ens_tags = [], []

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


# ─── Ingestor ────────────────────────────────────────────────────────────────

def _md_has_content(path: Path, min_chars: int = 100) -> bool:
    """True if the file has at least min_chars of non-metadata body text."""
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
    return body_chars >= min_chars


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
    has_content = any(
        _md_has_content(entry / fname)
        for d, fname in [(sol_dir, "solution.md"), (nb_dir, "notebook.md")]
        if d.is_dir()
        for entry in d.iterdir()
        if entry.is_dir()
    )
    if not has_content:
        return "no meaningful content in solutions or notebooks"

    return None


def ingest_competition(slug: str, model: str, force: bool, use_ollama: bool) -> str:
    """Return 'done', 'skip:ingested', or 'skip:not-ready:<reason>'."""
    src = SOURCE_BASE / slug
    if not src.exists():
        return "skip:not-ready:source directory not found"

    skip_reason = _check_source(src)
    if skip_reason:
        return f"skip:not-ready:{skip_reason}"

    dst = WIKI_BASE / "competitions" / slug
    if dst.exists() and not force:
        return "skip:ingested"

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

    if use_ollama:
        ai_summary = generate_competition_summary(meta, solutions, notebooks, model)
    else:
        ai_summary = (
            solutions.get("overall_summary")
            or notebooks.get("overall_summary")
            or meta.get("description", "")
        )

    sol_src = src / "solutions"
    nb_src = src / "notebooks"

    sol_names = sorted(
        e.name for e in sol_src.iterdir()
        if e.is_dir() and _md_has_content(e / "solution.md")
    ) if sol_src.is_dir() else []

    def _nb_ipynb(entry: Path) -> str | None:
        hits = list(entry.glob("*.ipynb"))
        return hits[0].name if hits else None

    nb_entries: list[tuple[str, str]] = sorted(
        (e.name, ipynb)
        for e in nb_src.iterdir()
        if e.is_dir() and _md_has_content(e / "notebook.md") and (ipynb := _nb_ipynb(e))
    ) if nb_src.is_dir() else []

    (dst / "summary.md").write_text(
        build_summary_md(meta, ai_summary, solutions, notebooks, sol_names, nb_entries)
    )

    # Copy individual solutions: analysis.json + solution.md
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

    # Copy individual notebooks: *.ipynb + analysis.json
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

    return "done"


# ─── Index builder ───────────────────────────────────────────────────────────

# (output_dir, meta_field, is_list_field)
INDEX_DIMS: list[tuple[str, str, bool]] = [
    ("by_modality",         "data_modality",            False),
    ("by_task",             "task_type",                False),
    ("by_metric",           "metric_normalized",        False),
    ("by_domain",           "domain",                   False),
    ("by_year",             "year",                     False),

    ("by_model_family",     "model_families",           True),
    ("by_framework_family", "framework_families",       True),
    ("by_notebook_purpose", "notebook_purposes",        True),
    ("by_ensembling",       "ensembling_techniques",    True),
]


def _safe(value: Any) -> str:
    return re.sub(r'[^\w\-]', '_', str(value))


def _build_dim_index(dim_dir: str, groups: dict[Any, list[dict]]) -> None:
    idx_dir = WIKI_BASE / dim_dir
    idx_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# {dim_dir}",
        "",
        "| Tag | Competitions |",
        "|---|---|",
    ]
    for key, comps in sorted(groups.items(), key=lambda x: (-len(x[1]), str(x[0]))):
        lines.append(f"| [{key}]({_safe(key)}.md) | {len(comps)} |")
    (idx_dir / "index.md").write_text("\n".join(lines) + "\n")


def _build_index_page(dim_dir: str, key: Any, competitions: list[dict]) -> None:
    idx_dir = WIKI_BASE / dim_dir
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

    (idx_dir / f"{_safe(key)}.md").write_text("\n".join(lines) + "\n")


def _build_root_index(metas: list[dict]) -> None:
    total = len(metas)
    by_modality: dict[str, int] = {}
    by_task: dict[str, int] = {}
    for m in metas:
        mod = m.get("data_modality", "unknown")
        tsk = m.get("task_type", "unknown")
        by_modality[mod] = by_modality.get(mod, 0) + 1
        by_task[tsk] = by_task.get(tsk, 0) + 1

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

    (WIKI_BASE / "index.md").write_text("\n".join(lines) + "\n")


def rebuild_indexes() -> None:
    comps_dir = WIKI_BASE / "competitions"
    if not comps_dir.exists():
        print("No competitions ingested yet.", file=sys.stderr)
        return

    metas = []
    for comp_dir in sorted(comps_dir.iterdir()):
        meta_file = comp_dir / "meta.json"
        if meta_file.exists():
            metas.append(json.loads(meta_file.read_text()))

    print(f"Building indexes for {len(metas)} competitions...")
    for dim_dir, field, is_list in INDEX_DIMS:
        groups: dict[Any, list[dict]] = {}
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


# ─── CLI ─────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ingest Kaggle competitions into kaggle_wiki",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--slug", metavar="SLUG", help="Ingest a single competition")
    group.add_argument("--all", action="store_true", help="Ingest all competitions")
    group.add_argument("--rebuild-indexes", action="store_true", help="Rebuild index pages from existing meta.json files")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Ollama model (default: {DEFAULT_MODEL})")
    parser.add_argument("--no-ollama", action="store_true", help="Skip AI generation — use raw JSON summaries")
    parser.add_argument("--force", action="store_true", help="Re-ingest already-processed competitions")
    args = parser.parse_args()

    use_ollama = not args.no_ollama

    if args.rebuild_indexes:
        rebuild_indexes()
        return

    slugs: list[str]
    if args.slug:
        slugs = [args.slug]
    else:
        slugs = sorted(d.name for d in SOURCE_BASE.iterdir() if d.is_dir())

    total = len(slugs)
    counts = {"done": 0, "skip:ingested": 0, "skip:not-ready": 0, "error": 0}
    mode = "ollama" if use_ollama else "no-ollama"

    for i, slug in enumerate(slugs, 1):
        print(f"[{i}/{total}] {slug} ({mode})", end=" ... ", flush=True)
        try:
            status = ingest_competition(slug, args.model, force=args.force, use_ollama=use_ollama)
            if status == "done":
                print("done")
                counts["done"] += 1
            elif status == "skip:ingested":
                print("skip (already ingested)")
                counts["skip:ingested"] += 1
            else:
                reason = status.removeprefix("skip:not-ready:")
                print(f"skip (not ready: {reason})")
                counts["skip:not-ready"] += 1
        except Exception as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            counts["error"] += 1

    print(
        f"\nDone: {counts['done']}  |  "
        f"Already ingested: {counts['skip:ingested']}  |  "
        f"Not ready: {counts['skip:not-ready']}  |  "
        f"Errors: {counts['error']}"
    )
    if counts["done"] > 0:
        rebuild_indexes()


if __name__ == "__main__":
    main()
