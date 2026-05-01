# Avito Demand Prediction Challenge (2018)

**Modality:** multimodal · **Task:** regression · **Metric:** rmse · **Domain:** classified_ads · **Prize:** $25,000 · **Teams:** 1,868

The Avito Demand Prediction Challenge required predicting the likelihood of a deal occurring for classified ads using multimodal data including text, images, and tabular features. Winning solutions combined extensive feature engineering, such as granular price aggregations and text clustering, with large, diverse ensembles of tree-based and neural network models. The most critical technical insight was the necessity of robust, iterative stacking pipelines and validation schemes that accurately modeled the public-private data distribution gap.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [classified_ads](../../by_domain/classified_ads.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_25](solutions/rank_25/solution.md)
- [rank_35](solutions/rank_35/solution.md)
- [rank_37](solutions/rank_37/solution.md)

This competition centered on predicting deal probability for classified ads using multimodal data (text, images, tabular, and geospatial features). Winning approaches consistently relied on extensive feature engineering, particularly granular price aggregations, text clustering, and external demographic data, combined with large, diverse ensembles of tree-based and neural network models. Success was driven less by single architectural breakthroughs and more by iterative stacking pipelines, strategic model diversity, and validation schemes that closely mimicked the public-private data gap.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sudalairajkumar-simple-exploration-baseline-notebook-avito](notebooks/votes_01_sudalairajkumar-simple-exploration-baseline-notebook-avito/simple-exploration-baseline-notebook-avito.ipynb)
- [votes_02_shivamb-in-depth-analysis-visualisations-avito](notebooks/votes_02_shivamb-in-depth-analysis-visualisations-avito/in-depth-analysis-visualisations-avito.ipynb)
- [votes_03_shivamb-ideas-for-image-features-and-image-quality](notebooks/votes_03_shivamb-ideas-for-image-features-and-image-quality/ideas-for-image-features-and-image-quality.ipynb)
- [votes_04_codename007-avito-eda-fe-time-series-dt-visualization](notebooks/votes_04_codename007-avito-eda-fe-time-series-dt-visualization/avito-eda-fe-time-series-dt-visualization.ipynb)
- [votes_05_bminixhofer-aggregated-features-lightgbm](notebooks/votes_05_bminixhofer-aggregated-features-lightgbm/aggregated-features-lightgbm.ipynb)
- [votes_09_wesamelshamy-high-correlation-feature-image-classification-conf](notebooks/votes_09_wesamelshamy-high-correlation-feature-image-classification-conf/high-correlation-feature-image-classification-conf.ipynb)
- [votes_10_frankherfert-tips-tricks-for-working-with-large-datasets](notebooks/votes_10_frankherfert-tips-tricks-for-working-with-large-datasets/tips-tricks-for-working-with-large-datasets.ipynb)

The top-voted notebooks collectively establish a robust baseline pipeline for the Avito Demand Prediction competition, emphasizing temporal data splits, text feature engineering (TF-IDF, BoW, lexical metrics), and image quality extraction. They demonstrate how to efficiently handle high-cardinality categoricals, leverage auxiliary datasets for user-level aggregations, and integrate pretrained vision models for interpretable image features. The community's approach centers on memory-optimized data processing, gradient boosting (LightGBM) as the primary model, and careful validation strategies to mitigate temporal distribution shifts.
