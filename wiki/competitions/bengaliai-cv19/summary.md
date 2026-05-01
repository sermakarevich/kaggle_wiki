# Bengali.AI Handwritten Grapheme Classification (2019)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** handwriting_recognition · **Prize:** $10,000 · **Teams:** 2,059

The competition focused on zero-shot grapheme recognition for Bengali handwriting, requiring models to classify unseen character combinations. Winning approaches leveraged advanced techniques such as CycleGAN for synthetic data generation, ArcFace for seen/unseen routing, and component decomposition. The most critical technical insight was the necessity of sophisticated data augmentation and distribution-based post-processing to stabilize performance between cross-validation and the final leaderboard.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [handwriting_recognition](../../by_domain/handwriting_recognition.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_xx_136030](solutions/rank_xx_136030/solution.md)

The Bengali AI CV19 competition focused on zero-shot grapheme recognition, where top solutions addressed the challenge of unseen grapheme combinations through diverse strategies such as CycleGAN-based synthetic data generation, ArcFace-driven seen/unseen routing, and component decomposition. Winning approaches heavily emphasized data augmentation innovations, distribution-based post-processing, and architectural tweaks like sSE pooling to bridge the gap between cross-validation and leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kaushal2896-bengali-graphemes-starter-eda-multi-output-cnn](notebooks/votes_01_kaushal2896-bengali-graphemes-starter-eda-multi-output-cnn/bengali-graphemes-starter-eda-multi-output-cnn.ipynb)
- [votes_02_corochann-bengali-seresnext-prediction-with-pytorch](notebooks/votes_02_corochann-bengali-seresnext-prediction-with-pytorch/bengali-seresnext-prediction-with-pytorch.ipynb)
- [votes_03_iafoss-image-preprocessing-128x128](notebooks/votes_03_iafoss-image-preprocessing-128x128/image-preprocessing-128x128.ipynb)
- [votes_04_corochann-bengali-seresnext-training-with-pytorch](notebooks/votes_04_corochann-bengali-seresnext-training-with-pytorch/bengali-seresnext-training-with-pytorch.ipynb)
- [votes_05_rsmits-keras-efficientnet-b3-training-inference](notebooks/votes_05_rsmits-keras-efficientnet-b3-training-inference/keras-efficientnet-b3-training-inference.ipynb)
- [votes_06_iafoss-grapheme-fast-ai-starter-lb-0-964](notebooks/votes_06_iafoss-grapheme-fast-ai-starter-lb-0-964/grapheme-fast-ai-starter-lb-0-964.ipynb)
- [votes_07_h030162-version1-0-9696](notebooks/votes_07_h030162-version1-0-9696/version1-0-9696.ipynb)
- [votes_08_cdeotte-how-to-compete-with-gpus-workshop](notebooks/votes_08_cdeotte-how-to-compete-with-gpus-workshop/how-to-compete-with-gpus-workshop.ipynb)
- [votes_09_iafoss-grapheme-fast-ai-starter-inference](notebooks/votes_09_iafoss-grapheme-fast-ai-starter-inference/grapheme-fast-ai-starter-inference.ipynb)
- [votes_10_khoongweihao-resnet-34-pytorch-starter-kit](notebooks/votes_10_khoongweihao-resnet-34-pytorch-starter-kit/resnet-34-pytorch-starter-kit.ipynb)

The community's top-voted notebooks for the Bengali Handwritten Grapheme Classification competition primarily focus on multi-task learning pipelines, efficient data preprocessing, and robust inference strategies. Contributors extensively utilize architectures like SEResNeXt, EfficientNet, DenseNet, and ResNet, often adapting them for single-channel inputs and hierarchical linguistic targets. Common themes include memory-efficient data ingestion, custom augmentation techniques, and probability-based ensembling to maximize macro recall scores.
