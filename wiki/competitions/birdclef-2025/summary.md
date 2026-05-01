# BirdCLEF+ 2025 (2025)

**Modality:** audio · **Task:** classification · **Metric:** other · **Domain:** bioacoustics · **Prize:** $50,000 · **Teams:** 2,031

BirdCLEF+ 2025 is an audio classification challenge in bioacoustics, complicated by unlabeled secondary calls and dataset shift. Winning solutions universally optimized mel spectrograms and utilized iterative pseudo-labeling or self-distillation pipelines to augment limited labeled data. Success required combining diverse model ensembling with targeted post-processing techniques to stabilize leaderboard performance.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [bioacoustics](../../by_domain/bioacoustics.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_xx_573066](solutions/rank_xx_573066/solution.md)

BirdCLEF 2025 focused on audio classification with significant challenges from unlabeled secondary bird calls, dataset shift, and poor cross-validation correlation. Winning approaches universally leveraged mel spectrogram optimization, iterative pseudo-labeling or self-distillation pipelines to enrich training data, and seed-diverse model ensembling combined with targeted post-processing to stabilize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kadircandrisolu-efficientnet-b0-pytorch-train-birdclef-25](notebooks/votes_01_kadircandrisolu-efficientnet-b0-pytorch-train-birdclef-25/efficientnet-b0-pytorch-train-birdclef-25.ipynb)
- [votes_02_kadircandrisolu-efficientnet-b0-pytorch-inference-birdclef-25](notebooks/votes_02_kadircandrisolu-efficientnet-b0-pytorch-inference-birdclef-25/efficientnet-b0-pytorch-inference-birdclef-25.ipynb)
- [votes_03_kumarandatascientist-bird25-weightedblend-0-88](notebooks/votes_03_kumarandatascientist-bird25-weightedblend-0-88/bird25-weightedblend-0-88.ipynb)
- [votes_04_myso1987-birdclef2025-sound-event-visualisations](notebooks/votes_04_myso1987-birdclef2025-sound-event-visualisations/birdclef2025-sound-event-visualisations.ipynb)
- [votes_05_kadircandrisolu-transforming-audio-to-mel-spec-birdclef-25](notebooks/votes_05_kadircandrisolu-transforming-audio-to-mel-spec-birdclef-25/transforming-audio-to-mel-spec-birdclef-25.ipynb)
- [votes_06_hideyukizushi-bird25-nfnet-convnextv2-weightedblend-lb-860](notebooks/votes_06_hideyukizushi-bird25-nfnet-convnextv2-weightedblend-lb-860/bird25-nfnet-convnextv2-weightedblend-lb-860.ipynb)
- [votes_07_hideyukizushi-bird25-onlyinf-v2-s-focallossbce-cv-962-lb-829](notebooks/votes_07_hideyukizushi-bird25-onlyinf-v2-s-focallossbce-cv-962-lb-829/bird25-onlyinf-v2-s-focallossbce-cv-962-lb-829.ipynb)
- [votes_08_kumarandatascientist-lb-0-804-efficientnet-b0-pytorch-pipeline](notebooks/votes_08_kumarandatascientist-lb-0-804-efficientnet-b0-pytorch-pipeline/lb-0-804-efficientnet-b0-pytorch-pipeline.ipynb)
- [votes_09_kumarandatascientist-bird25-onlyin-lb-834-changed-cfg](notebooks/votes_09_kumarandatascientist-bird25-onlyin-lb-834-changed-cfg/bird25-onlyin-lb-834-changed-cfg.ipynb)
- [votes_10_myso1987-post-processing-with-power-adjustment-for-low-rank](notebooks/votes_10_myso1987-post-processing-with-power-adjustment-for-low-rank/post-processing-with-power-adjustment-for-low-rank.ipynb)

The top-voted notebooks primarily focus on end-to-end inference pipelines and baseline training workflows for audio classification, emphasizing the conversion of raw bird recordings into fixed-size mel spectrograms. They heavily leverage pre-trained CNN architectures like EfficientNet, NFNet, and ConvNeXt, combined with test-time augmentation, temporal smoothing, and weighted model blending to boost leaderboard performance. While most entries prioritize inference and post-processing, a few provide foundational training recipes and diagnostic visualization tools for debugging model behavior.
