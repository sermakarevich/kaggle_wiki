# Google Landmark Recognition 2020 (2020)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** landmark_recognition · **Prize:** $25,000 · **Teams:** 736

The competition required large-scale image retrieval and classification of global landmarks, necessitating robust feature discrimination across diverse visual data. Winning solutions centered on metric learning using global image descriptors, combining progressive resolution training with advanced margin-based losses like ArcFace. The most critical technical insight was the shift from local feature matching to embedding-based retrieval, where performance relied on generating highly discriminative feature vectors for subsequent similarity search.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [landmark_recognition](../../by_domain/landmark_recognition.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_xx_170989](solutions/rank_xx_170989/solution.md)
- [rank_xx_200506](solutions/rank_xx_200506/solution.md)

The Google Landmark Recognition competition centers on large-scale image retrieval and recognition, where top solutions heavily rely on metric learning with global image descriptors rather than local feature matching. Winning approaches consistently combine progressive resolution training, advanced margin-based loss functions (like ArcFace and Sub-center ArcFace), and strategic candidate pool expansion to handle extreme class imbalance and non-landmark noise. Final performance is typically driven by sophisticated post-processing pipelines that blend cosine similarity neighbor search with learned or rule-based re-ranking, followed by carefully weighted ensemble aggregation.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_03_mohammedessam97-organizer-s-code-submission](notebooks/votes_03_mohammedessam97-organizer-s-code-submission/organizer-s-code-submission.ipynb)
- [votes_04_rhtsingh-pytorch-training-inference-efficientnet-baseline](notebooks/votes_04_rhtsingh-pytorch-training-inference-efficientnet-baseline/pytorch-training-inference-efficientnet-baseline.ipynb)
- [votes_05_ragnar123-efficientnetb3-data-pipeline-and-model](notebooks/votes_05_ragnar123-efficientnetb3-data-pipeline-and-model/efficientnetb3-data-pipeline-and-model.ipynb)
- [votes_06_amanacden-baseline-ransac-hyperparameter-tuning-1](notebooks/votes_06_amanacden-baseline-ransac-hyperparameter-tuning-1/baseline-ransac-hyperparameter-tuning-1.ipynb)
- [votes_07_ks2019-stratified-tfrecords-training-pipeline](notebooks/votes_07_ks2019-stratified-tfrecords-training-pipeline/stratified-tfrecords-training-pipeline.ipynb)
- [votes_08_chankhavu-keras-layers-arcface-cosface-adacos](notebooks/votes_08_chankhavu-keras-layers-arcface-cosface-adacos/keras-layers-arcface-cosface-adacos.ipynb)
- [votes_10_akensert-glrec-resnet50-arcface-tf2-2](notebooks/votes_10_akensert-glrec-resnet50-arcface-tf2-2/glrec-resnet50-arcface-tf2-2.ipynb)

The community's top-voted notebooks primarily focus on retrieval-based baselines leveraging pre-trained DELG models combined with RANSAC geometric verification, alongside training pipelines that utilize metric learning architectures like EfficientNet and ResNet with ArcFace losses. Many contributions emphasize efficient large-scale data handling through TFRecords and stratified sampling, while others provide educational implementations of advanced margin losses and custom augmentation strategies. Together, these approaches highlight the shift from direct classification to embedding-based retrieval and feature discrimination for large-scale landmark recognition.
