import json
import re
import urllib.request

from . import config

_SUMMARY_SYSTEM = (
    "You are a technical wiki author. Write concise, information-dense summaries "
    "for a Kaggle competition knowledge base. No fluff, no headers, plain prose only."
)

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


def ollama_chat(prompt: str, model: str, system: str = "") -> str:
    messages: list[dict] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": config.OLLAMA_TEMPERATURE},
    }).encode()
    req = urllib.request.Request(
        config.OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=config.OLLAMA_TIMEOUT) as resp:
        return json.loads(resp.read())["message"]["content"].strip()


def generate_summary(meta: dict, solutions: dict, notebooks: dict, model: str) -> str:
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


def extract_tags(
    cv_texts: list[str], ens_texts: list[str], model: str
) -> tuple[list[str], list[str]]:
    if not cv_texts and not ens_texts:
        return [], []
    prompt = (
        f"CV strategy descriptions: {json.dumps(cv_texts[:6])}\n"
        f"Ensembling descriptions: {json.dumps(ens_texts[:6])}\n\n"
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
