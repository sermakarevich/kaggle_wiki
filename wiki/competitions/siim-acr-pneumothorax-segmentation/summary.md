# SIIM-ACR Pneumothorax Segmentation (2019)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** medical_imaging · **Prize:** $30,000 · **Teams:** 1,475

This competition required segmenting pneumothorax from medical images using architectures like U-Net and DeepLabV3. Top solutions utilized multi-stage training pipelines and sophisticated ensembling to improve robustness and handle severe class imbalance. The critical technical insight involves combining advanced augmentation with careful post-processing, such as connected components filtering, to maximize segmentation accuracy on sparse masks.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_108308](solutions/rank_xx_108308/solution.md)

The SIIM-ACR Pneumothorax Segmentation competition required robust medical image analysis, with top solutions converging on high-resolution U-Net and DeepLabV3-based architectures trained on carefully curated, pseudo-labeled, or externally augmented datasets. Winning approaches consistently emphasized multi-stage training pipelines, dynamic class balancing, and sophisticated post-processing or union-based ensembling to mitigate overfitting and handle severe class imbalance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jesperdramsch-intro-chest-xray-dicom-viz-u-nets-full-data](notebooks/votes_01_jesperdramsch-intro-chest-xray-dicom-viz-u-nets-full-data/intro-chest-xray-dicom-viz-u-nets-full-data.ipynb)
- [votes_02_meaninglesslives-nested-unet-with-efficientnet-encoder](notebooks/votes_02_meaninglesslives-nested-unet-with-efficientnet-encoder/nested-unet-with-efficientnet-encoder.ipynb)
- [votes_03_rishabhiitbhu-unet-with-resnet34-encoder-pytorch](notebooks/votes_03_rishabhiitbhu-unet-with-resnet34-encoder-pytorch/unet-with-resnet34-encoder-pytorch.ipynb)
- [votes_04_abhishek-mask-rcnn-with-augmentation-and-multiple-masks](notebooks/votes_04_abhishek-mask-rcnn-with-augmentation-and-multiple-masks/mask-rcnn-with-augmentation-and-multiple-masks.ipynb)
- [votes_05_meaninglesslives-unet-with-efficientnet-encoder-in-keras](notebooks/votes_05_meaninglesslives-unet-with-efficientnet-encoder-in-keras/unet-with-efficientnet-encoder-in-keras.ipynb)
- [votes_06_iafoss-hypercolumns-pneumothorax-fastai-0-831-lb](notebooks/votes_06_iafoss-hypercolumns-pneumothorax-fastai-0-831-lb/hypercolumns-pneumothorax-fastai-0-831-lb.ipynb)
- [votes_07_hmendonca-mask-rcnn-and-medical-transfer-learning-siim-acr](notebooks/votes_07_hmendonca-mask-rcnn-and-medical-transfer-learning-siim-acr/mask-rcnn-and-medical-transfer-learning-siim-acr.ipynb)
- [votes_08_mnpinto-pneumothorax-fastai-u-net](notebooks/votes_08_mnpinto-pneumothorax-fastai-u-net/pneumothorax-fastai-u-net.ipynb)
- [votes_09_ekhtiar-finding-pneumo-part-1-eda-and-unet](notebooks/votes_09_ekhtiar-finding-pneumo-part-1-eda-and-unet/finding-pneumo-part-1-eda-and-unet.ipynb)
- [votes_10_abhishek-train-your-own-mask-rcnn](notebooks/votes_10_abhishek-train-your-own-mask-rcnn/train-your-own-mask-rcnn.ipynb)

The community's top-voted notebooks primarily focus on establishing robust segmentation baselines and tutorials for medical imaging, with a strong emphasis on handling highly sparse pneumothorax masks and severe class imbalance. Contributors extensively experiment with U-Net variants (often paired with EfficientNet or ResNet encoders) and Mask R-CNN architectures, leveraging advanced augmentation pipelines, gradient accumulation, and Stochastic Weight Averaging to overcome GPU memory constraints. Inference strategies heavily rely on Test-Time Augmentation, threshold optimization, and connected components filtering to maximize the competition's IoU metric.
