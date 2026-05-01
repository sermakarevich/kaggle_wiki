# Feedback Prize - English Language Learning (2022)

**Modality:** text · **Task:** regression · **Metric:** rmse · **Domain:** education · **Prize:** $55,000 · **Teams:** 2,654

The competition involved multi-target text regression, requiring the prediction of various educational features from textual data. Winning solutions leveraged large ensembles of transformer models, specifically DeBERTa and RoBERTa variants, augmented by pseudo-labeling and back-translation. The most critical technical insight was the necessity of robust ensemble optimization and meticulous cross-validation to stabilize performance and mitigate metric variance.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [education](../../by_domain/education.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)

This competition focused on predicting educational text features using transformer-based language models and regression techniques. Winning approaches consistently leveraged large ensembles of DeBERTa and RoBERTa variants, augmented with extensive pseudo-labeling from historical data and back-translation. Success hinged on careful ensemble optimization (often using hill-climbing or Nelder-Mead), target-specific weight tuning, and robust cross-validation strategies to mitigate metric shakiness and overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_yasufuminakama-fb3-deberta-v3-base-baseline-train](notebooks/votes_01_yasufuminakama-fb3-deberta-v3-base-baseline-train/fb3-deberta-v3-base-baseline-train.ipynb)
- [votes_02_rhtsingh-utilizing-transformer-representations-efficiently](notebooks/votes_02_rhtsingh-utilizing-transformer-representations-efficiently/utilizing-transformer-representations-efficiently.ipynb)
- [votes_03_yasufuminakama-fb3-deberta-v3-base-baseline-inference](notebooks/votes_03_yasufuminakama-fb3-deberta-v3-base-baseline-inference/fb3-deberta-v3-base-baseline-inference.ipynb)
- [votes_04_kojimar-fb3-deberta-family-inference-9-28-updated](notebooks/votes_04_kojimar-fb3-deberta-family-inference-9-28-updated/fb3-deberta-family-inference-9-28-updated.ipynb)
- [votes_05_cdeotte-rapids-svr-cv-0-450-lb-0-44x](notebooks/votes_05_cdeotte-rapids-svr-cv-0-450-lb-0-44x/rapids-svr-cv-0-450-lb-0-44x.ipynb)
- [votes_06_vad13irt-optimization-approaches-for-transformers](notebooks/votes_06_vad13irt-optimization-approaches-for-transformers/optimization-approaches-for-transformers.ipynb)
- [votes_07_vslaykovsky-lb-0-43-ensemble-of-top-solutions](notebooks/votes_07_vslaykovsky-lb-0-43-ensemble-of-top-solutions/lb-0-43-ensemble-of-top-solutions.ipynb)
- [votes_08_electro-deberta-layerwiselr-lastlayerreinit-tensorflow](notebooks/votes_08_electro-deberta-layerwiselr-lastlayerreinit-tensorflow/deberta-layerwiselr-lastlayerreinit-tensorflow.ipynb)
- [votes_09_kojimar-fb3-single-pytorch-model-inference](notebooks/votes_09_kojimar-fb3-single-pytorch-model-inference/fb3-single-pytorch-model-inference.ipynb)
- [votes_10_jingwora1-fb3-deberta-family-inference-weight-tune](notebooks/votes_10_jingwora1-fb3-deberta-family-inference-weight-tune/fb3-deberta-family-inference-weight-tune.ipynb)

The community's top-voted notebooks primarily focus on efficient transformer-based baselines and inference pipelines for multi-target text regression, with a heavy emphasis on DeBERTa and RoBERTa architectures. They emphasize computational optimizations like dynamic padding, gradient checkpointing, mixed precision, and GPU-accelerated solvers to maximize throughput and minimize memory overhead. Additionally, several notebooks provide practical tutorials on advanced pooling strategies, layer-wise learning rate scheduling, and straightforward ensembling techniques to stabilize leaderboard performance.
