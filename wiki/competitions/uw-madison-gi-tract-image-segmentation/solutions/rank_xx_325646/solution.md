# [LB 0.877] A 3D solution with MONAI

- **Author:** Yiheng Wang
- **Date:** 2022-05-17T12:50:32.200Z
- **Topic ID:** 325646
- **URL:** https://www.kaggle.com/competitions/uw-madison-gi-tract-image-segmentation/discussion/325646

**GitHub links found:**
- https://github.com/Project-MONAI/MONAI

---

The Inference notebook is in:
https://www.kaggle.com/code/yiheng/3d-solution-with-monai

Its latest version contained the trained weight of v5 mentioned in the following table, which gets **0.868**.
Tips about how to get **0.872** (v6) is mentioned in Update 4, and do a five folds ensemble can get around **0.877** (the inference notebook can be used directly for multiple folds ensemble, you just need to put more weight files into the corresponding dataset).

The preprocessing notebook is in:
https://www.kaggle.com/yiheng/3d-solution-with-monai-produce-3d-data

The training pipeline is uploaded as a dataset, since I use `.py` files rather than notebooks in training:
https://www.kaggle.com/datasets/yiheng/uw3dmonaitrainingpipeline

The first version is a basic 3D UNet, the input patch size is `(160, 160, 80)` by using `RandSpatialCropd` transform for the original volume.
I used @awsaf49 's data split [from his notebook](https://www.kaggle.com/code/awsaf49/uwmgi-unet-train-pytorch/#%F0%9F%93%81-Create-Folds), the local (dice) and LB scores for my 2D and 3D models seem comparable:

| model | old dice | new dice + hausdorff | Public LB|
| --- | --- | --- |
| v1. 3D baseline 160 160 80, use dice+ce loss |0.8789 |  |0.817|
| v2. finetune and infer with 224 224 80 |0.8970 |0.8822 |0.840|
| v3. finetune with 224 224 80, use dice+bce |0.9108 | 0.8933|0.857|
| v4. finetune with 224 224 80, use new metric || 0.8976|0.860|
| v5. new multilabel solution with a larger unet || 0.9024|0.868|
| v6. change lr schedule and loss function || 0.9042|0.872|
| 5 folds ensemble || |0.877|