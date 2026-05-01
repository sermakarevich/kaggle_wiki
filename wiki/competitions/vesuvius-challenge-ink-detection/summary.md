# Vesuvius Challenge - Ink Detection (2023)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** history · **Prize:** $1,000,000 · **Teams:** 1,249

The Vesuvius Challenge required segmenting ink on ancient papyrus fragments using complex 3D volumetric and 2D image data. Winning solutions utilized hybrid 2.5D/3D-to-2D segmentation pipelines, combining depth-invariant feature extraction with advanced model ensembling. The most critical technical insight involved managing severe memory constraints via sliding-window patching and implementing robust post-processing steps like custom denoising and RLE encoding.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [history](../../by_domain/history.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This competition focused on detecting ink on ancient papyrus fragments using 3D volumetric and 2D image data, requiring robust handling of depth, rotation, and varying fragment distributions. Winning approaches predominantly leveraged hybrid 2.5D/3D-to-2D segmentation pipelines, combining depth-invariant feature extraction with multi-resolution patch cropping and advanced ensembling strategies. Success hinged on careful validation split design, dynamic thresholding, and strategic model aggregation to mitigate overfitting on limited training data.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jpposma-vesuvius-challenge-ink-detection-tutorial](notebooks/votes_01_jpposma-vesuvius-challenge-ink-detection-tutorial/vesuvius-challenge-ink-detection-tutorial.ipynb)
- [votes_02_danielhavir-vesuvius-challenge-example-submission](notebooks/votes_02_danielhavir-vesuvius-challenge-example-submission/vesuvius-challenge-example-submission.ipynb)
- [votes_03_tanakar-2-5d-segmentaion-baseline-inference](notebooks/votes_03_tanakar-2-5d-segmentaion-baseline-inference/2-5d-segmentaion-baseline-inference.ipynb)
- [votes_04_yoyobar-3d-resnet-baseline-inference](notebooks/votes_04_yoyobar-3d-resnet-baseline-inference/3d-resnet-baseline-inference.ipynb)
- [votes_05_tanakar-2-5d-segmentaion-baseline-training](notebooks/votes_05_tanakar-2-5d-segmentaion-baseline-training/2-5d-segmentaion-baseline-training.ipynb)
- [votes_06_fchollet-keras-starter-kit-unet-train-on-full-dataset](notebooks/votes_06_fchollet-keras-starter-kit-unet-train-on-full-dataset/keras-starter-kit-unet-train-on-full-dataset.ipynb)
- [votes_07_yoyobar-2-5d-segmentaion-model-with-rotate-tta](notebooks/votes_07_yoyobar-2-5d-segmentaion-model-with-rotate-tta/2-5d-segmentaion-model-with-rotate-tta.ipynb)
- [votes_08_hengck23-lb0-68-one-fold-stacked-unet](notebooks/votes_08_hengck23-lb0-68-one-fold-stacked-unet/lb0-68-one-fold-stacked-unet.ipynb)
- [votes_09_yururoi-pytorch-unet-baseline-with-train-code](notebooks/votes_09_yururoi-pytorch-unet-baseline-with-train-code/pytorch-unet-baseline-with-train-code.ipynb)
- [votes_10_hengck23-meanpool-resnet34d-unet](notebooks/votes_10_hengck23-meanpool-resnet34d-unet/meanpool-resnet34d-unet.ipynb)

The community's top-voted notebooks for the Vesuvius Challenge focus on establishing robust baselines and inference pipelines for 3D/2.5D ink detection on large volumetric TIFF data. Authors predominantly address severe memory constraints through sliding-window patching, sequential fragment loading, and strategic z-slice stacking, while leveraging lightweight 3D CNNs and 2.5D U-Net architectures. Common technical themes include test-time augmentation (TTA), multi-model averaging, custom post-processing (e.g., fade masks, L1/Hessian denoising), and converting dense pixel probabilities into RLE-encoded submissions.
