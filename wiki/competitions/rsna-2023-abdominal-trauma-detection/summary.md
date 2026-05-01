# RSNA 2023 Abdominal Trauma Detection (2023)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,125

The competition required predicting injury types and severity from abdominal CT scans, necessitating robust multi-stage pipelines combining 3D segmentation with 2.5D slice-based CNNs and sequence models. Top solutions focused on optimizing performance by leveraging organ-specific cropping, weighted ensembles, and careful post-processing rather than purely complex 3D architectures. The most critical technical insight is the necessity of direct metric optimization and implementing patient-level stratified cross-validation to manage severe class imbalance and label noise.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_16](solutions/rank_16/solution.md)

The RSNA 2023 Abdominal Trauma Detection competition focused on predicting injury types and intensity from CT scans, with top solutions converging on multi-stage pipelines that combine 3D organ segmentation, 2.5D slice-based CNNs, and sequence models (RNNs/Transformers). Winning approaches heavily leveraged organ-specific cropping, soft-labeling strategies, and direct metric optimization to handle severe class imbalance and label noise. Final submissions typically relied on carefully weighted ensembles, TTA, and post-processing scaling rather than complex end-to-end 3D architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_aritrag-kerascv-starter-notebook-train](notebooks/votes_01_aritrag-kerascv-starter-notebook-train/kerascv-starter-notebook-train.ipynb)
- [votes_02_aritrag-kerascv-starter-notebook-infer](notebooks/votes_02_aritrag-kerascv-starter-notebook-infer/kerascv-starter-notebook-infer.ipynb)
- [votes_03_hengck23-lb0-55-2-5d-3d-sample-model](notebooks/votes_03_hengck23-lb0-55-2-5d-3d-sample-model/lb0-55-2-5d-3d-sample-model.ipynb)
- [votes_04_awsaf49-rsna-atd-cnn-tpu-train](notebooks/votes_04_awsaf49-rsna-atd-cnn-tpu-train/rsna-atd-cnn-tpu-train.ipynb)
- [votes_05_jasonheesanglee-rsna23-scale-h-implementation](notebooks/votes_05_jasonheesanglee-rsna23-scale-h-implementation/rsna23-scale-h-implementation.ipynb)
- [votes_06_ayushs9020-understanding-the-competition-rsna](notebooks/votes_06_ayushs9020-understanding-the-competition-rsna/understanding-the-competition-rsna.ipynb)
- [votes_07_bvinning-interactive-viewing-of-scans-and-segmentations](notebooks/votes_07_bvinning-interactive-viewing-of-scans-and-segmentations/interactive-viewing-of-scans-and-segmentations.ipynb)
- [votes_08_awsaf49-rsna-atd-cnn-tpu-infer](notebooks/votes_08_awsaf49-rsna-atd-cnn-tpu-infer/rsna-atd-cnn-tpu-infer.ipynb)
- [votes_09_vishakkbhat-rsna23-weighted-mean-baseline](notebooks/votes_09_vishakkbhat-rsna23-weighted-mean-baseline/rsna23-weighted-mean-baseline.ipynb)
- [votes_10_theoviel-get-started-quicker-dicom-png-conversion](notebooks/votes_10_theoviel-get-started-quicker-dicom-png-conversion/get-started-quicker-dicom-png-conversion.ipynb)

The top-voted notebooks for the RSNA 2023 Abdominal Trauma Detection competition focus on robust medical imaging pipelines, ranging from EDA and DICOM-to-PNG conversion utilities to weighted-mean baselines and multi-head CNN training/inference workflows. Contributors heavily emphasize handling class dependencies (complementary vs. mutually exclusive targets), implementing patient-level stratified cross-validation to prevent leakage, and applying metric-aware post-processing to optimize the custom weighted log-loss. Architectures primarily leverage EfficientNet and ResNet variants with task-specific heads, while data processing strategies prioritize spacing-aware 3D scaling, extensive augmentations, and efficient tf.data pipelines.
