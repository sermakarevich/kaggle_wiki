# Freesound Audio Tagging 2019 (2019)

**Modality:** audio · **Task:** classification · **Metric:** other · **Domain:** audio_tagging · **Prize:** $5,000 · **Teams:** 880

The competition required multi-label audio classification on the Freesound dataset, demanding models capable of identifying multiple tags simultaneously. Winning solutions utilized custom CNN architectures applied to spectrogram representations, incorporating semi-supervised learning and complex ensembling to handle label correlations. The most critical technical insight was the transformation of raw audio into log-mel or STFT spectrograms, followed by domain-specific preprocessing like axis-aware pooling.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [audio_tagging](../../by_domain/audio_tagging.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_627](solutions/rank_627/solution.md)
- [rank_xx_88153](solutions/rank_xx_88153/solution.md)
- [rank_xx_95323](solutions/rank_xx_95323/solution.md)
- [rank_xx_97834](solutions/rank_xx_97834/solution.md)

The Freesound Audio Tagging 2019 competition focused on multi-label audio classification, where top solutions leveraged a combination of custom CNN architectures, semi-supervised learning on noisy datasets, and sophisticated audio-specific augmentations. Winning approaches consistently transformed raw audio into log-mel or STFT spectrograms, applied domain-specific preprocessing like axis-aware pooling and frequency maps, and finalized predictions through complex ensembling strategies that accounted for label correlations and temporal boundaries.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_daisukelab-cnn-2d-basic-solution-powered-by-fast-ai](notebooks/votes_01_daisukelab-cnn-2d-basic-solution-powered-by-fast-ai/cnn-2d-basic-solution-powered-by-fast-ai.ipynb)
- [votes_02_mhiro2-simple-2d-cnn-classifier-with-pytorch](notebooks/votes_02_mhiro2-simple-2d-cnn-classifier-with-pytorch/simple-2d-cnn-classifier-with-pytorch.ipynb)
- [votes_03_maxwell110-beginner-s-guide-to-audio-data-2](notebooks/votes_03_maxwell110-beginner-s-guide-to-audio-data-2/beginner-s-guide-to-audio-data-2.ipynb)
- [votes_04_ratthachat-fat19-mixup-keras-on-preprocesseddata-lb632](notebooks/votes_04_ratthachat-fat19-mixup-keras-on-preprocesseddata-lb632/fat19-mixup-keras-on-preprocesseddata-lb632.ipynb)
- [votes_05_carlolepelaars-bidirectional-lstm-for-audio-labeling-with-keras](notebooks/votes_05_carlolepelaars-bidirectional-lstm-for-audio-labeling-with-keras/bidirectional-lstm-for-audio-labeling-with-keras.ipynb)
- [votes_06_peining-simple-cnn-classifier-with-pytorch](notebooks/votes_06_peining-simple-cnn-classifier-with-pytorch/simple-cnn-classifier-with-pytorch.ipynb)
- [votes_07_daisukelab-creating-fat2019-preprocessed-data](notebooks/votes_07_daisukelab-creating-fat2019-preprocessed-data/creating-fat2019-preprocessed-data.ipynb)
- [votes_08_ashishpatel26-feature-extraction-from-audio](notebooks/votes_08_ashishpatel26-feature-extraction-from-audio/feature-extraction-from-audio.ipynb)
- [votes_09_vinayaks-2d-cnn-high-score-fast-ai](notebooks/votes_09_vinayaks-2d-cnn-high-score-fast-ai/2d-cnn-high-score-fast-ai.ipynb)
- [votes_10_tanlikesmath-2d-cnn-high-score](notebooks/votes_10_tanlikesmath-2d-cnn-high-score/2d-cnn-high-score.ipynb)

The community's top-voted notebooks primarily establish baseline pipelines for multi-label audio tagging by converting raw WAV files or preprocessed mel-spectrograms into 2D image-like representations suitable for standard CNN architectures. They extensively cover data preprocessing strategies (temporal cropping, normalization, MFCC extraction), training techniques (MixUp, CoarseDropout, snapshot ensembling, and Test-Time Augmentation), and framework implementations across fastai, PyTorch, and Keras/TensorFlow. Several notebooks also serve as educational tutorials, emphasizing exploratory data analysis, feature engineering, and memory-efficient batch processing to navigate kernel constraints.
