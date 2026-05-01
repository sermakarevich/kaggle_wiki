# Learning Agency Lab - Automated Essay Scoring 2.0 (2024)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** education_nlp · **Prize:** $50,000 · **Teams:** 2,706

The competition involved predicting persuasive essay scores, complicated by significant distribution shift between historical training data and unseen test examples. Winning approaches universally adopted a two-stage pre-training and fine-tuning pipeline to align models with the target distribution. The most critical insight was that prioritizing robust cross-validation and careful threshold optimization proved more reliable than complex ensemble weighting or direct leaderboard chasing.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [education_nlp](../../by_domain/education_nlp.md) · [2024](../../by_year/2024.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)

This competition focused on predicting persuasive essay scores, where a significant distribution shift between historical training corpora and unseen test data complicated direct model fitting. Winning approaches universally adopted a two-stage pre-training and fine-tuning pipeline to align with the target distribution, coupled with rigorous threshold optimization to maximize the QWK metric. Ultimately, simple averaging ensembles and prioritizing cross-validation over the public leaderboard proved more reliable than complex weighting or direct leaderboard chasing.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_batprem-aes2-modeling-with-fb-scoring](notebooks/votes_01_batprem-aes2-modeling-with-fb-scoring/aes2-modeling-with-fb-scoring.ipynb)
- [votes_02_cdeotte-deberta-v3-small-starter-cv-0-820-lb-0-800](notebooks/votes_02_cdeotte-deberta-v3-small-starter-cv-0-820-lb-0-800/deberta-v3-small-starter-cv-0-820-lb-0-800.ipynb)
- [votes_03_awsaf49-aes-2-0-kerasnlp-starter](notebooks/votes_03_awsaf49-aes-2-0-kerasnlp-starter/aes-2-0-kerasnlp-starter.ipynb)
- [votes_04_batprem-aes2-tuning-ensemble](notebooks/votes_04_batprem-aes2-tuning-ensemble/aes2-tuning-ensemble.ipynb)
- [votes_05_yongsukprasertsuk-0-818-deberta-v3-large-lgbm-baseline](notebooks/votes_05_yongsukprasertsuk-0-818-deberta-v3-large-lgbm-baseline/0-818-deberta-v3-large-lgbm-baseline.ipynb)
- [votes_06_hideyukizushi-aes2-deberta-lgbm-countvectorizer-lb-819](notebooks/votes_06_hideyukizushi-aes2-deberta-lgbm-countvectorizer-lb-819/aes2-deberta-lgbm-countvectorizer-lb-819.ipynb)
- [votes_07_batprem-aes2-xgboost-lightboost-share-the-same-loss](notebooks/votes_07_batprem-aes2-xgboost-lightboost-share-the-same-loss/aes2-xgboost-lightboost-share-the-same-loss.ipynb)
- [votes_08_cdeotte-rapids-svr-starter-cv-0-830-lb-0-804](notebooks/votes_08_cdeotte-rapids-svr-starter-cv-0-830-lb-0-804/rapids-svr-starter-cv-0-830-lb-0-804.ipynb)
- [votes_09_batprem-aes2-add-thresholds](notebooks/votes_09_batprem-aes2-add-thresholds/aes2-add-thresholds.ipynb)
- [votes_10_ye11725-tfidf-lgbm-baseline-cv-0-799-lb-0-799](notebooks/votes_10_ye11725-tfidf-lgbm-baseline-cv-0-799-lb-0-799/tfidf-lgbm-baseline-cv-0-799-lb-0-799.ipynb)

The community's top-voted notebooks primarily establish strong baselines for the Automated Essay Scoring 2 competition by focusing on ordinal regression techniques and custom evaluation metrics. They extensively explore hybrid pipelines that combine transformer-based text embeddings (particularly DeBERTa-v3) with hand-crafted linguistic features and gradient boosting models like LightGBM and XGBoost. Key themes include direct optimization of the quadratic weighted kappa metric, strategic threshold tuning, and efficient GPU-accelerated training workflows.
