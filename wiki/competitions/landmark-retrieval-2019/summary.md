# Google Landmark Retrieval 2019 (2019)

**Modality:** image · **Task:** metric_learning · **Metric:** map · **Domain:** image_retrieval · **Prize:** $25,000 · **Teams:** 144

The Google Landmark Retrieval 2019 competition required robust visual recognition and retrieval from a large, noisy dataset with inconsistent labels. Winning solutions utilized metric learning backbones optimized with cosine or triplet losses, combined with rigorous data cleaning and advanced re-ranking techniques. The most critical insight was that success hinged on aligning training distributions with test data and carefully aggregating multi-architecture features rather than relying on novel model designs.

---

**Tags:** [image](../../by_modality/image.md) · [metric_learning](../../by_task/metric_learning.md) · [map](../../by_metric/map.md) · [image_retrieval](../../by_domain/image_retrieval.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_26](solutions/rank_26/solution.md)
- [rank_xx_94386](solutions/rank_xx_94386/solution.md)

The Landmark2019 competition focused on robust visual recognition and retrieval in a highly noisy, large-scale dataset where training labels contained significant inconsistencies. Winning approaches universally relied on metric learning backbones optimized with cosine-based or triplet losses, combined with rigorous data cleaning, multi-scale feature extraction, and advanced re-ranking techniques like DBA/QE and manifold diffusion. Success heavily depended on aligning training distributions with test data, leveraging spatial verification, and carefully aggregating multi-architecture features rather than relying on novel architectural modifications alone.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_xiuchengwang-python-dataset-download](notebooks/votes_01_xiuchengwang-python-dataset-download/python-dataset-download.ipynb)
- [votes_03_huangxiaoquan-google-landmarks-v2-exploratory-data-analysis-eda](notebooks/votes_03_huangxiaoquan-google-landmarks-v2-exploratory-data-analysis-eda/google-landmarks-v2-exploratory-data-analysis-eda.ipynb)
- [votes_04_pankajgiri-resnet-feature-extraction-pytorch](notebooks/votes_04_pankajgiri-resnet-feature-extraction-pytorch/resnet-feature-extraction-pytorch.ipynb)
- [votes_05_grapestone5321-exploration-of-the-dataset](notebooks/votes_05_grapestone5321-exploration-of-the-dataset/exploration-of-the-dataset.ipynb)
- [votes_07_tinachin-reserve-image-search-with-resnet50](notebooks/votes_07_tinachin-reserve-image-search-with-resnet50/reserve-image-search-with-resnet50.ipynb)

The community's top-voted notebooks primarily focus on robust data ingestion pipelines, exploratory data analysis of the Google Landmarks dataset, and leveraging pretrained CNNs for feature extraction and retrieval. Contributors emphasize handling large-scale I/O efficiently, diagnosing dataset quirks like string-based missing values and severe class imbalance, and implementing practical baselines using frozen ResNet architectures. These approaches collectively highlight best practices for fault-tolerant data processing, rapid prototyping through dataset subsetting, and metric-based similarity matching without extensive model training.
