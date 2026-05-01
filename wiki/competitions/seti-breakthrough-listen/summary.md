# SETI Breakthrough Listen - E.T. Signal Search (2021)

**Modality:** time_series · **Task:** classification · **Metric:** auc · **Domain:** astronomy · **Prize:** $15,000 · **Teams:** 768

This competition required classifying faint extraterrestrial signals from noisy astronomical time-series data. Winning solutions utilized large-scale CNNs like EfficientNet and NFNet, combining multi-stage pseudo-labeling and specialized background cleaning to isolate weak signals. The critical technical insight was the necessity of iterative refinement pipelines to bridge the significant distribution shift between training and test backgrounds.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [astronomy](../../by_domain/astronomy.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_86](solutions/rank_86/solution.md)

This competition focused on detecting SETI signals in noisy astronomical cadence data, where a major challenge was bridging the significant CV/LB gap caused by distribution shifts between training and test backgrounds. Winning approaches universally leveraged large-scale EfficientNet and NFNet architectures, heavily relying on multi-stage pseudo-labeling, aggressive mixup variants, and specialized background cleaning to isolate weak signals. The top solutions converged on iterative refinement pipelines, combining high-confidence test pseudo-labels with robust regularization and targeted post-processing to align training distributions with the test set.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_yasufuminakama-seti-nfnet-l0-starter-training](notebooks/votes_01_yasufuminakama-seti-nfnet-l0-starter-training/seti-nfnet-l0-starter-training.ipynb)
- [votes_02_ttahara-rerun-seti-e-t-resnet18d-baseline](notebooks/votes_02_ttahara-rerun-seti-e-t-resnet18d-baseline/rerun-seti-e-t-resnet18d-baseline.ipynb)
- [votes_03_ihelon-signal-search-exploratory-data-analysis](notebooks/votes_03_ihelon-signal-search-exploratory-data-analysis/signal-search-exploratory-data-analysis.ipynb)
- [votes_04_awsaf49-seti-bl-channelwise-alignment-tf-tpu](notebooks/votes_04_awsaf49-seti-bl-channelwise-alignment-tf-tpu/seti-bl-channelwise-alignment-tf-tpu.ipynb)
- [votes_05_micheomaano-efficientnet-b4-mixup-cv-0-98-lb-0-97](notebooks/votes_05_micheomaano-efficientnet-b4-mixup-cv-0-98-lb-0-97/efficientnet-b4-mixup-cv-0-98-lb-0-97.ipynb)
- [votes_06_yasufuminakama-seti-nfnet-l0-starter-inference](notebooks/votes_06_yasufuminakama-seti-nfnet-l0-starter-inference/seti-nfnet-l0-starter-inference.ipynb)
- [votes_07_usharengaraju-seti-eda-baseline-tensorflow-and-tpu](notebooks/votes_07_usharengaraju-seti-eda-baseline-tensorflow-and-tpu/seti-eda-baseline-tensorflow-and-tpu.ipynb)
- [votes_08_saurabhbagchi-ensemble-for-seti-competition](notebooks/votes_08_saurabhbagchi-ensemble-for-seti-competition/ensemble-for-seti-competition.ipynb)
- [votes_09_tuckerarrants-seti-learned-image-resizing](notebooks/votes_09_tuckerarrants-seti-learned-image-resizing/seti-learned-image-resizing.ipynb)
- [votes_10_reighns-lb-0-98-cv-0-9915-forward-ensembling-technique](notebooks/votes_10_reighns-lb-0-98-cv-0-9915-forward-ensembling-technique/lb-0-98-cv-0-9915-forward-ensembling-technique.ipynb)

The community's top-voted notebooks for the SETI Breakthrough Listen competition primarily focus on establishing robust training baselines and exploratory data analysis, with a strong emphasis on adapting standard computer vision pipelines to 1D signal spectrograms. Contributors extensively leverage pre-trained CNN architectures like EfficientNet and NFNet, utilizing PyTorch and TensorFlow ecosystems alongside aggressive augmentation strategies such as MixUp and coarse dropout. Advanced techniques also emerge, including learned image resizing, greedy forward ensembling, and TFRecord-based I/O optimization to handle hardware constraints and class imbalance effectively.
