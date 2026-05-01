# RSNA Screening Mammography Breast Cancer Detection (2022)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,687

The RSNA competition required classifying malignancies in high-resolution, imbalanced mammography images. Successful models utilized advanced backbones like ConvNeXt or EfficientNet, emphasizing robust DICOM preprocessing and precise breast ROI cropping. The most critical technical insight is the necessity of prioritizing local validation stability and careful class imbalance handling over public leaderboard performance.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)

The RSNA Breast Cancer Detection competition focused on identifying malignancies in highly imbalanced, high-resolution mammography datasets. Winning approaches converged on robust DICOM preprocessing, precise breast ROI cropping, and ConvNeXt or EfficientNet backbones, with success heavily dependent on careful handling of class imbalance, high-resolution training, and prioritizing local validation stability over public leaderboard fluctuations.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_radek1-fast-ai-starter-pack-train-inference](notebooks/votes_01_radek1-fast-ai-starter-pack-train-inference/fast-ai-starter-pack-train-inference.ipynb)
- [votes_02_radek1-eda-training-a-fast-ai-model-submission](notebooks/votes_02_radek1-eda-training-a-fast-ai-model-submission/eda-training-a-fast-ai-model-submission.ipynb)
- [votes_03_theoviel-rsna-breast-baseline-faster-inference-with-dali](notebooks/votes_03_theoviel-rsna-breast-baseline-faster-inference-with-dali/rsna-breast-baseline-faster-inference-with-dali.ipynb)
- [votes_04_hengck23-3hr-tensorrt-nextvit-example](notebooks/votes_04_hengck23-3hr-tensorrt-nextvit-example/3hr-tensorrt-nextvit-example.ipynb)
- [votes_05_christofhenkel-se-resnext50-full-gpu-decoding](notebooks/votes_05_christofhenkel-se-resnext50-full-gpu-decoding/se-resnext50-full-gpu-decoding.ipynb)
- [votes_06_andradaolteanu-rsna-breast-cancer-eda-pytorch-baseline](notebooks/votes_06_andradaolteanu-rsna-breast-cancer-eda-pytorch-baseline/rsna-breast-cancer-eda-pytorch-baseline.ipynb)
- [votes_07_markwijkhuizen-rsna-convnextv2-inference-tensorflow](notebooks/votes_07_markwijkhuizen-rsna-convnextv2-inference-tensorflow/rsna-convnextv2-inference-tensorflow.ipynb)
- [votes_08_theoviel-dicom-resized-png-jpg](notebooks/votes_08_theoviel-dicom-resized-png-jpg/dicom-resized-png-jpg.ipynb)
- [votes_09_vslaykovsky-infer-pytorch-aux-targets-weighted-loss-thres](notebooks/votes_09_vslaykovsky-infer-pytorch-aux-targets-weighted-loss-thres/infer-pytorch-aux-targets-weighted-loss-thres.ipynb)
- [votes_10_vslaykovsky-train-pytorch-aux-targets-weighted-loss-thres](notebooks/votes_10_vslaykovsky-train-pytorch-aux-targets-weighted-loss-thres/train-pytorch-aux-targets-weighted-loss-thres.ipynb)

The community's top-voted notebooks for the RSNA Breast Cancer Detection competition primarily focus on high-throughput inference pipelines, foundational EDA/training tutorials, and robust DICOM preprocessing utilities. Contributors emphasize handling severe class imbalance, leveraging GPU-accelerated decoding (NVIDIA DALI), and optimizing inference latency via TensorRT or efficient model architectures. Key technical themes include patient-level stratification, multi-task learning with clinical metadata, and strategic ensembling to maximize the probabilistic F1 metric.
