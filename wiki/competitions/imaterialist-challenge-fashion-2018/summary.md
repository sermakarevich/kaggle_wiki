# iMaterialist Challenge (Fashion) at FGVC5 (2018)

**Modality:** image · **Task:** classification · **Metric:** f1 · **Domain:** fashion · **Prize:** $2,500 · **Teams:** 212

This multi-label image classification task required predicting 228 fashion classes across a large dataset of satellite images. Winning solutions relied on diverse ensembles of pre-trained CNNs, stacking their predictions into secondary models like XGBoost to maximize the F-Score. The most critical technical insight is the community's emphasis on robust data pipelines, multi-label target parsing, and rigorous leakage detection over advanced modeling architectures.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [fashion](../../by_domain/fashion.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_xx_57944](solutions/rank_xx_57944/solution.md)

This multi-label image classification competition required predicting 228 classes across over a million satellite images. Winning approaches consistently leveraged diverse ensembles of pre-trained CNNs, stacking their validation predictions into secondary models like XGBoost or LightGBM, and applying post-processing techniques such as F1 score optimization or fixed thresholds to maximize performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_shivamb-imaterialist-fashion-eda-object-detection-colors](notebooks/votes_01_shivamb-imaterialist-fashion-eda-object-detection-colors/imaterialist-fashion-eda-object-detection-colors.ipynb)
- [votes_02_suraj2596-download-datasets-to-your-google-drive](notebooks/votes_02_suraj2596-download-datasets-to-your-google-drive/download-datasets-to-your-google-drive.ipynb)
- [votes_04_am1to2-data-exploration-and-analysis](notebooks/votes_04_am1to2-data-exploration-and-analysis/data-exploration-and-analysis.ipynb)
- [votes_05_anqitu-for-starter-json-to-multilabel-in-24-seconds](notebooks/votes_05_anqitu-for-starter-json-to-multilabel-in-24-seconds/for-starter-json-to-multilabel-in-24-seconds.ipynb)
- [votes_07_badalgupta-simple-data-exploration](notebooks/votes_07_badalgupta-simple-data-exploration/simple-data-exploration.ipynb)
- [votes_08_disenwang1994-matching-clustering](notebooks/votes_08_disenwang1994-matching-clustering/matching-clustering.ipynb)
- [votes_09_anqitu-data-leakage-findings-from-validation](notebooks/votes_09_anqitu-data-leakage-findings-from-validation/data-leakage-findings-from-validation.ipynb)
- [votes_10_selvasubramanians-download-images-from-url](notebooks/votes_10_selvasubramanians-download-images-from-url/download-images-from-url.ipynb)

The community's top-voted notebooks for this competition heavily prioritize data ingestion utilities and exploratory data analysis, with a strong emphasis on parsing JSON annotations, handling multi-label targets, and implementing robust, parallelized image downloading pipelines. While most entries focus on foundational preprocessing, leakage detection, and label binarization, a few introduce heuristic baselines leveraging external API labels and unsupervised clustering. Only a single notebook explores a pre-trained object detection architecture for feature extraction, highlighting the community's emphasis on data preparation and structural validation over complex modeling.
