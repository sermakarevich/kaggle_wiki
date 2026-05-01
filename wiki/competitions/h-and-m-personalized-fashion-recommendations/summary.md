# H&M Personalized Fashion Recommendations (2022)

**Modality:** tabular · **Task:** classification · **Metric:** map · **Domain:** retail_and_shopping · **Prize:** $50,000 · **Teams:** 2,952

The competition required predicting fashion e-commerce transactions using a tabular dataset. Winning solutions employed a two-stage pipeline combining candidate generation with gradient-boosted ranking models. The most critical insight was that meticulous feature engineering, strategic negative sampling, and lightweight interaction models outperformed complex deep learning or graph-based architectures.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [retail_and_shopping](../../by_domain/retail_and_shopping.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_52](solutions/rank_52/solution.md)

This competition focused on predicting fashion e-commerce transactions, where winning approaches universally adopted a two-stage pipeline of candidate generation followed by gradient-boosted ranking. Success was driven less by deep learning and more by meticulous feature engineering, strategic negative sampling, and diverse recall strategies that captured temporal and collaborative signals. Ultimately, lightweight, interaction-heavy models consistently outperformed complex multimodal or graph-based architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vanguarde-h-m-eda-first-look](notebooks/votes_01_vanguarde-h-m-eda-first-look/h-m-eda-first-look.ipynb)
- [votes_02_cdeotte-recommend-items-purchased-together-0-021](notebooks/votes_02_cdeotte-recommend-items-purchased-together-0-021/recommend-items-purchased-together-0-021.ipynb)
- [votes_03_julian3833-h-m-implicit-als-model-0-014](notebooks/votes_03_julian3833-h-m-implicit-als-model-0-014/h-m-implicit-als-model-0-014.ipynb)
- [votes_04_gpreda-h-m-eda-and-prediction](notebooks/votes_04_gpreda-h-m-eda-and-prediction/h-m-eda-and-prediction.ipynb)
- [votes_05_tarique7-lb-0-0240-h-m-ensemble-magic-multi-blend](notebooks/votes_05_tarique7-lb-0-0240-h-m-ensemble-magic-multi-blend/lb-0-0240-h-m-ensemble-magic-multi-blend.ipynb)
- [votes_06_cdeotte-customers-who-bought-this-frequently-buy-this](notebooks/votes_06_cdeotte-customers-who-bought-this-frequently-buy-this/customers-who-bought-this-frequently-buy-this.ipynb)
- [votes_07_jaloeffe92-lb-0-0236-ensemble-gives-you-bronze-medal](notebooks/votes_07_jaloeffe92-lb-0-0236-ensemble-gives-you-bronze-medal/lb-0-0236-ensemble-gives-you-bronze-medal.ipynb)
- [votes_08_chaudhariharsh-lb-0-0238-h-m-ensembling-how-to-get-bronze](notebooks/votes_08_chaudhariharsh-lb-0-0238-h-m-ensembling-how-to-get-bronze/lb-0-0238-h-m-ensembling-how-to-get-bronze.ipynb)
- [votes_09_aerdem4-h-m-pure-pytorch-baseline](notebooks/votes_09_aerdem4-h-m-pure-pytorch-baseline/h-m-pure-pytorch-baseline.ipynb)
- [votes_10_hengzheng-time-is-our-best-friend-v2](notebooks/votes_10_hengzheng-time-is-our-best-friend-v2/time-is-our-best-friend-v2.ipynb)

The top-voted notebooks primarily focus on comprehensive exploratory data analysis, rule-based temporal baselines, and post-processing ensemble blending to boost leaderboard scores. Several contributions introduce specific architectures like Alternating Least Squares (ALS) matrix factorization and custom PyTorch embedding models with hybrid loss functions. Across these approaches, the community emphasizes memory-efficient data handling, temporal train/validation splits, and strategic feature engineering to address sparsity and cold-start challenges.
