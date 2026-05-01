# Google - American Sign Language Fingerspelling Recognition (2023)

**Modality:** video · **Task:** classification · **Metric:** custom · **Domain:** sign_language_recognition · **Prize:** $200,000 · **Teams:** 1,314

This competition required classifying American Sign Language fingerspelling from video input using MediaPipe landmark coordinates, emphasizing strict deployment constraints. Winning solutions utilized CTC-based sequence models like Conformer and Transformers, which were trained with extensive augmentations and specialized post-processing to manage variable frame rates and corrupted data. The most critical technical insight was balancing high-performance sequence modeling with aggressive optimization techniques like TFLite export and quantization to meet strict size and inference limits.

---

**Tags:** [video](../../by_modality/video.md) · [classification](../../by_task/classification.md) · [custom](../../by_metric/custom.md) · [sign_language_recognition](../../by_domain/sign_language_recognition.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_xx_434353](solutions/rank_xx_434353/solution.md)

This ASL Fingerspelling competition focused on sequence modeling of MediaPipe landmark coordinates under strict deployment constraints (40MB size, TFLite compatibility, and inference limits). Winning approaches predominantly leveraged CTC-based architectures like SqueezeFormer, Conformer, and vanilla Transformers, heavily relying on extended training schedules, aggressive temporal/spatial augmentations, and innovative post-processing rules to handle variable frame rates and corrupted inputs.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gusthema-asl-fingerspelling-recognition-w-tensorflow](notebooks/votes_01_gusthema-asl-fingerspelling-recognition-w-tensorflow/asl-fingerspelling-recognition-w-tensorflow.ipynb)
- [votes_02_markwijkhuizen-aslfr-transformer-training-inference](notebooks/votes_02_markwijkhuizen-aslfr-transformer-training-inference/aslfr-transformer-training-inference.ipynb)
- [votes_03_leonidkulyk-eda-aslfr-animated-visualization](notebooks/votes_03_leonidkulyk-eda-aslfr-animated-visualization/eda-aslfr-animated-visualization.ipynb)
- [votes_04_irohith-aslfr-ctc-based-on-prev-comp-1st-place](notebooks/votes_04_irohith-aslfr-ctc-based-on-prev-comp-1st-place/aslfr-ctc-based-on-prev-comp-1st-place.ipynb)
- [votes_05_irohith-aslfr-transformer](notebooks/votes_05_irohith-aslfr-transformer/aslfr-transformer.ipynb)
- [votes_06_saidineshpola-aslfr-ctc-based-on-prev-comp-1st-place](notebooks/votes_06_saidineshpola-aslfr-ctc-based-on-prev-comp-1st-place/aslfr-ctc-based-on-prev-comp-1st-place.ipynb)
- [votes_07_shlomoron-aslfr-a-simple-transformer](notebooks/votes_07_shlomoron-aslfr-a-simple-transformer/aslfr-a-simple-transformer.ipynb)
- [votes_08_markwijkhuizen-aslfr-eda-preprocessing-dataset](notebooks/votes_08_markwijkhuizen-aslfr-eda-preprocessing-dataset/aslfr-eda-preprocessing-dataset.ipynb)
- [votes_09_royalacecat-the-deeper-the-better](notebooks/votes_09_royalacecat-the-deeper-the-better/the-deeper-the-better.ipynb)
- [votes_10_royalacecat-lb-0-69-a-litte-improvement](notebooks/votes_10_royalacecat-lb-0-69-a-litte-improvement/lb-0-69-a-litte-improvement.ipynb)

The top-voted notebooks collectively cover exploratory data analysis with animated landmark visualizations, custom sequence-to-sequence architectures (primarily Transformers and Conv1D-Transformer hybrids), and robust preprocessing pipelines for 3D hand/face/pose coordinates. They emphasize strict deployment constraints through TFLite export and FP16 quantization, alongside training optimizations like dynamic weight decay, Levenshtein-aware metrics, and participant-aware cross-validation to prevent data leakage.
