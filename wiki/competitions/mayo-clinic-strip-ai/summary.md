# Mayo Clinic - STRIP AI (2022)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $10,000 · **Teams:** 888

This pathology image classification competition required distinguishing diagnoses from low-signal whole-slide images using a weighted multiclass loss metric. Winning strategies emphasized rigorous cross-validation, stabilizing architectures with attention mechanisms, and deliberately underfitting models to maintain conservative probability outputs. The most critical technical insight was aligning training objectives directly with the asymmetric log-loss metric and implementing careful post-processing to avoid penalty zones.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_05](solutions/rank_05/solution.md)

This pathology image classification competition featured a low-signal dataset and an asymmetric log-loss metric that heavily penalized overconfident predictions, rendering the public leaderboard largely unreliable. Winning approaches prioritized rigorous cross-validation, architectural stabilizations like attention pooling and MoCo-v3 pretraining, and deliberate underfitting strategies to maintain conservative probability outputs. Ultimately, success hinged on aligning training objectives directly with the competition metric and applying careful post-processing to avoid the metric's penalty zones.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_thedevastator-train-infer-coatnet-efficientnet](notebooks/votes_01_thedevastator-train-infer-coatnet-efficientnet/train-infer-coatnet-efficientnet.ipynb)
- [votes_02_datark1-eda-images-processing-and-exploration](notebooks/votes_02_datark1-eda-images-processing-and-exploration/eda-images-processing-and-exploration.ipynb)
- [votes_03_paulorzp-strip-ai-exploratory-data-analysis](notebooks/votes_03_paulorzp-strip-ai-exploratory-data-analysis/strip-ai-exploratory-data-analysis.ipynb)
- [votes_04_rishavnandi-mayo-clinic](notebooks/votes_04_rishavnandi-mayo-clinic/mayo-clinic.ipynb)
- [votes_05_junjitakeshima-mayo-simple-cnn-starter-eng](notebooks/votes_05_junjitakeshima-mayo-simple-cnn-starter-eng/mayo-simple-cnn-starter-eng.ipynb)
- [votes_06_jirkaborovec-bloodclots-classif-baseline-flash-effnet-aug](notebooks/votes_06_jirkaborovec-bloodclots-classif-baseline-flash-effnet-aug/bloodclots-classif-baseline-flash-effnet-aug.ipynb)
- [votes_07_jirkaborovec-bloodclots-eda-load-wsi-prune-background](notebooks/votes_07_jirkaborovec-bloodclots-eda-load-wsi-prune-background/bloodclots-eda-load-wsi-prune-background.ipynb)
- [votes_08_kirderf-mayo-inference-memory-and-gpu-quota-efficient](notebooks/votes_08_kirderf-mayo-inference-memory-and-gpu-quota-efficient/mayo-inference-memory-and-gpu-quota-efficient.ipynb)
- [votes_09_gunesevitan-libvips-pyvips-installation-and-getting-started](notebooks/votes_09_gunesevitan-libvips-pyvips-installation-and-getting-started/libvips-pyvips-installation-and-getting-started.ipynb)
- [votes_10_analokamus-how-to-use-pyvips-offline](notebooks/votes_10_analokamus-how-to-use-pyvips-offline/how-to-use-pyvips-offline.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis of whole-slide pathology images, establishing baseline deep learning pipelines, and optimizing memory-efficient inference workflows. Key themes include handling gigapixel TIFF files, implementing hybrid CNN-transformer and EfficientNet architectures, and leveraging patient-level probability aggregation for final submissions. Utility-focused contributions also highlight offline dependency management and comparative benchmarking of image loading libraries to overcome Kaggle's environment constraints.
