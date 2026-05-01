# CommonLit Readability Prize (2021)

**Modality:** text · **Task:** regression · **Metric:** rmse · **Domain:** education_nlp · **Prize:** $60,000 · **Teams:** 3,633

The CommonLit Readability Prize required predicting text readability scores from a small, noisy dataset. Winning approaches heavily relied on strategic data augmentation, pseudo-labeling external corpora, and robust linear ensembling rather than complex architectural changes. The most critical technical insight was that stabilizing transformer training and optimizing ensemble weights provided greater performance gains than hyperparameter tuning alone.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [education_nlp](../../by_domain/education_nlp.md) · [2021](../../by_year/2021.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_40](solutions/rank_40/solution.md)
- [rank_xx_246817](solutions/rank_xx_246817/solution.md)
- [rank_xx_252461](solutions/rank_xx_252461/solution.md)
- [rank_xx_257446](solutions/rank_xx_257446/solution.md)

This competition focused on predicting text readability scores from a small, noisy dataset, where winning approaches heavily relied on strategic data augmentation, pseudo-labeling of external corpora, and robust linear ensembling rather than complex architectural changes. Top solutions demonstrated that stabilizing transformer training, carefully managing cross-validation leakage, and optimizing ensemble weights often yielded greater gains than hyperparameter tuning alone. Ultimately, success hinged on balancing model diversity, leveraging external text data effectively, and prioritizing training stability over volatile validation metrics.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_rhtsingh-utilizing-transformer-representations-efficiently](notebooks/votes_01_rhtsingh-utilizing-transformer-representations-efficiently/utilizing-transformer-representations-efficiently.ipynb)
- [votes_02_andretugan-commonlit-two-models](notebooks/votes_02_andretugan-commonlit-two-models/commonlit-two-models.ipynb)
- [votes_03_ruchi798-commonlit-readability-prize-eda-baseline](notebooks/votes_03_ruchi798-commonlit-readability-prize-eda-baseline/commonlit-readability-prize-eda-baseline.ipynb)
- [votes_04_rhtsingh-commonlit-readability-prize-roberta-torch-itpt](notebooks/votes_04_rhtsingh-commonlit-readability-prize-roberta-torch-itpt/commonlit-readability-prize-roberta-torch-itpt.ipynb)
- [votes_05_rhtsingh-commonlit-readability-prize-roberta-torch-infer-3](notebooks/votes_05_rhtsingh-commonlit-readability-prize-roberta-torch-infer-3/commonlit-readability-prize-roberta-torch-infer-3.ipynb)
- [votes_06_rhtsingh-commonlit-readability-prize-roberta-torch-fit](notebooks/votes_06_rhtsingh-commonlit-readability-prize-roberta-torch-fit/commonlit-readability-prize-roberta-torch-fit.ipynb)
- [votes_07_andretugan-pre-trained-roberta-solution-in-pytorch](notebooks/votes_07_andretugan-pre-trained-roberta-solution-in-pytorch/pre-trained-roberta-solution-in-pytorch.ipynb)
- [votes_08_rhtsingh-commonlit-readability-prize-roberta-torch-infer](notebooks/votes_08_rhtsingh-commonlit-readability-prize-roberta-torch-infer/commonlit-readability-prize-roberta-torch-infer.ipynb)
- [votes_09_maunish-clrp-roberta-svm](notebooks/votes_09_maunish-clrp-roberta-svm/clrp-roberta-svm.ipynb)
- [votes_10_mdfahimreshm-bert-in-depth-understanding](notebooks/votes_10_mdfahimreshm-bert-in-depth-understanding/bert-in-depth-understanding.ipynb)

The community's top-voted notebooks primarily focus on leveraging pre-trained Transformer architectures (especially RoBERTa and BERT) for text regression, ranging from comprehensive educational tutorials on model mechanics to practical pipelines for feature engineering, fine-tuning, and inference. Contributors emphasize advanced stabilization techniques like differential layer-wise learning rates, multi-sample dropout, and within-task pre-training, alongside robust ensembling strategies to maximize leaderboard performance. The analyses collectively highlight the trade-offs between traditional linguistic feature extraction, fixed embedding baselines, and end-to-end transformer fine-tuning.
