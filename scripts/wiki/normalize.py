import re
from typing import Any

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

# Ordered: first matching family wins per model string
MODEL_FAMILY_RULES: list[tuple[str, list[str]]] = [
    ("transformer", [
        "transformer", "bert", "deberta", "roberta", "gpt", "t5-", "-t5", "mt5", "xlm", "electra",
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
    "pytorch": "pytorch", "torch": "pytorch", "timm": "pytorch",
    "lightning": "pytorch", "pytorch lightning": "pytorch",
    "torchvision": "pytorch", "torchaudio": "pytorch", "kornia": "pytorch",
    "tensorflow": "tensorflow-keras", "keras": "tensorflow-keras",
    "sklearn": "sklearn", "scikit-learn": "sklearn",
    "transformers": "huggingface", "huggingface": "huggingface",
    "peft": "huggingface", "accelerate": "huggingface",
    "sentence-transformers": "huggingface", "trl": "huggingface",
    "bitsandbytes": "huggingface",
    "lightgbm": "tree-libs", "xgboost": "tree-libs", "catboost": "tree-libs",
    "opencv": "cv-libs", "albumentations": "cv-libs", "pillow": "cv-libs",
    "imageio": "cv-libs", "skimage": "cv-libs",
    "librosa": "audio-libs", "audiomentations": "audio-libs", "soundfile": "audio-libs",
}

_SKIP_FRAMEWORKS = frozenset({
    "pandas", "numpy", "scipy", "matplotlib", "seaborn", "plotly",
    "tqdm", "kaggle", "gc", "os", "sys", "json", "pickle", "pil",
    "collections", "itertools", "functools", "pathlib",
})


def safe_filename(value: Any) -> str:
    return re.sub(r'[^\w\-]', '_', str(value))


def normalize_metric(raw: str) -> str:
    return METRIC_NORM.get(raw.lower().strip(), "other")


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
            for known, family in FRAMEWORK_NORM.items():
                if known in key:
                    families.add(family)
                    break
    return sorted(families)


def prize_tier(reward: dict) -> tuple[int, str]:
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
