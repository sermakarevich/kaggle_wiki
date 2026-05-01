# Cornell Birdcall Identification (2020)

**Modality:** audio · **Task:** classification · **Metric:** f1 · **Domain:** wildlife_monitoring · **Prize:** $25,000 · **Teams:** 1,390

This audio classification competition required identifying bird calls despite severe train-test distribution shifts and noisy, user-generated labels. Winning solutions focused heavily on aggressive domain adaptation via targeted audio augmentations, implementing custom validation schemes, and using strategic ensembling to stabilize predictions. The most critical technical insight was recognizing that standard cross-validation was unreliable, necessitating methods to explicitly model and mitigate label noise and distribution mismatch.

---

**Tags:** [audio](../../by_modality/audio.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [wildlife_monitoring](../../by_domain/wildlife_monitoring.md) · [2020](../../by_year/2020.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_39](solutions/rank_39/solution.md)

This bird call recognition competition was defined by severe train-test distribution shifts, noisy/weak labels from user-generated content, and a critical mismatch between cross-validation scores and leaderboard performance. Winning approaches universally relied on aggressive domain adaptation through targeted audio augmentations, custom validation schemes that mimicked test conditions, and strategic ensembling or post-processing to stabilize predictions and suppress false positives.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_hidehisaarai1213-introduction-to-sound-event-detection](notebooks/votes_01_hidehisaarai1213-introduction-to-sound-event-detection/introduction-to-sound-event-detection.ipynb)
- [votes_02_andradaolteanu-birdcall-recognition-eda-and-audio-fe](notebooks/votes_02_andradaolteanu-birdcall-recognition-eda-and-audio-fe/birdcall-recognition-eda-and-audio-fe.ipynb)
- [votes_03_hidehisaarai1213-inference-pytorch-birdcall-resnet-baseline](notebooks/votes_03_hidehisaarai1213-inference-pytorch-birdcall-resnet-baseline/inference-pytorch-birdcall-resnet-baseline.ipynb)
- [votes_04_ttahara-training-birdsong-baseline-resnest50-fast](notebooks/votes_04_ttahara-training-birdsong-baseline-resnest50-fast/training-birdsong-baseline-resnest50-fast.ipynb)
- [votes_05_ttahara-inference-birdsong-baseline-resnest50-fast](notebooks/votes_05_ttahara-inference-birdsong-baseline-resnest50-fast/inference-birdsong-baseline-resnest50-fast.ipynb)
- [votes_06_awsaf49-birdclef23-pretraining-is-all-you-need-train](notebooks/votes_06_awsaf49-birdclef23-pretraining-is-all-you-need-train/birdclef23-pretraining-is-all-you-need-train.ipynb)
- [votes_07_pavansanagapati-birds-sounds-eda-spotify-urban-sound-eda](notebooks/votes_07_pavansanagapati-birds-sounds-eda-spotify-urban-sound-eda/birds-sounds-eda-spotify-urban-sound-eda.ipynb)
- [votes_08_shreyasajal-birdclef-librosa-audio-feature-extraction](notebooks/votes_08_shreyasajal-birdclef-librosa-audio-feature-extraction/birdclef-librosa-audio-feature-extraction.ipynb)
- [votes_09_hamditarek-audio-data-analysis-using-librosa](notebooks/votes_09_hamditarek-audio-data-analysis-using-librosa/audio-data-analysis-using-librosa.ipynb)
- [votes_10_parulpandey-eda-and-audio-processing-with-python](notebooks/votes_10_parulpandey-eda-and-audio-processing-with-python/eda-and-audio-processing-with-python.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis, audio feature extraction, and establishing strong baselines by converting audio clips into mel-spectrogram images for CNN-based classification. Key technical themes include adapting pre-trained vision architectures (ResNet, ResNeSt, EfficientNet, PANNs) for audio tasks, implementing weak supervision and temporal localization, and addressing dataset quirks like variable-length clips and multi-label test sets. Practitioners heavily emphasize domain-specific pretraining, GPU-accelerated preprocessing pipelines, and strategic handling of class imbalance and external data sources.
