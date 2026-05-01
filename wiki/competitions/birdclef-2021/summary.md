# BirdCLEF 2021 - Birdcall Identification (2021)

**Modality:** audio · **Task:** classification · **Metric:** f1 · **Domain:** bioacoustics · **Prize:** $5,000 · **Teams:** 816

The competition required classifying bird species and detecting non-calling periods from long audio recordings using bioacoustics. Winning solutions decoupled nocall detection from species classification, utilizing mel spectrograms processed by CNNs or Vision Transformers, and heavily relying on ensemble blending to optimize the asymmetric F-Score. The most critical technical insight is the conversion of raw audio into visual representations (spectrograms) to leverage mature, pre-trained computer vision architectures.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [bioacoustics](../../by_domain/bioacoustics.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)

The BirdCLEF 2021 competition focused on audio classification and sound event detection, requiring participants to identify bird species and detect non-calling periods from long audio recordings. Winning approaches consistently decoupled nocall detection from species classification, leveraged mel spectrograms processed by diverse CNN and Vision Transformer backbones, and relied heavily on sophisticated post-processing and ensemble blending strategies to align with the competition's asymmetric F1 metric.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_awsaf49-birdclef23-pretraining-is-all-you-need-train](notebooks/votes_01_awsaf49-birdclef23-pretraining-is-all-you-need-train/birdclef23-pretraining-is-all-you-need-train.ipynb)
- [votes_02_kneroma-clean-fast-simple-bird-identifier-inference](notebooks/votes_02_kneroma-clean-fast-simple-bird-identifier-inference/clean-fast-simple-bird-identifier-inference.ipynb)
- [votes_03_kneroma-clean-fast-simple-bird-identifier-training-colab](notebooks/votes_03_kneroma-clean-fast-simple-bird-identifier-training-colab/clean-fast-simple-bird-identifier-training-colab.ipynb)
- [votes_04_hidehisaarai1213-pytorch-training-birdclef2021-starter](notebooks/votes_04_hidehisaarai1213-pytorch-training-birdclef2021-starter/pytorch-training-birdclef2021-starter.ipynb)
- [votes_05_shreyasajal-birdclef-librosa-audio-feature-extraction](notebooks/votes_05_shreyasajal-birdclef-librosa-audio-feature-extraction/birdclef-librosa-audio-feature-extraction.ipynb)
- [votes_06_drcapa-birdclef-2021-starter](notebooks/votes_06_drcapa-birdclef-2021-starter/birdclef-2021-starter.ipynb)
- [votes_07_hidehisaarai1213-pytorch-inference-birdclef2021-starter](notebooks/votes_07_hidehisaarai1213-pytorch-inference-birdclef2021-starter/pytorch-inference-birdclef2021-starter.ipynb)
- [votes_08_kneroma-birdclef-mels-computer-public](notebooks/votes_08_kneroma-birdclef-mels-computer-public/birdclef-mels-computer-public.ipynb)
- [votes_09_stefankahl-birdclef2021-model-training](notebooks/votes_09_stefankahl-birdclef2021-model-training/birdclef2021-model-training.ipynb)
- [votes_10_majunfu-clean-fast-simple-bird-identifier](notebooks/votes_10_majunfu-clean-fast-simple-bird-identifier/clean-fast-simple-bird-identifier.ipynb)

The community's top-voted notebooks for this audio classification competition predominantly focus on efficient training pipelines, inference optimization, and educational tutorials. Contributors heavily emphasize converting raw audio into mel-spectrograms or color images to leverage pre-trained vision CNNs, alongside strategies for handling class imbalance and domain shift. Key technical themes include GPU/TPU offloading for feature extraction, RAM caching to bypass I/O bottlenecks, and the use of specialized audio augmentations like SpecAugmentation and MixUp.
