# UW-Madison GI Tract Image Segmentation  (2022)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** medical_imaging · **Prize:** $25,000 · **Teams:** 1,548

This competition required 3D volumetric segmentation of the gastrointestinal tract from medical images. Winning solutions utilized multi-stage 2.5D/3D U-Net variants and Transformers, emphasizing robust ensembling and careful post-processing to maximize the Dice3DHausdorff score. The most critical technical insight is the necessity of using StratifiedGroupKFold cross-validation and sigmoid activation to manage patient-level data leakage and overlapping anatomical labels.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_xx_320692](solutions/rank_xx_320692/solution.md)
- [rank_xx_322549](solutions/rank_xx_322549/solution.md)
- [rank_xx_323921](solutions/rank_xx_323921/solution.md)
- [rank_xx_325646](solutions/rank_xx_325646/solution.md)
- [rank_xx_326035](solutions/rank_xx_326035/solution.md)
- [rank_xx_327166](solutions/rank_xx_327166/solution.md)

This competition centered on medical image segmentation, with top solutions heavily leveraging 2.5D and 3D volumetric data processing techniques. Winning approaches consistently adopted two-stage classification-segmentation pipelines, exploited extensive architectural diversity (U-Net variants, EfficientNets, Transformers), and relied on strategic ensembling, threshold tuning, and post-processing to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_awsaf49-uwmgi-unet-train-pytorch](notebooks/votes_01_awsaf49-uwmgi-unet-train-pytorch/uwmgi-unet-train-pytorch.ipynb)
- [votes_02_awsaf49-uwmgi-2-5d-infer-pytorch](notebooks/votes_02_awsaf49-uwmgi-2-5d-infer-pytorch/uwmgi-2-5d-infer-pytorch.ipynb)
- [votes_03_awsaf49-uwmgi-unet-infer-pytorch](notebooks/votes_03_awsaf49-uwmgi-unet-infer-pytorch/uwmgi-unet-infer-pytorch.ipynb)
- [votes_04_dschettler8845-uwm-gi-tract-image-segmentation-eda](notebooks/votes_04_dschettler8845-uwm-gi-tract-image-segmentation-eda/uwm-gi-tract-image-segmentation-eda.ipynb)
- [votes_05_awsaf49-uwmgi-2-5d-train-pytorch](notebooks/votes_05_awsaf49-uwmgi-2-5d-train-pytorch/uwmgi-2-5d-train-pytorch.ipynb)
- [votes_06_yiheng-3d-solution-with-monai-infer](notebooks/votes_06_yiheng-3d-solution-with-monai-infer/3d-solution-with-monai-infer.ipynb)
- [votes_07_carnozhao-uwmgit-mmsegmentation-end-to-end-submission](notebooks/votes_07_carnozhao-uwmgit-mmsegmentation-end-to-end-submission/uwmgit-mmsegmentation-end-to-end-submission.ipynb)
- [votes_08_awsaf49-uwmgi-transunet-2-5d-train-tf](notebooks/votes_08_awsaf49-uwmgi-transunet-2-5d-train-tf/uwmgi-transunet-2-5d-train-tf.ipynb)
- [votes_09_salmanahmedtamu-2-5d-cropped-b5-1-fold](notebooks/votes_09_salmanahmedtamu-2-5d-cropped-b5-1-fold/2-5d-cropped-b5-1-fold.ipynb)
- [votes_10_goelyash-3d-solution-with-monai](notebooks/votes_10_goelyash-3d-solution-with-monai/3d-solution-with-monai.ipynb)

The community's top-voted notebooks primarily focus on establishing robust training and inference baselines for multi-label medical image segmentation, with a strong emphasis on 2.5D and 3D UNet architectures. Contributors consistently address overlapping anatomical classes by enforcing sigmoid activation, leveraging StratifiedGroupKFold to prevent patient-level data leakage, and optimizing I/O pipelines for high-resolution scans. While exploratory data analysis reveals significant label sparsity and spatial metadata patterns, the majority of efforts converge on memory-efficient inference, cross-validation strategies, and multi-checkpoint ensembling.
