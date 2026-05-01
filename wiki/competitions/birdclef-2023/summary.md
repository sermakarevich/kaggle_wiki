# BirdCLEF 2023 (2023)

**Modality:** audio · **Task:** classification · **Metric:** other · **Domain:** bioacoustics · **Prize:** $50,000 · **Teams:** 1,189

BirdCLEF 2023 challenged participants to classify species from bioacoustic audio recordings. Winning solutions required rigorous data curation, extensive audio augmentation, and ensembling diverse architectures like CNNs and SEDs. The most critical technical insight was managing severe class imbalance and optimizing inference workflows to support large, complex ensembles.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [bioacoustics](../../by_domain/bioacoustics.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_20](solutions/rank_20/solution.md)

Winning approaches for BirdCLEF 2023 prioritized rigorous data curation, extensive audio augmentation, and ensembling diverse architectures like SED, CNNs, and EfficientNets, often leveraging knowledge distillation and external datasets such as Xeno-Canto and historical BirdCLEF data. Top solutions emphasized correcting data bugs, handling class imbalance via pseudo-labeling and oversampling, and optimizing inference via ONNX or OpenVINO to enable large ensembles, with validation strategies varying from stratified K-Fold to metric-specific aggregation techniques.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_philculliton-inferring-birds-with-kaggle-models](notebooks/votes_01_philculliton-inferring-birds-with-kaggle-models/inferring-birds-with-kaggle-models.ipynb)
- [votes_02_awsaf49-birdclef23-pretraining-is-all-you-need-train](notebooks/votes_02_awsaf49-birdclef23-pretraining-is-all-you-need-train/birdclef23-pretraining-is-all-you-need-train.ipynb)
- [votes_03_awsaf49-birdclef23-pretraining-is-all-you-need-infer](notebooks/votes_03_awsaf49-birdclef23-pretraining-is-all-you-need-infer/birdclef23-pretraining-is-all-you-need-infer.ipynb)
- [votes_04_leonshangguan-faster-eb0-sed-model-inference](notebooks/votes_04_leonshangguan-faster-eb0-sed-model-inference/faster-eb0-sed-model-inference.ipynb)
- [votes_05_nischaydnk-birdclef-2023-pytorch-lightning-inference](notebooks/votes_05_nischaydnk-birdclef-2023-pytorch-lightning-inference/birdclef-2023-pytorch-lightning-inference.ipynb)
- [votes_06_nischaydnk-birdclef-2023-pytorch-lightning-training-w-cmap](notebooks/votes_06_nischaydnk-birdclef-2023-pytorch-lightning-training-w-cmap/birdclef-2023-pytorch-lightning-training-w-cmap.ipynb)
- [votes_07_awsaf49-birdclef23-effnet-fsr-cutmixup-train](notebooks/votes_07_awsaf49-birdclef23-effnet-fsr-cutmixup-train/birdclef23-effnet-fsr-cutmixup-train.ipynb)
- [votes_08_myso1987-birdclef2023-sound-event-visualisations](notebooks/votes_08_myso1987-birdclef2023-sound-event-visualisations/birdclef2023-sound-event-visualisations.ipynb)
- [votes_09_awsaf49-birdclef23-effnet-fsr-cutmixup-infer](notebooks/votes_09_awsaf49-birdclef23-effnet-fsr-cutmixup-infer/birdclef23-effnet-fsr-cutmixup-infer.ipynb)
- [votes_10_nischaydnk-split-creating-melspecs-stage-1](notebooks/votes_10_nischaydnk-split-creating-melspecs-stage-1/split-creating-melspecs-stage-1.ipynb)

The top-voted notebooks primarily focus on end-to-end audio classification pipelines for the BirdCLEF 2023 competition, emphasizing the conversion of raw audio into mel-spectrograms for pre-trained CNN architectures like EfficientNet variants and specialized audio models. They extensively cover training strategies for severe class imbalance, GPU/TPU-accelerated data pipelines, and optimized inference workflows that chunk long recordings into fixed-length frames. Key themes include domain-specific pretraining, multi-label loss handling, and rigorous submission formatting for frame-level predictions.
