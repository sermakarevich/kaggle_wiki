# NFL Big Data Bowl (2019)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** sports_analytics · **Prize:** $75,000 · **Teams:** 2,038

The competition required forecasting NFL rushing play outcomes using complex player tracking data, necessitating advanced deep learning models like geometric tensor-based CNNs and custom Transformers. Winning solutions universally emphasized extensive spatial/kinematic feature engineering and robust validation strategies that mirrored real-world distribution shifts. The single most critical technical insight was the combination of advanced ensembling techniques, such as snapshot ensembling, with rigorous post-processing like isotonic regression to maximize generalization.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2019](../../by_year/2019.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_19](solutions/rank_19/solution.md)

This competition focused on predicting NFL rushing play outcomes using player tracking data, with top solutions leveraging a mix of geometric tensor-based CNNs, custom Transformers, and multi-branch neural networks. Winning approaches universally emphasized rigorous handling of distribution shifts between 2017 and 2018 seasons, extensive spatial/kinematic feature engineering, and robust validation strategies that closely mirrored the public leaderboard. Final submissions consistently relied on advanced ensembling techniques like snapshot ensembling, bagging, and test-time augmentation to maximize generalization and stabilize training.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_dster-nfl-big-data-bowl-official-starter-notebook](notebooks/votes_01_dster-nfl-big-data-bowl-official-starter-notebook/nfl-big-data-bowl-official-starter-notebook.ipynb)
- [votes_02_bgmello-neural-networks-feature-engineering-for-the-win](notebooks/votes_02_bgmello-neural-networks-feature-engineering-for-the-win/neural-networks-feature-engineering-for-the-win.ipynb)
- [votes_03_robikscube-nfl-big-data-bowl-plotting-player-position](notebooks/votes_03_robikscube-nfl-big-data-bowl-plotting-player-position/nfl-big-data-bowl-plotting-player-position.ipynb)
- [votes_04_hukuda222-nfl-simple-model-using-lightgbm](notebooks/votes_04_hukuda222-nfl-simple-model-using-lightgbm/nfl-simple-model-using-lightgbm.ipynb)
- [votes_05_bestpredict-location-eda-8eb410](notebooks/votes_05_bestpredict-location-eda-8eb410/location-eda-8eb410.ipynb)
- [votes_06_mrkmakr-neural-network-with-mae-objective-0-01381](notebooks/votes_06_mrkmakr-neural-network-with-mae-objective-0-01381/neural-network-with-mae-objective-0-01381.ipynb)
- [votes_07_dandrocec-location-eda-with-rusher-features](notebooks/votes_07_dandrocec-location-eda-with-rusher-features/location-eda-with-rusher-features.ipynb)
- [votes_08_cpmpml-initial-wrangling-voronoi-areas-in-python](notebooks/votes_08_cpmpml-initial-wrangling-voronoi-areas-in-python/initial-wrangling-voronoi-areas-in-python.ipynb)
- [votes_09_cpmpml-graph-transfomer](notebooks/votes_09_cpmpml-graph-transfomer/graph-transfomer.ipynb)
- [votes_10_tombresee-next-gen-eda](notebooks/votes_10_tombresee-next-gen-eda/next-gen-eda.ipynb)

The community's top-voted notebooks for the NFL Big Data Bowl focus heavily on baseline modeling and exploratory data analysis, with a strong emphasis on spatial coordinate standardization, aggressive text/weather feature engineering, and converting scalar rushing yard predictions into probability distributions. Contributors predominantly utilize Keras/TensorFlow dense networks, LightGBM regressors, and custom Transformer architectures, optimizing them with custom CRPS loss functions and cross-validation strategies that respect temporal splits. Ensemble averaging across multiple folds and time-step augmentations, combined with rigorous post-processing like isotonic regression and CDF clipping, emerges as the standard submission pipeline.
