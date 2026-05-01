# Google - Isolated Sign Language Recognition (2023)

**Modality:** video · **Task:** classification · **Metric:** custom · **Domain:** sign_language_recognition · **Prize:** $100,000 · **Teams:** 1,165

The competition required classifying isolated sign language gestures using 3D kinematic landmark sequences, demanding robust handling of variable-length temporal data. Winning solutions utilized hybrid architectures combining lightweight CNNs with Transformers, heavily augmented with temporal and geometric features. The most critical technical insight involves optimizing models for strict deployment constraints, requiring specialized normalization, aggressive augmentation, and efficient TFLite conversion workflows.

---

**Tags:** [video](../../by_modality/video.md) · [classification](../../by_task/classification.md) · [custom](../../by_metric/custom.md) · [sign_language_recognition](../../by_domain/sign_language_recognition.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)

This competition focused on classifying isolated sign language gestures from 3D kinematic landmark sequences, requiring robust handling of variable-length temporal data, class imbalance, and inference optimization. Winning approaches predominantly leveraged hybrid architectures combining lightweight CNNs (like EfficientNet and Conv1D) with Transformers, heavily relying on aggressive temporal and geometric augmentations, specialized normalization techniques, and strategic ensembling to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_markwijkhuizen-gislr-tf-data-processing-transformer-training](notebooks/votes_01_markwijkhuizen-gislr-tf-data-processing-transformer-training/gislr-tf-data-processing-transformer-training.ipynb)
- [votes_02_dschettler8845-gislr-learn-eda-baseline](notebooks/votes_02_dschettler8845-gislr-learn-eda-baseline/gislr-learn-eda-baseline.ipynb)
- [votes_03_hoyso48-1st-place-solution-training](notebooks/votes_03_hoyso48-1st-place-solution-training/1st-place-solution-training.ipynb)
- [votes_04_hengck23-lb-0-67-one-pytorch-transformer-solution](notebooks/votes_04_hengck23-lb-0-67-one-pytorch-transformer-solution/lb-0-67-one-pytorch-transformer-solution.ipynb)
- [votes_05_dengxianxu-transformer-model-training](notebooks/votes_05_dengxianxu-transformer-model-training/transformer-model-training.ipynb)
- [votes_06_robikscube-sign-language-recognition-eda-twitch-stream](notebooks/votes_06_robikscube-sign-language-recognition-eda-twitch-stream/sign-language-recognition-eda-twitch-stream.ipynb)
- [votes_07_mayukh18-end-to-end-pytorch-training-submission](notebooks/votes_07_mayukh18-end-to-end-pytorch-training-submission/end-to-end-pytorch-training-submission.ipynb)
- [votes_08_aikhmelnytskyy-gislr-tf-on-the-shoulders-ensamble-v2-0-69](notebooks/votes_08_aikhmelnytskyy-gislr-tf-on-the-shoulders-ensamble-v2-0-69/gislr-tf-on-the-shoulders-ensamble-v2-0-69.ipynb)
- [votes_09_hoyso48-1st-place-solution-inference](notebooks/votes_09_hoyso48-1st-place-solution-inference/1st-place-solution-inference.ipynb)
- [votes_10_lonnieqin-isolated-sign-language-recognition-with-dnn](notebooks/votes_10_lonnieqin-isolated-sign-language-recognition-with-dnn/isolated-sign-language-recognition-with-dnn.ipynb)

The community's top-voted notebooks collectively cover comprehensive EDA of MediaPipe landmark data, baseline dense networks, and advanced hybrid architectures combining causal convolutions with Transformers. Authors heavily emphasize temporal feature engineering (e.g., velocity/acceleration differences), strict TFLite deployment constraints, and robust validation strategies to prevent participant leakage. Ensemble techniques and ONNX/TFLite conversion workflows are frequently highlighted as critical for meeting latency and memory limits.
