# MLSP 2013 Bird Classification Challenge (2013)

**Modality:** audio · **Task:** classification · **Metric:** auc · **Domain:** bioacoustics · **Prize:** $1,800 · **Teams:** 79

This bioacoustics challenge required classifying bird species from raw audio recordings. Approaches focused on extracting hand-crafted acoustic features, such as MFCCs, chroma, and spectral statistics, before applying models ranging from traditional machine learning to deep neural networks. The most critical technical insight is the necessity of robust feature engineering and advanced data augmentation to capture subtle, species-specific vocal characteristics.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [bioacoustics](../../by_domain/bioacoustics.md) · [2013](../../by_year/2013.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_shreyasajal-birdclef-librosa-audio-feature-extraction](notebooks/votes_01_shreyasajal-birdclef-librosa-audio-feature-extraction/birdclef-librosa-audio-feature-extraction.ipynb)
- [votes_02_shreyasajal-audio-albumentations-torchaudio-audiomentations](notebooks/votes_02_shreyasajal-audio-albumentations-torchaudio-audiomentations/audio-albumentations-torchaudio-audiomentations.ipynb)
- [votes_03_sagniksanyal-birdclef-2022-torchaudio-audiomentations-skimpy](notebooks/votes_03_sagniksanyal-birdclef-2022-torchaudio-audiomentations-skimpy/birdclef-2022-torchaudio-audiomentations-skimpy.ipynb)
- [votes_04_titankinansalaatsa-mlsp-2013-bird-classification-challenge-1301180283](notebooks/votes_04_titankinansalaatsa-mlsp-2013-bird-classification-challenge-1301180283/mlsp-2013-bird-classification-challenge-1301180283.ipynb)
- [votes_05_rsinda-notebookbc251977e7](notebooks/votes_05_rsinda-notebookbc251977e7/notebookbc251977e7.ipynb)
- [votes_06_muhammadzubairkhan92-birdclef-2021-librosa-audio-feature-extraction](notebooks/votes_06_muhammadzubairkhan92-birdclef-2021-librosa-audio-feature-extraction/birdclef-2021-librosa-audio-feature-extraction.ipynb)

The community's top-voted notebooks primarily focus on educational tutorials for audio signal processing and augmentation, alongside practical baseline pipelines for bioacoustic classification. They emphasize extracting hand-crafted acoustic features (MFCCs, chroma, spectral statistics) and applying waveform/spectrogram transforms using libraries like librosa, torchaudio, and audiomentations. A subset of entries also demonstrates baseline modeling strategies combining these features with traditional ML classifiers and semi-supervised techniques like pseudo-labeling.
