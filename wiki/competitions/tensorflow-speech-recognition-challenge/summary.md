# TensorFlow Speech Recognition Challenge (2017)

**Modality:** audio · **Task:** classification · **Metric:** accuracy · **Domain:** audio_speech · **Prize:** $25,000 · **Teams:** 1,313

This audio classification competition required distinguishing keywords from raw speech audio, presenting significant challenges due to train-test distribution shifts and variable background noise. Winning solutions utilized diverse ensembles of CNNs and RNNs, combined with aggressive data augmentation and semi-supervised pseudo-labeling to improve generalization. The most critical technical insight was the necessity of meticulous data standardization, particularly chunk-based volume normalization and knowledge distillation, to bridge the gap between training and testing environments.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [accuracy](../../by_metric/accuracy.md) · [audio_speech](../../by_domain/audio_speech.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_xx_43624](solutions/rank_xx_43624/solution.md)
- [rank_xx_46945](solutions/rank_xx_46945/solution.md)
- [rank_xx_46982](solutions/rank_xx_46982/solution.md)
- [rank_xx_46988](solutions/rank_xx_46988/solution.md)
- [rank_xx_47079](solutions/rank_xx_47079/solution.md)
- [rank_xx_47618](solutions/rank_xx_47618/solution.md)
- [rank_xx_47730](solutions/rank_xx_47730/solution.md)

This audio classification competition featured significant train-test distribution shifts, particularly regarding missing background classes and varying keyword loudness. Winning approaches consistently leveraged highly diverse ensembles of CNNs, RNNs, and gradient boosters, coupled with aggressive data augmentation and semi-supervised pseudo-labeling to bridge the gap between training and test distributions. Success hinged on meticulous data cleaning, chunk-based volume standardization, and strategic model compression techniques like knowledge distillation.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_davids1992-speech-representation-and-data-exploration](notebooks/votes_01_davids1992-speech-representation-and-data-exploration/speech-representation-and-data-exploration.ipynb)
- [votes_02_alexozerin-end-to-end-baseline-tf-estimator-lb-0-72](notebooks/votes_02_alexozerin-end-to-end-baseline-tf-estimator-lb-0-72/end-to-end-baseline-tf-estimator-lb-0-72.ipynb)
- [votes_03_aggarwalrahul-nlp-speech-recognition-model-development](notebooks/votes_03_aggarwalrahul-nlp-speech-recognition-model-development/nlp-speech-recognition-model-development.ipynb)
- [votes_04_alphasis-light-weight-cnn-lb-0-74](notebooks/votes_04_alphasis-light-weight-cnn-lb-0-74/light-weight-cnn-lb-0-74.ipynb)
- [votes_05_cvxtz-audio-data-augmentation](notebooks/votes_05_cvxtz-audio-data-augmentation/audio-data-augmentation.ipynb)
- [votes_06_kcs93023-keras-sequential-conv1d-model-classification](notebooks/votes_06_kcs93023-keras-sequential-conv1d-model-classification/keras-sequential-conv1d-model-classification.ipynb)
- [votes_07_timolee-audio-data-conversion-to-images-eda](notebooks/votes_07_timolee-audio-data-conversion-to-images-eda/audio-data-conversion-to-images-eda.ipynb)
- [votes_08_solomonk-pytorch-speech-recognition-challenge-wip](notebooks/votes_08_solomonk-pytorch-speech-recognition-challenge-wip/pytorch-speech-recognition-challenge-wip.ipynb)
- [votes_09_haqishen-augmentation-methods-for-audio](notebooks/votes_09_haqishen-augmentation-methods-for-audio/augmentation-methods-for-audio.ipynb)
- [votes_10_huseinzol05-sound-augmentation-librosa](notebooks/votes_10_huseinzol05-sound-augmentation-librosa/sound-augmentation-librosa.ipynb)

The community's top-voted notebooks primarily focus on foundational EDA, baseline CNN/Conv1D implementations, and practical audio preprocessing pipelines for speech recognition tasks. Contributors extensively demonstrate resampling raw waveforms to 8kHz, converting audio to log-spectrograms, and applying waveform-level augmentations like noise injection and time-shifting to improve model generalization. While most notebooks stick to TensorFlow/Keras or PyTorch baselines, they collectively emphasize handling variable-length audio, preventing data leakage, and leveraging standard computer vision architectures for spectral inputs.
