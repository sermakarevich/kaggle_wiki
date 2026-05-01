# SenNet + HOA - Hacking the Human Vasculature in 3D (2023)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** medical_imaging · **Prize:** $80,000 · **Teams:** 1,149

This competition required 3D segmentation of human blood vessels using multi-planar 2.5D and 3D CNN architectures. Winning solutions utilized boundary-aware losses, extensive data augmentation, and advanced post-processing techniques like 3D interpolation. The most critical insight was that stabilizing validation strategies and aligning test-set resolutions proved more impactful than simply increasing model complexity.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_456118](solutions/rank_xx_456118/solution.md)

This competition focused on medical blood vessel segmentation, where top solutions converged on multi-planar 2.5D and 3D CNN architectures trained with specialized boundary-aware or composite losses. Winning approaches heavily emphasized rigorous data augmentation, pseudo-labeling from external datasets, and sophisticated post-processing techniques like 3D interpolation and connectedness filtering to bridge public/private leaderboard gaps. Ultimately, success relied more on stabilizing validation strategies and aligning test-set resolutions than on scaling model complexity.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_bhavyadhingra00020-clean-code-weighted-ensemble-inference](notebooks/votes_01_bhavyadhingra00020-clean-code-weighted-ensemble-inference/clean-code-weighted-ensemble-inference.ipynb)
- [votes_02_kashiwaba-sennet-hoa-inference-unet-simple-baseline](notebooks/votes_02_kashiwaba-sennet-hoa-inference-unet-simple-baseline/sennet-hoa-inference-unet-simple-baseline.ipynb)
- [votes_03_hengck23-lb0-808-resnet50-2d-unet-xy-zy-zx-cc3d](notebooks/votes_03_hengck23-lb0-808-resnet50-2d-unet-xy-zy-zx-cc3d/lb0-808-resnet50-2d-unet-xy-zy-zx-cc3d.ipynb)
- [votes_04_yoyobar-2-5d-cutting-model-baseline-inference](notebooks/votes_04_yoyobar-2-5d-cutting-model-baseline-inference/2-5d-cutting-model-baseline-inference.ipynb)
- [votes_05_yoyobar-2-5d-cutting-model-baseline-training](notebooks/votes_05_yoyobar-2-5d-cutting-model-baseline-training/2-5d-cutting-model-baseline-training.ipynb)
- [votes_06_kashiwaba-sennet-hoa-train-unet-simple-baseline](notebooks/votes_06_kashiwaba-sennet-hoa-train-unet-simple-baseline/sennet-hoa-train-unet-simple-baseline.ipynb)
- [votes_07_aniketkolte04-sennet-hoa-seg-pytorch-attention-gated-unet](notebooks/votes_07_aniketkolte04-sennet-hoa-seg-pytorch-attention-gated-unet/sennet-hoa-seg-pytorch-attention-gated-unet.ipynb)
- [votes_08_aniketkolte04-sennet-hoa-eda-animation](notebooks/votes_08_aniketkolte04-sennet-hoa-eda-animation/sennet-hoa-eda-animation.ipynb)
- [votes_09_hengck23-lb0-534-baseline-simple-unet-seresnext26d-32x4](notebooks/votes_09_hengck23-lb0-534-baseline-simple-unet-seresnext26d-32x4/lb0-534-baseline-simple-unet-seresnext26d-32x4.ipynb)
- [votes_10_junkoda-fast-surface-dice-computation](notebooks/votes_10_junkoda-fast-surface-dice-computation/fast-surface-dice-computation.ipynb)

The top-voted notebooks for the SenNet + HOA competition focus heavily on blood vessel and kidney segmentation, covering a full pipeline from exploratory data analysis and baseline training to optimized inference and utility metrics. The community predominantly leverages U-Net variants (backed by SE-ResNeXt, EfficientNet, and ResNet50) adapted for 3D volumetric data through 2.5D channel stacking, multiview 2D slicing, and sliding-window tiling. Key strategies include robust percentile-based normalization, test-time augmentation, connected-component post-processing, and weighted ensembling to handle severe class imbalance and GPU memory constraints.
