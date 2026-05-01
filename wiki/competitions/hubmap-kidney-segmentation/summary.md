# HuBMAP - Hacking the Kidney (2020)

**Modality:** image · **Task:** segmentation · **Metric:** dice · **Domain:** medical_imaging · **Prize:** $60,000 · **Teams:** 1,200

The HuBMAP competition required segmenting kidneys and glomeruli from medical images, utilizing the Dice metric. Successful submissions prioritized robust data preparation, strategic pseudo-labeling, and advanced inference handling over complex model architectures. The most critical insight was that meticulous data curation and targeted post-processing techniques often yield better results than novel model designs.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [dice](../../by_metric/dice.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)

This competition centered on kidney and glomerulus segmentation, where top performers demonstrated that meticulous data curation, strategic pseudo-labeling, and pragmatic inference handling often outweigh complex architectural experimentation. Winning approaches ranged from leveraging indirect ensemble effects through pseudo-labels and center-cropping tiles to reframing the task as a classification problem and strategically excluding problematic validation images. Ultimately, success hinged on robust data preparation, targeted augmentation, and careful inference tricks rather than novel model designs.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ihelon-hubmap-exploratory-data-analysis](notebooks/votes_01_ihelon-hubmap-exploratory-data-analysis/hubmap-exploratory-data-analysis.ipynb)
- [votes_02_iafoss-hubmap-pytorch-fast-ai-starter-sub](notebooks/votes_02_iafoss-hubmap-pytorch-fast-ai-starter-sub/hubmap-pytorch-fast-ai-starter-sub.ipynb)
- [votes_03_vgarshin-kidney-unet-model-keras-inference](notebooks/votes_03_vgarshin-kidney-unet-model-keras-inference/kidney-unet-model-keras-inference.ipynb)
- [votes_04_iafoss-256x256-images](notebooks/votes_04_iafoss-256x256-images/256x256-images.ipynb)
- [votes_05_iafoss-hubmap-pytorch-fast-ai-starter](notebooks/votes_05_iafoss-hubmap-pytorch-fast-ai-starter/hubmap-pytorch-fast-ai-starter.ipynb)
- [votes_06_finlay-pytorch-fcn-resnet50-in-20-minute](notebooks/votes_06_finlay-pytorch-fcn-resnet50-in-20-minute/pytorch-fcn-resnet50-in-20-minute.ipynb)
- [votes_07_wrrosa-hubmap-tf-with-tpu-efficientunet-512x512-subm](notebooks/votes_07_wrrosa-hubmap-tf-with-tpu-efficientunet-512x512-subm/hubmap-tf-with-tpu-efficientunet-512x512-subm.ipynb)
- [votes_08_wrrosa-hubmap-tf-with-tpu-efficientunet-512x512-train](notebooks/votes_08_wrrosa-hubmap-tf-with-tpu-efficientunet-512x512-train/hubmap-tf-with-tpu-efficientunet-512x512-train.ipynb)
- [votes_09_matjes-hubmap-efficient-sampling-deepflash2-sub](notebooks/votes_09_matjes-hubmap-efficient-sampling-deepflash2-sub/hubmap-efficient-sampling-deepflash2-sub.ipynb)
- [votes_10_tivfrvqhs5-global-mask-shift](notebooks/votes_10_tivfrvqhs5-global-mask-shift/global-mask-shift.ipynb)

The top-voted notebooks for the HuBMAP kidney segmentation competition collectively cover exploratory data analysis, baseline training pipelines, and robust inference strategies for gigapixel whole-slide images. They emphasize memory-efficient tiling, RLE mask decoding, and advanced architectural choices like U-Net variants with EfficientNet or ResNet backbones. The community also shares practical utilities for cross-validation leakage prevention, loss function tuning, and post-processing techniques such as Gaussian tile merging and global spatial shifts.
