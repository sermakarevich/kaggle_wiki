# Humpback Whale Identification (2018)

**Modality:** image · **Task:** metric_learning · **Metric:** map · **Domain:** animal_identification · **Prize:** $25,000 · **Teams:** 2,120

The competition required few-shot and zero-shot image recognition for identifying Humpback Whales, complicated by severe class imbalance and numerous unseen identities. Winning solutions utilized metric learning with advanced losses like ArcFace or employed lightweight classification pipelines combined with extensive data augmentation. The most critical technical insight was the necessity of carefully managing the 'new_whale' threshold and mitigating overfitting through resolution scheduling and robust handling of class imbalance.

---

**Tags:** [image](../../by_modality/image.md) · [metric_learning](../../by_task/metric_learning.md) · [map](../../by_metric/map.md) · [animal_identification](../../by_domain/animal_identification.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)

The Humpback Whale Identification competition challenged participants to solve a few-shot and zero-shot image recognition problem, heavily impacted by severe class imbalance, noisy annotations, and a high proportion of unseen 'new_whale' classes. Winning approaches diverged into two main paradigms: metric learning with ArcFace/CosFace losses to optimize embedding spaces, and direct classification pipelines leveraging lightweight architectures, extensive augmentations, and novel post-processing techniques like matrix transposition and class-balance adjustments. Success ultimately hinged on carefully managing the new_whale threshold, mitigating overfitting through resolution scheduling and lightweight encoders, and strategically handling data augmentation and gradient flow.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_seesee-siamese-pretrained-0-822](notebooks/votes_01_seesee-siamese-pretrained-0-822/siamese-pretrained-0-822.ipynb)
- [votes_02_iafoss-similarity-densenet121-0-805lb-kernel-time-limit](notebooks/votes_02_iafoss-similarity-densenet121-0-805lb-kernel-time-limit/similarity-densenet121-0-805lb-kernel-time-limit.ipynb)
- [votes_03_pestipeti-keras-cnn-starter](notebooks/votes_03_pestipeti-keras-cnn-starter/keras-cnn-starter.ipynb)
- [votes_04_pestipeti-explanation-of-map5-scoring-metric](notebooks/votes_04_pestipeti-explanation-of-map5-scoring-metric/explanation-of-map5-scoring-metric.ipynb)
- [votes_05_artgor-pytorch-whale-identifier](notebooks/votes_05_artgor-pytorch-whale-identifier/pytorch-whale-identifier.ipynb)
- [votes_06_voglinio-siamese-two-pretrained-weights-0-855](notebooks/votes_06_voglinio-siamese-two-pretrained-weights-0-855/siamese-two-pretrained-weights-0-855.ipynb)
- [votes_07_ashishpatel26-triplet-loss-network-for-humpback-whale-prediction](notebooks/votes_07_ashishpatel26-triplet-loss-network-for-humpback-whale-prediction/triplet-loss-network-for-humpback-whale-prediction.ipynb)
- [votes_08_suicaokhoailang-resnet50-bounding-boxes-0-628-lb](notebooks/votes_08_suicaokhoailang-resnet50-bounding-boxes-0-628-lb/resnet50-bounding-boxes-0-628-lb.ipynb)
- [votes_09_satian-seresnext101-pytorch-starter](notebooks/votes_09_satian-seresnext101-pytorch-starter/seresnext101-pytorch-starter.ipynb)
- [votes_10_suicaokhoailang-generating-whale-bounding-boxes](notebooks/votes_10_suicaokhoailang-generating-whale-bounding-boxes/generating-whale-bounding-boxes.ipynb)

The community's top-voted notebooks primarily establish robust baseline pipelines for whale identification, heavily leveraging pretrained CNN backbones (ResNet, DenseNet, SEResNeXt) and metric learning architectures (Siamese/Triplet networks) to handle severe class imbalance and unseen identities. Authors consistently emphasize bounding box integration, anisotropy-aware preprocessing, and dynamic pair generation to stabilize training. Several notebooks also provide critical utility insights, including detailed breakdowns of the MAP@5 scoring metric and efficient bounding box generation workflows.
