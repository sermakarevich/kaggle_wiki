# ALASKA2 Image Steganalysis (2020)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** image_security · **Prize:** $25,000 · **Teams:** 1,095

The ALASKA2 competition required classifying subtle pixel manipulations and steganographic alterations within JPEG images. Winning solutions utilized advanced CNNs like EfficientNet, combining spatial and frequency domain representations to detect these artifacts. The most critical technical insight is that steganographic signals are primarily embedded in the Discrete Cosine Transform (DCT) coefficients, necessitating model designs that preserve high-frequency domain information.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [image_security](../../by_domain/image_security.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_xx_168542](solutions/rank_xx_168542/solution.md)

This competition focused on image steganalysis, requiring models to detect subtle, localized pixel manipulations and DCT coefficient alterations within JPEG images. Winning approaches predominantly leveraged EfficientNet variants (B0-B8) and custom CNN architectures, often combining spatial (RGB/YCbCr) and frequency (DCT) domain representations. Success heavily relied on precise image decoding, architectural modifications to preserve high-resolution artifacts, and sophisticated ensembling or stacking strategies to mitigate public leaderboard overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_shonenkov-train-inference-gpu-baseline](notebooks/votes_01_shonenkov-train-inference-gpu-baseline/train-inference-gpu-baseline.ipynb)
- [votes_02_tanulsingh077-steganalysis-complete-understanding-and-model](notebooks/votes_02_tanulsingh077-steganalysis-complete-understanding-and-model/steganalysis-complete-understanding-and-model.ipynb)
- [votes_03_xhlulu-alaska2-efficientnet-on-tpus](notebooks/votes_03_xhlulu-alaska2-efficientnet-on-tpus/alaska2-efficientnet-on-tpus.ipynb)
- [votes_04_meaninglesslives-alaska2-cnn-multiclass-classifier](notebooks/votes_04_meaninglesslives-alaska2-cnn-multiclass-classifier/alaska2-cnn-multiclass-classifier.ipynb)
- [votes_05_andradaolteanu-alaska2-competition-multiclass-pytorch-effnetb2](notebooks/votes_05_andradaolteanu-alaska2-competition-multiclass-pytorch-effnetb2/alaska2-competition-multiclass-pytorch-effnetb2.ipynb)
- [votes_06_prashant111-alaska2-image-steganalysis-all-you-need-to-know](notebooks/votes_06_prashant111-alaska2-image-steganalysis-all-you-need-to-know/alaska2-image-steganalysis-all-you-need-to-know.ipynb)
- [votes_07_demesgal-train-inference-gpu-baseline-tta](notebooks/votes_07_demesgal-train-inference-gpu-baseline-tta/train-inference-gpu-baseline-tta.ipynb)
- [votes_08_eswarchandt-alaska2-eda-and-efficientnet](notebooks/votes_08_eswarchandt-alaska2-eda-and-efficientnet/alaska2-eda-and-efficientnet.ipynb)
- [votes_09_mobassir-pytorch-tpu-transfer-learning-baseline](notebooks/votes_09_mobassir-pytorch-tpu-transfer-learning-baseline/pytorch-tpu-transfer-learning-baseline.ipynb)
- [votes_10_roydatascience-gpu-ensemble-baseline](notebooks/votes_10_roydatascience-gpu-ensemble-baseline/gpu-ensemble-baseline.ipynb)

The community's top notebooks primarily establish robust baselines using EfficientNet and ResNet architectures, heavily emphasizing TPU/GPU optimization and careful validation strategies to prevent data leakage. Exploratory analyses reveal that steganographic artifacts reside in DCT coefficients rather than raw pixel space, guiding model design toward preserving original image resolution and leveraging domain-specific insights. While explicit feature engineering is minimal, successful approaches rely on strategic data augmentation, label smoothing, weighted test-time augmentation, and custom evaluation metrics tailored to the competition's class imbalance.
