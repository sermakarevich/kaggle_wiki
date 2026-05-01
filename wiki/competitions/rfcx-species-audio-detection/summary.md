# Rainforest Connection Species Audio Detection (2020)

**Modality:** audio · **Task:** classification · **Metric:** other · **Domain:** bioacoustics · **Prize:** $15,000 · **Teams:** 1,143

This bioacoustics competition required classifying species from raw audio under conditions of severe label scarcity and multi-label imbalance. Winning solutions universally utilized spectrogram representations, training CNN/ViT backbones with masked or agnostic loss functions, and expanding data via pseudo-labeling. The most critical factor for success was not novel architecture, but rather distribution-aware post-processing, sliding window inference, and strategic ensembling.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [bioacoustics](../../by_domain/bioacoustics.md) · [2020](../../by_year/2020.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_19](solutions/rank_19/solution.md)
- [rank_xx_220305](solutions/rank_xx_220305/solution.md)

This audio species detection competition required handling severe label scarcity, train/test distribution shifts, and highly imbalanced multi-label targets. Winning approaches universally converged on converting raw audio to spectrograms, training CNN/ViT backbones with masked or agnostic loss functions, and leveraging iterative pseudo-labeling or manual annotation to expand training data. Final success heavily depended on distribution-aware post-processing, sliding window inference, and strategic ensembling rather than novel architectural breakthroughs.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_shreyasajal-birdclef-librosa-audio-feature-extraction](notebooks/votes_01_shreyasajal-birdclef-librosa-audio-feature-extraction/birdclef-librosa-audio-feature-extraction.ipynb)
- [votes_02_hidehisaarai1213-rfcx-audio-data-augmentation-japanese-english](notebooks/votes_02_hidehisaarai1213-rfcx-audio-data-augmentation-japanese-english/rfcx-audio-data-augmentation-japanese-english.ipynb)
- [votes_03_yosshi999-rfcx-train-resnet50-with-tpu](notebooks/votes_03_yosshi999-rfcx-train-resnet50-with-tpu/rfcx-train-resnet50-with-tpu.ipynb)
- [votes_04_fffrrt-all-in-one-rfcx-baseline-for-beginners](notebooks/votes_04_fffrrt-all-in-one-rfcx-baseline-for-beginners/all-in-one-rfcx-baseline-for-beginners.ipynb)
- [votes_05_khoongweihao-resnet34-more-augmentations-mixup-tta-inference](notebooks/votes_05_khoongweihao-resnet34-more-augmentations-mixup-tta-inference/resnet34-more-augmentations-mixup-tta-inference.ipynb)
- [votes_06_aikhmelnytskyy-resnet-wavenet-my-best-single-model-ensemble](notebooks/votes_06_aikhmelnytskyy-resnet-wavenet-my-best-single-model-ensemble/resnet-wavenet-my-best-single-model-ensemble.ipynb)
- [votes_07_titericz-0-525-tabular-xgboost-gpu-fft-gpu-cuml-fast](notebooks/votes_07_titericz-0-525-tabular-xgboost-gpu-fft-gpu-cuml-fast/0-525-tabular-xgboost-gpu-fft-gpu-cuml-fast.ipynb)
- [votes_08_kneroma-inference-tpu-rfcx-audio-detection-fast](notebooks/votes_08_kneroma-inference-tpu-rfcx-audio-detection-fast/inference-tpu-rfcx-audio-detection-fast.ipynb)
- [votes_09_gopidurgaprasad-rfcx-sed-model-stater](notebooks/votes_09_gopidurgaprasad-rfcx-sed-model-stater/rfcx-sed-model-stater.ipynb)
- [votes_10_mehrankazeminia-ensembling-0-880-audio-detection-101](notebooks/votes_10_mehrankazeminia-ensembling-0-880-audio-detection-101/ensembling-0-880-audio-detection-101.ipynb)

The community's top-voted notebooks primarily focus on end-to-end audio classification pipelines, ranging from foundational signal processing and waveform-level data augmentation to optimized deep learning baselines and post-processing ensembling. Contributors extensively explore converting raw audio into mel-spectrograms or tabular FFT features, leveraging pretrained CNN backbones like ResNet and ResNeSt, and accelerating training/inference via TPUs and GPU-accelerated libraries. The collective work emphasizes practical tricks such as targeted spectrogram augmentations, multi-label loss handling, and strategic fold averaging to maximize leaderboard performance.
