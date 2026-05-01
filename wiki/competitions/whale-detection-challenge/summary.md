# The Marinexplore and Cornell University Whale Detection Challenge (2013)

**Modality:** audio · **Task:** classification · **Metric:** auc · **Domain:** bioacoustics · **Prize:** $10,000 · **Teams:** 245

This bioacoustics challenge required classifying whale calls from raw audio data using an AUC metric. Successful approaches involved converting the time-series audio into visual representations, specifically mel spectrograms, and training Convolutional Neural Networks (CNNs) on these images. The most critical technical insight was the optimization of the entire pipeline, including using TFRecord formats and implementing custom loss functions to manage severe class imbalance.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [bioacoustics](../../by_domain/bioacoustics.md) · [2013](../../by_year/2013.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_diegoasuarezg-whale-detection-through-sound-analysis-w-cnn](notebooks/votes_01_diegoasuarezg-whale-detection-through-sound-analysis-w-cnn/whale-detection-through-sound-analysis-w-cnn.ipynb)
- [votes_02_diegoasuarezg-transforming-2khz-aiff-whale-audio-to-png](notebooks/votes_02_diegoasuarezg-transforming-2khz-aiff-whale-audio-to-png/transforming-2khz-aiff-whale-audio-to-png.ipynb)
- [votes_03_diegoasuarezg-wdc-255x255-tfrecord-files-generation](notebooks/votes_03_diegoasuarezg-wdc-255x255-tfrecord-files-generation/wdc-255x255-tfrecord-files-generation.ipynb)

The top-voted notebooks collectively focus on audio-to-image conversion pipelines for whale call detection, emphasizing mel spectrogram generation, TFRecord optimization for TensorFlow, and baseline CNN training. They highlight domain-specific feature extraction, efficient data loading strategies, and handling class imbalance through custom loss functions and geometric augmentations.
