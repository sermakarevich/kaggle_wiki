# Feedback Prize - Predicting Effective Arguments (2022)

**Modality:** text · **Task:** classification · **Metric:** logloss · **Domain:** education_nlp · **Prize:** $55,000 · **Teams:** 1,557

The competition required predicting the discourse-level effectiveness of student essays using text classification. Top solutions centered on DeBERTa variants, integrating iterative pseudo-labeling from external data, and employing complex multi-stage stacking rather than simple ensembling. Success was critically dependent on aligning prediction distributions with target means and optimizing the entire inference pipeline for robust performance.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [education_nlp](../../by_domain/education_nlp.md) · [2022](../../by_year/2022.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)

The Feedback Prize Effectiveness competition required predicting discourse-level effectiveness in student essays, pushing top solutions toward advanced NLP techniques like span classification, custom tokenization, and synthetic data generation. Winning approaches consistently leveraged DeBERTa variants as foundational backbones, heavily integrated iterative pseudo-labeling from external data, and relied on multi-stage stacking or optimized weight blending rather than simple model averaging. Success hinged on aligning prediction distributions with target means, employing robust regularization (AWP, mask augmentation), and optimizing inference pipelines for efficiency.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vad13irt-optimization-approaches-for-transformers](notebooks/votes_01_vad13irt-optimization-approaches-for-transformers/optimization-approaches-for-transformers.ipynb)
- [votes_02_tanlikesmath-feedback-prize-effectiveness-eda-deberta-baseline](notebooks/votes_02_tanlikesmath-feedback-prize-effectiveness-eda-deberta-baseline/feedback-prize-effectiveness-eda-deberta-baseline.ipynb)
- [votes_03_brandonhu0215-feedback-deberta-large-lb0-619](notebooks/votes_03_brandonhu0215-feedback-deberta-large-lb0-619/feedback-deberta-large-lb0-619.ipynb)
- [votes_04_thedevastator-huge-ensemble](notebooks/votes_04_thedevastator-huge-ensemble/huge-ensemble.ipynb)
- [votes_05_abhishek-tez-for-feedback-v2-0](notebooks/votes_05_abhishek-tez-for-feedback-v2-0/tez-for-feedback-v2-0.ipynb)
- [votes_06_lextoumbourou-feedback-prize-the-complete-overview](notebooks/votes_06_lextoumbourou-feedback-prize-the-complete-overview/feedback-prize-the-complete-overview.ipynb)
- [votes_07_debarshichanda-pytorch-feedback-deberta-v3-baseline](notebooks/votes_07_debarshichanda-pytorch-feedback-deberta-v3-baseline/pytorch-feedback-deberta-v3-baseline.ipynb)
- [votes_08_sapeksh-ensemble-deberta-roberta-lgbm](notebooks/votes_08_sapeksh-ensemble-deberta-roberta-lgbm/ensemble-deberta-roberta-lgbm.ipynb)
- [votes_09_philippsinger-team-hydrogen-efficiency-prize-1st-place](notebooks/votes_09_philippsinger-team-hydrogen-efficiency-prize-1st-place/team-hydrogen-efficiency-prize-1st-place.ipynb)
- [votes_10_nbroad-token-classification-approach-fpe](notebooks/votes_10_nbroad-token-classification-approach-fpe/token-classification-approach-fpe.ipynb)

The community's top-voted notebooks for the Feedback Prize Effectiveness competition focus on robust baselines, exploratory data analysis, and advanced inference pipelines tailored to hierarchical student essay data. They heavily leverage DeBERTa-v3 and RoBERTa architectures, often combined with traditional ML models like LightGBM, while emphasizing custom tokenization, leakage-preventing cross-validation, and multi-model ensembling to optimize log-loss.
