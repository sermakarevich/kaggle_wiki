# Passenger Screening Algorithm Challenge (2017)

**Modality:** image · **Task:** classification · **Metric:** logloss · **Domain:** security_screening · **Prize:** $1,500,000 · **Teams:** 518

This competition required classifying anomalies across 17 anatomical zones using millimeter-wave images. Top solutions utilized a modular, two-stage pipeline that independently optimized zone segmentation and subsequent anomaly detection. The most critical insight is that decoupling complex tasks into separate, manageable components significantly improves performance, even when explicit labels for those components are unavailable.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [security_screening](../../by_domain/security_screening.md) · [2017](../../by_year/2017.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_35201](solutions/rank_xx_35201/solution.md)

This competition focuses on medical image analysis, specifically requiring the identification of 17 anatomical body zones and the detection of anomalies within them. The top solution employs a two-stage pipeline that decouples zone segmentation from anomaly detection, allowing each component to be optimized independently despite the lack of explicit zone labels in the training data. This modular approach highlights the value of task separation in complex medical imaging tasks.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jbfarrar-exploratory-data-analysis-and-example-generation](notebooks/votes_01_jbfarrar-exploratory-data-analysis-and-example-generation/exploratory-data-analysis-and-example-generation.ipynb)
- [votes_02_wcukierski-reading-images](notebooks/votes_02_wcukierski-reading-images/reading-images.ipynb)
- [votes_03_jbfarrar-preprocessing-pipeline-and-convnet-trainer](notebooks/votes_03_jbfarrar-preprocessing-pipeline-and-convnet-trainer/preprocessing-pipeline-and-convnet-trainer.ipynb)
- [votes_06_kmader-reading-and-organizing-images-and-outputs](notebooks/votes_06_kmader-reading-and-organizing-images-and-outputs/reading-and-organizing-images-and-outputs.ipynb)
- [votes_07_zusmani-predictions-based-on-zone-means-0-29089](notebooks/votes_07_zusmani-predictions-based-on-zone-means-0-29089/predictions-based-on-zone-means-0-29089.ipynb)
- [votes_08_yhp2205-exploratory-data-analysis-and-example-generation](notebooks/votes_08_yhp2205-exploratory-data-analysis-and-example-generation/exploratory-data-analysis-and-example-generation.ipynb)
- [votes_09_virgodata-exploratory-data-analysis-and-example-generation](notebooks/votes_09_virgodata-exploratory-data-analysis-and-example-generation/exploratory-data-analysis-and-example-generation.ipynb)
- [votes_10_ironbar-saving-3d-files-to-vtr-for-later-visualization](notebooks/votes_10_ironbar-saving-3d-files-to-vtr-for-later-visualization/saving-3d-files-to-vtr-for-later-visualization.ipynb)

The community's top-voted notebooks primarily focus on foundational EDA and utility pipelines for parsing proprietary millimeter-wave binary scan files, alongside statistical and CNN-based baselines. Contributors emphasize aggressive data reduction, hardcoded geometric masking for threat zone isolation, and header-driven scaling/reshaping to overcome narrow dynamic ranges and severe class imbalance. Simple architectures like AlexNet and zone-level statistical aggregations serve as strong, interpretable starting points before advanced modeling.
