# HMS - Harmful Brain Activity Classification  (2024)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** healthcare · **Prize:** $50,000 · **Teams:** 2,767

This competition required classifying harmful brain activity from EEG signals, utilizing a tabular modality with KL Divergence as the metric. Winning solutions combined rigorous signal preprocessing, integrating both raw waveforms and derived spectral representations using diverse architectures like CNNs and Transformers. The most critical technical insight is the necessity of robust, leakage-free validation schemes (e.g., GroupKFold) and advanced ensembling to stabilize predictions against noisy labels and distribution shifts.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [healthcare](../../by_domain/healthcare.md) · [2024](../../by_year/2024.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [audio-libs](../../by_framework_family/audio-libs.md) · [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_08](solutions/rank_08/solution.md)

This competition focused on classifying harmful brain activity from EEG signals, where top solutions prioritized rigorous signal preprocessing and the strategic combination of raw waveforms with spectral representations. Winning approaches consistently leveraged diverse architectures—including 1D/2D/3D CNNs and Transformers—paired with robust validation schemes and advanced ensembling techniques to mitigate distribution shifts and noisy annotator labels.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_awsaf49-hms-hbac-kerascv-starter-notebook](notebooks/votes_01_awsaf49-hms-hbac-kerascv-starter-notebook/hms-hbac-kerascv-starter-notebook.ipynb)
- [votes_02_cdeotte-efficientnetb0-starter-lb-0-43](notebooks/votes_02_cdeotte-efficientnetb0-starter-lb-0-43/efficientnetb0-starter-lb-0-43.ipynb)
- [votes_03_nartaa-features-head-starter](notebooks/votes_03_nartaa-features-head-starter/features-head-starter.ipynb)
- [votes_04_cdeotte-how-to-make-spectrogram-from-eeg](notebooks/votes_04_cdeotte-how-to-make-spectrogram-from-eeg/how-to-make-spectrogram-from-eeg.ipynb)
- [votes_05_cdeotte-catboost-starter-lb-0-60](notebooks/votes_05_cdeotte-catboost-starter-lb-0-60/catboost-starter-lb-0-60.ipynb)
- [votes_06_majiaqi111-there-model-ensemble-lb-0-3](notebooks/votes_06_majiaqi111-there-model-ensemble-lb-0-3/there-model-ensemble-lb-0-3.ipynb)
- [votes_07_cdeotte-wavenet-starter-lb-0-52](notebooks/votes_07_cdeotte-wavenet-starter-lb-0-52/wavenet-starter-lb-0-52.ipynb)
- [votes_08_alejopaullier-hms-efficientnetb0-pytorch-train](notebooks/votes_08_alejopaullier-hms-efficientnetb0-pytorch-train/hms-efficientnetb0-pytorch-train.ipynb)
- [votes_09_cody11null-quick-ensemble](notebooks/votes_09_cody11null-quick-ensemble/quick-ensemble.ipynb)
- [votes_10_cody11null-diversity-ensemble](notebooks/votes_10_cody11null-diversity-ensemble/diversity-ensemble.ipynb)

The community's top-voted notebooks primarily focus on building robust baseline pipelines for EEG spectrogram and raw signal classification, heavily leveraging KL Divergence loss to handle multi-label probability targets. They extensively cover feature engineering techniques such as montage channel differences, mel spectrogram generation, and statistical window aggregations, while utilizing architectures like EfficientNet variants, WaveNet, and ResNet1D-GRU. A strong emphasis is placed on leakage-free validation via GroupKFold and strategic ensembling across diverse modalities and architectures to maximize leaderboard performance.
