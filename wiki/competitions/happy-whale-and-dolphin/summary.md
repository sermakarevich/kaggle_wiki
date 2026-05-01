# Happywhale - Whale and Dolphin Identification (2022)

**Modality:** image · **Task:** classification · **Metric:** map · **Domain:** animal_identification · **Prize:** $25,000 · **Teams:** 1,588

This competition required classifying and identifying individual whales and dolphins from images, necessitating robust handling of extreme class imbalance and varying viewing angles. Winning solutions centered on ensembling EfficientNet backbones with ArcFace loss and dynamic margins, combined with aggressive data augmentation and bounding box cropping. The most critical technical insight was leveraging metric learning combined with KNN cosine similarity on extracted embeddings to achieve fine-grained individual identification.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [animal_identification](../../by_domain/animal_identification.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_xx_310119](solutions/rank_xx_310119/solution.md)

This whale identification competition focused on recognizing individual whales and their species from images, requiring robust handling of extreme class imbalance and varying camera angles. Winning approaches centered on ensembling EfficientNet and EfficientNetV2 backbones with sub-center ArcFace loss and dynamic margins, combined with extensive bounding box cropping and Albumentations augmentations. Post-processing strategies heavily relied on KNN cosine similarity, raw logit averaging, and multiple rounds of pseudo-labeling to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ks2019-happywhale-arcface-baseline-tpu](notebooks/votes_01_ks2019-happywhale-arcface-baseline-tpu/happywhale-arcface-baseline-tpu.ipynb)
- [votes_02_debarshichanda-pytorch-arcface-gem-pooling-starter](notebooks/votes_02_debarshichanda-pytorch-arcface-gem-pooling-starter/pytorch-arcface-gem-pooling-starter.ipynb)
- [votes_03_aikhmelnytskyy-happywhale-arcface-baseline-eff7-tpu-768-inference](notebooks/votes_03_aikhmelnytskyy-happywhale-arcface-baseline-eff7-tpu-768-inference/happywhale-arcface-baseline-eff7-tpu-768-inference.ipynb)
- [votes_04_clemchris-pytorch-backfin-convnext-arcface](notebooks/votes_04_clemchris-pytorch-backfin-convnext-arcface/pytorch-backfin-convnext-arcface.ipynb)
- [votes_05_aikhmelnytskyy-happywhale-effnet-b7-fork-with-detic-training](notebooks/votes_05_aikhmelnytskyy-happywhale-effnet-b7-fork-with-detic-training/happywhale-effnet-b7-fork-with-detic-training.ipynb)
- [votes_06_remekkinas-remove-background-salient-object-detection](notebooks/votes_06_remekkinas-remove-background-salient-object-detection/remove-background-salient-object-detection.ipynb)
- [votes_07_yamsam-simple-ensemble-of-public-best-kernels](notebooks/votes_07_yamsam-simple-ensemble-of-public-best-kernels/simple-ensemble-of-public-best-kernels.ipynb)
- [votes_08_aikhmelnytskyy-happywhale-arcface-baseline-eff-net-kfold5-0-652](notebooks/votes_08_aikhmelnytskyy-happywhale-arcface-baseline-eff-net-kfold5-0-652/happywhale-arcface-baseline-eff-net-kfold5-0-652.ipynb)
- [votes_09_librauee-arcfaceeffb6inferbaseline](notebooks/votes_09_librauee-arcfaceeffb6inferbaseline/arcfaceeffb6inferbaseline.ipynb)
- [votes_10_danpresil1-segment-anything-model-sam-prompt-examples](notebooks/votes_10_danpresil1-segment-anything-model-sam-prompt-examples/segment-anything-model-sam-prompt-examples.ipynb)

The community's top-voted notebooks predominantly focus on metric learning baselines using ArcFace loss with EfficientNet backbones, leveraging KNN inference on extracted embeddings to handle fine-grained individual identification. They consistently address the 'new_individual' class imbalance through threshold tuning and demonstrate ensemble strategies that average embeddings or weight submission scores. Additionally, several notebooks explore auxiliary techniques like GeM pooling, background removal with U2-Net/SAM, and post-processing ensembling to boost leaderboard performance.
