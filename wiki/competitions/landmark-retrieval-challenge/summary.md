# Google Landmark Retrieval Challenge (2018)

**Modality:** image · **Task:** metric_learning · **Metric:** map · **Domain:** landmark_retrieval · **Prize:** $2,500 · **Teams:** 209

This competition required retrieving landmark images using metric learning on visual data. Winning solutions fine-tuned CNN backbones like ResNet to generate robust global descriptors, combining these with multi-scale feature aggregation and efficient nearest-neighbor search. The most critical insight was that early descriptor combination and database augmentation provided superior performance compared to late-stage ensembling techniques.

---

**Tags:** [image](../../by_modality/image.md) · [metric_learning](../../by_task/metric_learning.md) · [map](../../by_metric/map.md) · [landmark_retrieval](../../by_domain/landmark_retrieval.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_xx_57245](solutions/rank_xx_57245/solution.md)

The competition focused on landmark image retrieval, where winning approaches predominantly relied on fine-tuning CNN backbones (e.g., ResNet, ResNeXt, VGG) to extract robust global descriptors. Successful pipelines typically combined multi-scale feature aggregation, PCA whitening, and fast nearest-neighbor search (FAISS/kNN), followed by diffusion-based query expansion or geometric re-ranking to refine results. Early descriptor combination and database augmentation proved more effective than late-stage ensembling or traditional local descriptors.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_wesamelshamy-tutorial-image-feature-extraction-and-matching](notebooks/votes_01_wesamelshamy-tutorial-image-feature-extraction-and-matching/tutorial-image-feature-extraction-and-matching.ipynb)
- [votes_02_codename007-google-landmark-retrieval-exploratory-analysis](notebooks/votes_02_codename007-google-landmark-retrieval-exploratory-analysis/google-landmark-retrieval-exploratory-analysis.ipynb)
- [votes_06_mpekalski-download-data-straight-to-compressed-tfrecord](notebooks/votes_06_mpekalski-download-data-straight-to-compressed-tfrecord/download-data-straight-to-compressed-tfrecord.ipynb)
- [votes_07_wesamelshamy-extract-geographical-data-from-image-description](notebooks/votes_07_wesamelshamy-extract-geographical-data-from-image-description/extract-geographical-data-from-image-description.ipynb)
- [votes_08_madorin-download-images-from-url-save-into-dicstionary](notebooks/votes_08_madorin-download-images-from-url-save-into-dicstionary/download-images-from-url-save-into-dicstionary.ipynb)
- [votes_09_festa78-extract-bottleneck-features-using-tensorflow-hub](notebooks/votes_09_festa78-extract-bottleneck-features-using-tensorflow-hub/extract-bottleneck-features-using-tensorflow-hub.ipynb)
- [votes_10_juhi2811-exploratory-analysis-of-the-landmark-images](notebooks/votes_10_juhi2811-exploratory-analysis-of-the-landmark-images/exploratory-analysis-of-the-landmark-images.ipynb)

The top-voted notebooks primarily focus on utility scripts for bulk image downloading and preprocessing, alongside foundational exploratory data analysis to identify train-test distribution shifts and source domain imbalances. Several entries also demonstrate classical feature extraction techniques, metric learning architectures like triplet networks, and efficient feature extraction pipelines using pretrained backbones and TensorFlow Hub.
