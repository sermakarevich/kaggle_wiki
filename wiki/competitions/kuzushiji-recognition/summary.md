# Kuzushiji Recognition (2019)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** historical_manuscripts · **Prize:** $15,000 · **Teams:** 293

This competition required classifying characters within historical Japanese manuscripts, necessitating robust handling of varying handwriting styles and complex page layouts. Winning solutions utilized advanced two-stage or unified single-stage detection-and-classification architectures, often built upon backbones like HRNet or ResNet. The most critical technical insight was the combination of multi-scale training with sophisticated data preprocessing, such as custom loss functions and strategic pseudolabeling, to manage severe class imbalance and overlapping bounding boxes.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [historical_manuscripts](../../by_domain/historical_manuscripts.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_13](solutions/rank_13/solution.md)

This competition focused on detecting and classifying characters in historical Japanese text, requiring robust pipelines to handle varying handwriting styles and page layouts. Winning approaches predominantly utilized two-stage detection-and-classification architectures or unified single-stage detectors, leveraging strong backbone networks like HRNet and ResNet variants. Success heavily relied on multi-scale training and inference, strategic pseudolabeling to adapt to test distributions, and careful post-processing or lightweight ensembling to refine bounding boxes and character predictions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kmat2019-centernet-keypoint-detector](notebooks/votes_01_kmat2019-centernet-keypoint-detector/centernet-keypoint-detector.ipynb)
- [votes_02_anokas-kuzushiji-visualisation](notebooks/votes_02_anokas-kuzushiji-visualisation/kuzushiji-visualisation.ipynb)
- [votes_03_christianwallenwein-visualization-useful-functions-small-eda](notebooks/votes_03_christianwallenwein-visualization-useful-functions-small-eda/visualization-useful-functions-small-eda.ipynb)
- [votes_04_jesucristo-kuzushiji-recognition-complete-guide](notebooks/votes_04_jesucristo-kuzushiji-recognition-complete-guide/kuzushiji-recognition-complete-guide.ipynb)
- [votes_05_hocop1-unet-character-detector](notebooks/votes_05_hocop1-unet-character-detector/unet-character-detector.ipynb)
- [votes_06_frlemarchand-keras-maskrcnn-kuzushiji-recognition](notebooks/votes_06_frlemarchand-keras-maskrcnn-kuzushiji-recognition/keras-maskrcnn-kuzushiji-recognition.ipynb)
- [votes_07_basu369victor-kuzushiji-recognition-just-like-digit-recognition](notebooks/votes_07_basu369victor-kuzushiji-recognition-just-like-digit-recognition/kuzushiji-recognition-just-like-digit-recognition.ipynb)
- [votes_08_wakamezake-kuzushiji-pytorch-data-preprocessing](notebooks/votes_08_wakamezake-kuzushiji-pytorch-data-preprocessing/kuzushiji-pytorch-data-preprocessing.ipynb)
- [votes_09_seriousran-try-to-break-0](notebooks/votes_09_seriousran-try-to-break-0/try-to-break-0.ipynb)

The top-voted notebooks heavily emphasize exploratory data analysis and robust data parsing, focusing on decoding complex space-separated annotation formats, handling missing labels, and visualizing character distributions. Baseline implementations dominate the technical landscape, featuring custom CNNs, UNet-based detectors, and Mask R-CNN pipelines adapted for character localization and recognition. Key architectural and preprocessing tricks include dynamic image splitting, dual-channel mask generation, median/std normalization, and multi-task loss functions to address severe class imbalance and overlapping bounding boxes.
