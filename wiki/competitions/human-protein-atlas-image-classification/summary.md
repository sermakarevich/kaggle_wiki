# Human Protein Atlas Image Classification (2018)

**Modality:** image · **Task:** classification · **Metric:** f1 · **Domain:** bioimaging · **Prize:** $37,000 · **Teams:** 2,160

The competition required multi-label classification of organelles from high-resolution fluorescence microscopy images, presenting challenges of extreme class imbalance and subtle visual distinctions. Winning solutions utilized diverse CNN ensembles and focused heavily on pragmatic post-processing and robust validation splitting techniques. The most critical insight was that achieving stable performance required aligning loss functions directly with the macro F1 metric and prioritizing validation stability over architectural novelty.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [bioimaging](../../by_domain/bioimaging.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_12](solutions/rank_12/solution.md)

The HPA v18 competition focused on multi-label organelle classification from high-resolution fluorescence microscopy images, characterized by extreme class imbalance, distribution shifts, and subtle visual distinctions between biologically similar structures. Winning approaches consistently prioritized validation stability through rigorous duplicate removal, label ratio calibration, and adversarial or antibody-ID splits over architectural complexity. Top solutions leveraged diverse CNN ensembles, metric learning corrections, and pragmatic post-processing techniques rather than novel network designs to secure leaderboard gains.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_allunia-protein-atlas-exploration-and-baseline](notebooks/votes_01_allunia-protein-atlas-exploration-and-baseline/protein-atlas-exploration-and-baseline.ipynb)
- [votes_02_iafoss-pretrained-resnet34-with-rgby-0-460-public-lb](notebooks/votes_02_iafoss-pretrained-resnet34-with-rgby-0-460-public-lb/pretrained-resnet34-with-rgby-0-460-public-lb.ipynb)
- [votes_03_byrachonok-pretrained-inceptionresnetv2-base-classifier](notebooks/votes_03_byrachonok-pretrained-inceptionresnetv2-base-classifier/pretrained-inceptionresnetv2-base-classifier.ipynb)
- [votes_04_rejpalcz-cnn-128x128x4-keras-from-scratch-lb-0-328](notebooks/votes_04_rejpalcz-cnn-128x128x4-keras-from-scratch-lb-0-328/cnn-128x128x4-keras-from-scratch-lb-0-328.ipynb)
- [votes_05_rejpalcz-best-loss-function-for-f1-score-metric](notebooks/votes_05_rejpalcz-best-loss-function-for-f1-score-metric/best-loss-function-for-f1-score-metric.ipynb)
- [votes_06_jschnab-exploring-the-human-protein-atlas-images](notebooks/votes_06_jschnab-exploring-the-human-protein-atlas-images/exploring-the-human-protein-atlas-images.ipynb)
- [votes_08_allunia-uncover-target-correlations-with-bernoulli-mixture](notebooks/votes_08_allunia-uncover-target-correlations-with-bernoulli-mixture/uncover-target-correlations-with-bernoulli-mixture.ipynb)
- [votes_09_zhugds-resnet34-with-rgby-fast-ai-fork](notebooks/votes_09_zhugds-resnet34-with-rgby-fast-ai-fork/resnet34-with-rgby-fast-ai-fork.ipynb)
- [votes_10_liucong12601-mlchapter2](notebooks/votes_10_liucong12601-mlchapter2/mlchapter2.ipynb)

The community's top-voted notebooks primarily establish multilabel classification baselines for the Human Protein Atlas competition, leveraging pretrained CNNs (ResNet-34, InceptionV3/ResNetV2) and custom architectures adapted for 4-channel RGBY microscopy inputs. They extensively address severe class imbalance through techniques like Focal Loss, differential learning rates, and per-class threshold optimization, while also exploring target correlations via EDA and mixture models. Key takeaways emphasize aligning loss functions with macro F1 metrics, stabilizing training with custom data generators, and effectively handling non-standard multi-channel inputs.
