# BirdCLEF 2022 (2022)

**Modality:** audio · **Task:** classification · **Metric:** other · **Domain:** bioacoustics · **Prize:** $10,000 · **Teams:** 801

BirdCLEF 2022 required audio-based classification and sound event detection for bird species, dealing with severe class imbalance and noisy data. Winning solutions utilized multi-stage pipelines combining extensive audio augmentations, specialized loss functions, and robust post-processing techniques. The most critical insight was that success hinged on meticulous data curation and pipeline robustness rather than novel model architecture.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [bioacoustics](../../by_domain/bioacoustics.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_xx_307842](solutions/rank_xx_307842/solution.md)
- [rank_xx_310741](solutions/rank_xx_310741/solution.md)
- [rank_xx_318081](solutions/rank_xx_318081/solution.md)

The BirdCLEF competitions focused on audio-based bird species classification and sound event detection, characterized by severe class imbalance, noisy test distributions, and a heavy reliance on weakly-labeled external data. Winning approaches consistently combined multi-stage training pipelines, extensive audio/spectrogram augmentations, and specialized post-processing techniques like per-bird threshold tuning and temporal smoothing. Success was driven less by architectural novelty and more by careful data curation, strategic model/loss pairing per class size, and robust ensemble blending.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_awsaf49-birdclef23-pretraining-is-all-you-need-train](notebooks/votes_01_awsaf49-birdclef23-pretraining-is-all-you-need-train/birdclef23-pretraining-is-all-you-need-train.ipynb)
- [votes_02_kaerunantoka-birdclef2022-ex005-f0-infer](notebooks/votes_02_kaerunantoka-birdclef2022-ex005-f0-infer/birdclef2022-ex005-f0-infer.ipynb)
- [votes_03_shreyasajal-birdclef-librosa-audio-feature-extraction](notebooks/votes_03_shreyasajal-birdclef-librosa-audio-feature-extraction/birdclef-librosa-audio-feature-extraction.ipynb)
- [votes_04_tattaka-birdclef2022-submission-baseline](notebooks/votes_04_tattaka-birdclef2022-submission-baseline/birdclef2022-submission-baseline.ipynb)
- [votes_05_julian3833-birdclef-21-2nd-place-model-submit-0-66](notebooks/votes_05_julian3833-birdclef-21-2nd-place-model-submit-0-66/birdclef-21-2nd-place-model-submit-0-66.ipynb)
- [votes_06_kaerunantoka-birdclef2022-use-2nd-label-f0](notebooks/votes_06_kaerunantoka-birdclef2022-use-2nd-label-f0/birdclef2022-use-2nd-label-f0.ipynb)
- [votes_07_utcarshagrawal-birdclef-audio-pytorch-tutorial](notebooks/votes_07_utcarshagrawal-birdclef-audio-pytorch-tutorial/birdclef-audio-pytorch-tutorial.ipynb)
- [votes_08_hasanbasriakcay-birdclef22-eda-noise-reduction](notebooks/votes_08_hasanbasriakcay-birdclef22-eda-noise-reduction/birdclef22-eda-noise-reduction.ipynb)
- [votes_09_marchworks-birdclef2022-ssast](notebooks/votes_09_marchworks-birdclef2022-ssast/birdclef2022-ssast.ipynb)
- [votes_10_jirkaborovec-birdclef-lightning-flash-inference](notebooks/votes_10_jirkaborovec-birdclef-lightning-flash-inference/birdclef-lightning-flash-inference.ipynb)

The top-voted notebooks collectively cover end-to-end audio classification pipelines for BirdCLEF, ranging from metadata EDA and signal processing to training baselines and inference optimization. Key themes include converting raw audio into mel-spectrograms or Fbank features, leveraging domain-specific pretraining, and adapting vision architectures (CNNs and Transformers) for multi-label bird detection. Notable tricks involve rating-weighted mixup, FFT-based noise reduction, and efficient GPU/TPU offloading for spectrogram generation.
