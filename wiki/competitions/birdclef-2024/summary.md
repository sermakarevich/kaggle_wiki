# BirdCLEF 2024 (2024)

**Modality:** audio · **Task:** classification · **Metric:** other · **Domain:** bioacoustics · **Prize:** $50,000 · **Teams:** 974

BirdCLEF 2024 required multi-label classification of bird vocalizations from raw audio, necessitating robust handling of domain shift and variable input lengths. Top solutions utilized efficient CNN backbones combined with iterative pseudo-labeling and extensive data augmentation. The most critical insight was that robust inference pipelines, careful validation, and post-processing techniques often outperformed complex architectural modifications.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [bioacoustics](../../by_domain/bioacoustics.md) · [2024](../../by_year/2024.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)

BirdCLEF 2024 focused on multi-label bird vocalization classification from raw audio and soundscapes, with top solutions converging on efficient CNN backbones, iterative pseudo-labeling of unlabeled test data, and careful handling of domain shifts between training and inference. Winning approaches prioritized robust validation strategies, heavy data augmentation, and post-processing techniques like temporal smoothing and confidence-based filtering over complex architectural changes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_awsaf49-birdclef24-kerascv-starter-train](notebooks/votes_01_awsaf49-birdclef24-kerascv-starter-train/birdclef24-kerascv-starter-train.ipynb)
- [votes_02_awsaf49-birdclef24-kerascv-starter-infer](notebooks/votes_02_awsaf49-birdclef24-kerascv-starter-infer/birdclef24-kerascv-starter-infer.ipynb)
- [votes_03_salmanahmedtamu-new-torch-jit-submission-nf](notebooks/votes_03_salmanahmedtamu-new-torch-jit-submission-nf/new-torch-jit-submission-nf.ipynb)
- [votes_04_salmanahmedtamu-training-0-65-0-66](notebooks/votes_04_salmanahmedtamu-training-0-65-0-66/training-0-65-0-66.ipynb)
- [votes_05_aikhmelnytskyy-birdclef24-pretraining-is-all-you-need-infer](notebooks/votes_05_aikhmelnytskyy-birdclef24-pretraining-is-all-you-need-infer/birdclef24-pretraining-is-all-you-need-infer.ipynb)
- [votes_06_satyaprakashshukl-birdclef-prediction-analysis](notebooks/votes_06_satyaprakashshukl-birdclef-prediction-analysis/birdclef-prediction-analysis.ipynb)
- [votes_07_zijiangyang1116-birdclef-24-efficientnetb0-pytorch-train](notebooks/votes_07_zijiangyang1116-birdclef-24-efficientnetb0-pytorch-train/birdclef-24-efficientnetb0-pytorch-train.ipynb)
- [votes_08_jefersonpazze-eda-baseline-birdclef-2024](notebooks/votes_08_jefersonpazze-eda-baseline-birdclef-2024/eda-baseline-birdclef-2024.ipynb)
- [votes_09_ashokkumarbibbab-birds-classification-in-rfc-model-accuracy-87](notebooks/votes_09_ashokkumarbibbab-birds-classification-in-rfc-model-accuracy-87/birds-classification-in-rfc-model-accuracy-87.ipynb)
- [votes_10_zijiangyang1116-birdclef-24-efficientnetb0-pytorch-inference](notebooks/votes_10_zijiangyang1116-birdclef-24-efficientnetb0-pytorch-inference/birdclef-24-efficientnetb0-pytorch-inference.ipynb)

The community's top-voted notebooks for BirdCLEF 2024 primarily focus on inference pipelines and baseline implementations, with a strong emphasis on converting raw audio into mel-spectrograms to leverage pretrained computer vision backbones like EfficientNet and NFNet. Contributors extensively utilize transfer learning, custom augmentation strategies, and framework-agnostic preprocessing to handle variable-length audio recordings. Key technical themes include GPU-accelerated feature extraction, multi-label classification techniques, and robust cross-validation or holdout evaluation strategies.
