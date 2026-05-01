# Open Problems - Multimodal Single-Cell Integration (2022)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** genomics · **Prize:** $25,000 · **Teams:** 1,220

This competition required integrating multi-omics single-cell data and extrapolating time-series trends using regression. Winning solutions emphasized modality-specific preprocessing, robust ensembling, and targeted feature engineering rather than complex model architectures. The most critical technical insight was the necessity of rigorous, group-aware cross-validation and aggressive feature subsampling to mitigate extreme sparsity and data leakage.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [genomics](../../by_domain/genomics.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_xx_348792](solutions/rank_xx_348792/solution.md)
- [rank_xx_366395](solutions/rank_xx_366395/solution.md)

This competition focused on single-cell multi-omics integration and time-series extrapolation, where winning approaches prioritized modality-specific preprocessing, time-aware validation, and dimensionality reduction over complex model architectures. Top solutions consistently leveraged diverse ensembling strategies, rigorous cross-validation schemes to combat data drift, and targeted feature engineering to extract biologically relevant signals from sparse, high-dimensional data.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_pourchot-all-in-one-citeseq-multiome-with-keras](notebooks/votes_01_pourchot-all-in-one-citeseq-multiome-with-keras/all-in-one-citeseq-multiome-with-keras.ipynb)
- [votes_02_ambrosm-msci-citeseq-quickstart](notebooks/votes_02_ambrosm-msci-citeseq-quickstart/msci-citeseq-quickstart.ipynb)
- [votes_03_ambrosm-msci-eda-which-makes-sense](notebooks/votes_03_ambrosm-msci-eda-which-makes-sense/msci-eda-which-makes-sense.ipynb)
- [votes_04_mehrankazeminia-5-5-msci22-ensembling-citeseq](notebooks/votes_04_mehrankazeminia-5-5-msci22-ensembling-citeseq/5-5-msci22-ensembling-citeseq.ipynb)
- [votes_05_xiafire-lb-t15-msci-multiome-catboostregressor](notebooks/votes_05_xiafire-lb-t15-msci-multiome-catboostregressor/lb-t15-msci-multiome-catboostregressor.ipynb)
- [votes_06_vslaykovsky-lb-0-811-normalized-ensembles-for-pearson-s-r](notebooks/votes_06_vslaykovsky-lb-0-811-normalized-ensembles-for-pearson-s-r/lb-0-811-normalized-ensembles-for-pearson-s-r.ipynb)
- [votes_07_ambrosm-msci-citeseq-keras-quickstart](notebooks/votes_07_ambrosm-msci-citeseq-keras-quickstart/msci-citeseq-keras-quickstart.ipynb)
- [votes_08_fabiencrom-msci-multiome-quickstart-w-sparse-matrices](notebooks/votes_08_fabiencrom-msci-multiome-quickstart-w-sparse-matrices/msci-multiome-quickstart-w-sparse-matrices.ipynb)
- [votes_09_swimmy-lgbm-baseline-msci-citeseq](notebooks/votes_09_swimmy-lgbm-baseline-msci-citeseq/lgbm-baseline-msci-citeseq.ipynb)
- [votes_10_ambrosm-msci-multiome-quickstart](notebooks/votes_10_ambrosm-msci-multiome-quickstart/msci-multiome-quickstart.ipynb)

The community's top-voted notebooks focus heavily on memory-efficient EDA and baseline pipelines for handling highly sparse multi-omics data, emphasizing chunked loading, sparse matrix conversions, and dimensionality reduction via PCA or TruncatedSVD. Baseline implementations primarily leverage tree-based models (LightGBM, CatBoost) and linear regressors (Ridge) with custom multi-output wrappers, while several notebooks detail robust ensembling strategies specifically adapted for Pearson correlation metrics. A recurring theme is aggressive feature subsampling and group-aware cross-validation to mitigate extreme sparsity, batch effects, and data leakage.
