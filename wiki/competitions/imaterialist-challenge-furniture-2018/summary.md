# iMaterialist Challenge (Furniture) at FGVC5 (2018)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** furniture_home_goods · **Prize:** $2,500 · **Teams:** 426

This image classification competition required distinguishing between various furniture items, complicated by significant class imbalance and visual variability. Winning solutions utilized robust ensembles of pretrained CNNs, incorporating techniques like test-time augmentation and advanced prediction aggregation. The most critical technical challenge was addressing the train-test distribution shift through careful probability calibration and handling the severe class imbalance.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [furniture_home_goods](../../by_domain/furniture_home_goods.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)

This competition focused on image classification with a notable training-test class imbalance that required careful probability calibration. Winning approaches predominantly leveraged ensembles of pretrained convolutional neural networks, combining techniques like iterative pseudo-labeling, test-time augmentation, and geometric or average prediction aggregation to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_codename007-simple-exploration-notebook-furniture](notebooks/votes_01_codename007-simple-exploration-notebook-furniture/simple-exploration-notebook-furniture.ipynb)
- [votes_03_andrewrib-visualizing-imaterialist-data](notebooks/votes_03_andrewrib-visualizing-imaterialist-data/visualizing-imaterialist-data.ipynb)
- [votes_04_iezepov-this-is-a-text-classification-competition](notebooks/votes_04_iezepov-this-is-a-text-classification-competition/this-is-a-text-classification-competition.ipynb)
- [votes_05_shivamb-imaterialist-furniture-data-image-exploration](notebooks/votes_05_shivamb-imaterialist-furniture-data-image-exploration/imaterialist-furniture-data-image-exploration.ipynb)
- [votes_06_dowakin-probability-calibration-0-005-to-lb](notebooks/votes_06_dowakin-probability-calibration-0-005-to-lb/probability-calibration-0-005-to-lb.ipynb)
- [votes_09_tejasvedagiri-pyhton3-code-to-download-images-using-threading](notebooks/votes_09_tejasvedagiri-pyhton3-code-to-download-images-using-threading/pyhton3-code-to-download-images-using-threading.ipynb)

The top-voted notebooks primarily focus on utility scripts for bulk image downloading and exploratory data analysis (EDA) of a JSON-based furniture image classification dataset. Contributors emphasize robust data ingestion pipelines using multiprocessing and threading, alongside detailed inspection of severe class imbalance and extreme intra-class visual variability. While most entries are dedicated to data preparation and EDA, a few explore unconventional baselines like URL-based text classification and post-hoc probability calibration to address train-test distribution shifts.
