# Deepfake Detection Challenge (2019)

**Modality:** video · **Task:** classification · **Metric:** logloss · **Domain:** deepfake_detection · **Prize:** $1,000,000 · **Teams:** 2,265

The Deepfake Detection Challenge required classifying manipulated video content by analyzing facial regions across time. Winning solutions utilized frame-by-frame classification with EfficientNet backbones, incorporating extensive domain-specific augmentations and robust ensemble averaging. The most critical technical insight was the necessity of mitigating train-test distribution shifts and focusing on subtle blending artifacts rather than general video features.

---

**Tags:** [video](../../by_modality/video.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [deepfake_detection](../../by_domain/deepfake_detection.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_1089](solutions/rank_1089/solution.md)

The Deepfake Detection Challenge focused on identifying manipulated video content by leveraging frame-level and temporal analysis of facial regions. Winning approaches predominantly relied on frame-by-frame classification using EfficientNet backbones, extensive domain-specific augmentations to force learning of blending artifacts, and robust ensemble strategies that averaged predictions across multiple models and video frames. A recurring theme across top solutions was the critical importance of addressing train-test distribution shifts through careful validation splitting, conservative logit scaling, and tracking separate metrics for real versus fake samples.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gpreda-deepfake-starter-kit](notebooks/votes_01_gpreda-deepfake-starter-kit/deepfake-starter-kit.ipynb)
- [votes_02_robikscube-kaggle-deepfake-detection-introduction](notebooks/votes_02_robikscube-kaggle-deepfake-detection-introduction/kaggle-deepfake-detection-introduction.ipynb)
- [votes_03_timesler-facial-recognition-model-in-pytorch](notebooks/votes_03_timesler-facial-recognition-model-in-pytorch/facial-recognition-model-in-pytorch.ipynb)
- [votes_04_humananalog-inference-demo](notebooks/votes_04_humananalog-inference-demo/inference-demo.ipynb)
- [votes_05_krooz0-deep-fake-detection-on-images-and-videos](notebooks/votes_05_krooz0-deep-fake-detection-on-images-and-videos/deep-fake-detection-on-images-and-videos.ipynb)
- [votes_06_timesler-guide-to-mtcnn-in-facenet-pytorch](notebooks/votes_06_timesler-guide-to-mtcnn-in-facenet-pytorch/guide-to-mtcnn-in-facenet-pytorch.ipynb)
- [votes_07_robikscube-faceforensics-baseline-dlib-no-internet](notebooks/votes_07_robikscube-faceforensics-baseline-dlib-no-internet/faceforensics-baseline-dlib-no-internet.ipynb)
- [votes_08_unkownhihi-dfdc-lrcn-inference](notebooks/votes_08_unkownhihi-dfdc-lrcn-inference/dfdc-lrcn-inference.ipynb)
- [votes_09_unkownhihi-starter-kernel-with-cnn-model-ll-lb-0-69235](notebooks/votes_09_unkownhihi-starter-kernel-with-cnn-model-ll-lb-0-69235/starter-kernel-with-cnn-model-ll-lb-0-69235.ipynb)
- [votes_10_khoongweihao-xception-resnext-ensemble-inference](notebooks/votes_10_khoongweihao-xception-resnext-ensemble-inference/xception-resnext-ensemble-inference.ipynb)

The community's top-voted notebooks for the DeepFake Detection Challenge span foundational exploratory data analysis, practical inference pipelines, and baseline model implementations. They heavily emphasize face detection and cropping techniques, temporal aggregation strategies, and the critical handling of severe class imbalance and train-test distribution shifts. While many focus on straightforward CNN and sequence-based architectures, a recurring theme is the use of pretrained facial recognition models and frame-level feature extraction to establish strong, reproducible baselines.
