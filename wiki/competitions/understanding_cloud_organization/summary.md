# Understanding Clouds from Satellite Images (2019)

**Modality:** image · **Task:** segmentation · **Metric:** dice · **Domain:** atmospheric_science · **Prize:** $10,000 · **Teams:** 1,531

The competition required segmenting and classifying cloud features from satellite images using a Dice metric. Top solutions utilized hybrid pipelines combining multi-task learning and task decoupling to jointly optimize segmentation masks and classification probabilities. The most critical insight was that robust ensemble techniques and careful post-processing, such as geometric filtering and thresholding, were more impactful than complex single-model architectures.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [dice](../../by_metric/dice.md) · [atmospheric_science](../../by_domain/atmospheric_science.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_48](solutions/rank_48/solution.md)
- [rank_55](solutions/rank_55/solution.md)

This competition focused on cloud segmentation and classification from satellite imagery, where top performers consistently moved beyond single-model approaches to hybrid pipelines that jointly optimize segmentation masks and classification probabilities. Winning strategies heavily leveraged task decoupling, multi-task learning, and strategic post-processing to filter false positives and stabilize cross-validation to leaderboard correlation. Ultimately, success relied on balancing model diversity, careful loss weighting, and robust ensemble techniques rather than relying on complex architectures alone.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_artgor-segmentation-in-pytorch-using-convenient-tools](notebooks/votes_01_artgor-segmentation-in-pytorch-using-convenient-tools/segmentation-in-pytorch-using-convenient-tools.ipynb)
- [votes_02_mobassir-keras-efficientnetb2-for-classifying-cloud](notebooks/votes_02_mobassir-keras-efficientnetb2-for-classifying-cloud/keras-efficientnetb2-for-classifying-cloud.ipynb)
- [votes_03_dhananjay3-image-segmentation-from-scratch-in-pytorch](notebooks/votes_03_dhananjay3-image-segmentation-from-scratch-in-pytorch/image-segmentation-from-scratch-in-pytorch.ipynb)
- [votes_04_xhlulu-satellite-clouds-u-net-with-resnet-encoder](notebooks/votes_04_xhlulu-satellite-clouds-u-net-with-resnet-encoder/satellite-clouds-u-net-with-resnet-encoder.ipynb)
- [votes_05_samusram-cloud-classifier-for-post-processing](notebooks/votes_05_samusram-cloud-classifier-for-post-processing/cloud-classifier-for-post-processing.ipynb)
- [votes_06_ekhtiar-eda-find-me-in-the-clouds](notebooks/votes_06_ekhtiar-eda-find-me-in-the-clouds/eda-find-me-in-the-clouds.ipynb)
- [votes_07_aleksandradeis-understanding-clouds-eda](notebooks/votes_07_aleksandradeis-understanding-clouds-eda/understanding-clouds-eda.ipynb)
- [votes_08_mobassir-inceptionresnetv2-for-cloud-classifier](notebooks/votes_08_mobassir-inceptionresnetv2-for-cloud-classifier/inceptionresnetv2-for-cloud-classifier.ipynb)
- [votes_09_ratthachat-cloud-convexhull-polygon-postprocessing-no-gpu](notebooks/votes_09_ratthachat-cloud-convexhull-polygon-postprocessing-no-gpu/cloud-convexhull-polygon-postprocessing-no-gpu.ipynb)
- [votes_10_mobassir-deeplabv3-with-mobilenetv2](notebooks/votes_10_mobassir-deeplabv3-with-mobilenetv2/deeplabv3-with-mobilenetv2.ipynb)

The community's top-voted notebooks comprehensively cover exploratory data analysis of satellite imagery and RLE-encoded masks, establish baseline pipelines using U-Net, EfficientNet, DenseNet, and DeepLabv3+ for multi-label classification and semantic segmentation, and explore advanced post-processing techniques like per-class thresholding, geometric constraints, and PR-AUC monitoring to handle class imbalance and false positives.
