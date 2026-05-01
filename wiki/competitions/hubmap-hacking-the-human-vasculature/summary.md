# HuBMAP - Hacking the Human Vasculature (2023)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,021

The HuBMAP competition required instance segmentation of human vasculature from noisy, multi-dataset medical images. Winning solutions utilized diverse ensembles of two-stage and one-stage segmentation models trained via multi-stage pipelines and advanced pseudo-labeling. Success critically depended on adapting post-processing strategies and prioritizing robust bounding box accuracy alongside architectural diversity.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [diffusion](../../by_model_family/diffusion.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_19](solutions/rank_19/solution.md)
- [rank_295](solutions/rank_295/solution.md)
- [rank_xx_412307](solutions/rank_xx_412307/solution.md)

The HubMAP vasculature instance segmentation competition required robust handling of noisy, multi-dataset annotations and significant public-private distribution shifts. Winning approaches predominantly leveraged diverse ensembles of two-stage segmentation and one-stage detection models, heavily relying on multi-stage training pipelines, advanced pseudo-labeling, and strict validation splits aligned with private test distributions. Success hinged on adapting post-processing strategies (like mask voting vs. dilation) to annotation quality and prioritizing bounding box accuracy alongside architectural diversity.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ihelon-hubmap-exploratory-data-analysis](notebooks/votes_01_ihelon-hubmap-exploratory-data-analysis/hubmap-exploratory-data-analysis.ipynb)
- [votes_02_hidngnguyna-baseline-unet-semantic-as-instance-segmentation](notebooks/votes_02_hidngnguyna-baseline-unet-semantic-as-instance-segmentation/baseline-unet-semantic-as-instance-segmentation.ipynb)
- [votes_03_itsuki9180-hubmap-inference](notebooks/votes_03_itsuki9180-hubmap-inference/hubmap-inference.ipynb)
- [votes_04_atom1231-hubmap-mmdet-2-26-public-inference](notebooks/votes_04_atom1231-hubmap-mmdet-2-26-public-inference/hubmap-mmdet-2-26-public-inference.ipynb)
- [votes_05_nghiahoangtrung-hubmap-mmdet3-1-single-fold-inference](notebooks/votes_05_nghiahoangtrung-hubmap-mmdet3-1-single-fold-inference/hubmap-mmdet3-1-single-fold-inference.ipynb)
- [votes_06_itsuki9180-hubmap-train](notebooks/votes_06_itsuki9180-hubmap-train/hubmap-train.ipynb)
- [votes_07_leonidkulyk-eda-hubmap-hhv-interactive-annotations](notebooks/votes_07_leonidkulyk-eda-hubmap-hhv-interactive-annotations/eda-hubmap-hhv-interactive-annotations.ipynb)
- [votes_08_allenwpr-hubmap-yolov7-ensemble](notebooks/votes_08_allenwpr-hubmap-yolov7-ensemble/hubmap-yolov7-ensemble.ipynb)
- [votes_09_fnands-a-quick-yolov7-baseline-inference](notebooks/votes_09_fnands-a-quick-yolov7-baseline-inference/a-quick-yolov7-baseline-inference.ipynb)
- [votes_10_fnands-a-quick-yolov7-baseline](notebooks/votes_10_fnands-a-quick-yolov7-baseline/a-quick-yolov7-baseline.ipynb)

The community's top-voted notebooks primarily focus on foundational EDA for histology tiles and patient metadata, alongside inference pipelines for instance segmentation using architectures like Mask R-CNN, YOLOv7, and MMDetection. Authors heavily emphasize adapting standard object/instance segmentation frameworks to medical TIFF data, leveraging RLE mask encoding, and applying post-processing techniques such as mask dilation and ground-truth intersection. Baseline training recipes and rapid YOLOv7 fine-tuning workflows are also provided to establish reproducible starting points for the competition.
