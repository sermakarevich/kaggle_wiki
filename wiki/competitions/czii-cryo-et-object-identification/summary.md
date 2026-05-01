# CZII - CryoET Object Identification (2024)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** biological_imaging · **Prize:** $75,000 · **Teams:** 931

This competition required 3D particle detection and segmentation within volumetric cryo-ET tomograms. Winning solutions utilized 3D UNet variants and lightweight architectures, combining custom loss functions and advanced ensembling techniques. Success critically depended on architectural diversity, strategic normalization layer tuning, and sophisticated post-processing pipelines to handle overlapping structures.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [biological_imaging](../../by_domain/biological_imaging.md) · [2024](../../by_year/2024.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_563862](solutions/rank_xx_563862/solution.md)

This competition focused on 3D cryo-ET particle detection and segmentation, requiring participants to process volumetric tomograms and accurately localize overlapping biological structures. Winning approaches predominantly leveraged 3D UNet variants and lightweight architectures, combining custom loss functions, extensive spatial augmentations, and sophisticated post-processing pipelines. Success hinged on architectural diversity, strategic normalization layer swaps, precise ground-truth mask radius tuning, and advanced ensembling techniques like model soups and logit-level fusion.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_fnands-baseline-unet-train-submit](notebooks/votes_01_fnands-baseline-unet-train-submit/baseline-unet-train-submit.ipynb)
- [votes_02_hideyukizushi-czii-yolo11-unet3d-monai-lb-707](notebooks/votes_02_hideyukizushi-czii-yolo11-unet3d-monai-lb-707/czii-yolo11-unet3d-monai-lb-707.ipynb)
- [votes_03_kharrington-deepfindet-train](notebooks/votes_03_kharrington-deepfindet-train/deepfindet-train.ipynb)
- [votes_04_hengck23-3d-unet-using-2d-image-encoder](notebooks/votes_04_hengck23-3d-unet-using-2d-image-encoder/3d-unet-using-2d-image-encoder.ipynb)
- [votes_05_itsuki9180-czii-yolo11-submission-baseline](notebooks/votes_05_itsuki9180-czii-yolo11-submission-baseline/czii-yolo11-submission-baseline.ipynb)
- [votes_06_hengck23-1-hr-fast-2d-3d-unet-resnet34d-scanner-tta](notebooks/votes_06_hengck23-1-hr-fast-2d-3d-unet-resnet34d-scanner-tta/1-hr-fast-2d-3d-unet-resnet34d-scanner-tta.ipynb)
- [votes_07_sersasj-czii-yolo11-submission-baseline-with-kdtree-update](notebooks/votes_07_sersasj-czii-yolo11-submission-baseline-with-kdtree-update/czii-yolo11-submission-baseline-with-kdtree-update.ipynb)
- [votes_08_ahsuna123-3d-u-net-training-only](notebooks/votes_08_ahsuna123-3d-u-net-training-only/3d-u-net-training-only.ipynb)
- [votes_09_itsuki9180-czii-yolo11-training-baseline](notebooks/votes_09_itsuki9180-czii-yolo11-training-baseline/czii-yolo11-training-baseline.ipynb)
- [votes_10_kharrington-blobdetector](notebooks/votes_10_kharrington-blobdetector/blobdetector.ipynb)

The top-voted notebooks for this cryo-electron tomography competition focus primarily on establishing robust baselines and inference pipelines for 3D particle detection and segmentation. The community heavily leverages hybrid approaches combining 2D slice-based detectors (YOLO) with 3D volumetric models (U-Net variants), emphasizing memory-efficient patching, sliding-window inference, and precise spatial post-processing to convert dense masks into coordinate-based submissions. Training strategies center on handling severe class imbalance via Tversky loss and class-weighted masking, while classical computer vision techniques like Hessian filtering and watershed segmentation are also explored as viable, lightweight alternatives.
