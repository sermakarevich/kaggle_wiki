# Text Normalization Challenge - English Language (2017)

**Modality:** text · **Task:** classification · **Metric:** accuracy · **Domain:** text_normalization · **Prize:** $25,000 · **Teams:** 260

This competition required classifying and standardizing ambiguous English tokens into canonical forms, utilizing a text normalization task. Winning solutions employed hybrid pipelines combining rule-based regex and statistical scoring with advanced models like LightGBM and sequence-to-sequence networks. The critical insight was the necessity of context-aware modeling and targeted ensembling to manage severe class imbalance and token ambiguity at a granular level.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [accuracy](../../by_metric/accuracy.md) · [text_normalization](../../by_domain/text_normalization.md) · [2017](../../by_year/2017.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_04](solutions/rank_04/solution.md)
- [rank_19](solutions/rank_19/solution.md)
- [rank_21](solutions/rank_21/solution.md)
- [rank_54](solutions/rank_54/solution.md)

This competition focused on English text normalization, requiring models to accurately classify and transform ambiguous tokens into standardized formats. Winning approaches predominantly adopted hybrid pipelines that combined rule-based regex and statistical confidence scoring with lightweight gradient boosting (LightGBM, XGBoost) and sequence-to-sequence neural networks (LSTM/BLSTM). Success hinged on granular class reclassification, sub-token splitting, context-aware modeling, and targeted ensembling to manage severe class imbalance and token ambiguity.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_alphasis-xgboost-with-context-label-data-acc-99-637](notebooks/votes_01_alphasis-xgboost-with-context-label-data-acc-99-637/xgboost-with-context-label-data-acc-99-637.ipynb)
- [votes_03_neerjad-class-wise-regex-functions-l-b-0-995](notebooks/votes_03_neerjad-class-wise-regex-functions-l-b-0-995/class-wise-regex-functions-l-b-0-995.ipynb)
- [votes_04_arthurtok-zoomable-circle-packing-via-d3-js-in-ipython](notebooks/votes_04_arthurtok-zoomable-circle-packing-via-d3-js-in-ipython/zoomable-circle-packing-via-d3-js-in-ipython.ipynb)
- [votes_07_allunia-eda-en-text-normalization](notebooks/votes_07_allunia-eda-en-text-normalization/eda-en-text-normalization.ipynb)
- [votes_08_alvira12-class-wise-processing-lb-0-992-new-dataset](notebooks/votes_08_alvira12-class-wise-processing-lb-0-992-new-dataset/class-wise-processing-lb-0-992-new-dataset.ipynb)
- [votes_09_srisanthoshhari-xgboost-and-class-wise-regex-lb-0-9915](notebooks/votes_09_srisanthoshhari-xgboost-and-class-wise-regex-lb-0-9915/xgboost-and-class-wise-regex-lb-0-9915.ipynb)
- [votes_10_bsivavenu-basics-of-text-normalization-for-beginners](notebooks/votes_10_bsivavenu-basics-of-text-normalization-for-beginners/basics-of-text-normalization-for-beginners.ipynb)

The community's top notebooks span exploratory data analysis of token-level text structures, rule-based frequency baselines, and hybrid machine learning pipelines. Key strategies include engineering fixed-length context windows for XGBoost, leveraging class-specific regex normalization with libraries like `num2words` and `inflect`, and establishing strong statistical baselines via manual CSV parsing and lookup tables.
