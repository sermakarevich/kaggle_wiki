# Vesuvius Challenge - Surface Detection (2025)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** archaeology · **Prize:** $200,000 · **Teams:** 1,391

The Vesuvius Challenge required segmenting ancient scroll surfaces from 3D volumetric data, emphasizing topology-aware metrics over simple volumetric overlap. Top solutions utilized nnU-Net or custom 3D U-Net variants, often incorporating signed distance field regression or skeleton-based losses. The most critical technical insight is the necessity of highly iterative, multi-stage post-processing pipelines, such as persistence homology or diffeomorphic warping, to repair topological defects and maximize final scores.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [archaeology](../../by_domain/archaeology.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_xx_651532](solutions/rank_xx_651532/solution.md)

The Vesuvius Challenge Surface Detection Competition focused on segmenting ancient scroll surfaces from 3D volumetric data, where success hinged heavily on optimizing topology-aware metrics rather than pure volumetric overlap. Winning approaches predominantly leveraged nnU-Net architectures and custom 3D U-Net variants, often regressing signed distance fields or using skeleton-based losses to better capture boundary continuity. A defining characteristic across top solutions was the reliance on highly iterative, multi-stage post-processing pipelines—ranging from persistence homology tunnel-filling to diffeomorphic warping and local interpolation—to repair topological defects and maximize final scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ipythonx-inference-vesuvius-surface-3d-detection](notebooks/votes_01_ipythonx-inference-vesuvius-surface-3d-detection/inference-vesuvius-surface-3d-detection.ipynb)
- [votes_02_tonylica-vesuvius-0-552](notebooks/votes_02_tonylica-vesuvius-0-552/vesuvius-0-552.ipynb)
- [votes_03_choudharymanas-inference-baseline-transunet-lb-0-537](notebooks/votes_03_choudharymanas-inference-baseline-transunet-lb-0-537/inference-baseline-transunet-lb-0-537.ipynb)
- [votes_04_jirkaborovec-surface-train-inference-3d-segm-gpu-augment](notebooks/votes_04_jirkaborovec-surface-train-inference-3d-segm-gpu-augment/surface-train-inference-3d-segm-gpu-augment.ipynb)
- [votes_05_pankajiitr-inference-vesuvius-challenge](notebooks/votes_05_pankajiitr-inference-vesuvius-challenge/inference-vesuvius-challenge.ipynb)
- [votes_06_ipythonx-train-vesuvius-surface-3d-detection-on-tpu](notebooks/votes_06_ipythonx-train-vesuvius-surface-3d-detection-on-tpu/train-vesuvius-surface-3d-detection-on-tpu.ipynb)
- [votes_07_jirkaborovec-surface-nnunet-training-inference-with-2xt4](notebooks/votes_07_jirkaborovec-surface-nnunet-training-inference-with-2xt4/surface-nnunet-training-inference-with-2xt4.ipynb)
- [votes_08_tonyai007-inference-vesuvius-surface-3d-detection-epoch-x5](notebooks/votes_08_tonyai007-inference-vesuvius-surface-3d-detection-epoch-x5/inference-vesuvius-surface-3d-detection-epoch-x5.ipynb)
- [votes_09_hideyukizushi-vesuvius25-transunet-seresnext1013d-lb-460-newlb](notebooks/votes_09_hideyukizushi-vesuvius25-transunet-seresnext1013d-lb-460-newlb/vesuvius25-transunet-seresnext1013d-lb-460-newlb.ipynb)
- [votes_10_choudharymanas-train-transunet-baseline-lb-0-537](notebooks/votes_10_choudharymanas-train-transunet-baseline-lb-0-537/train-transunet-baseline-lb-0-537.ipynb)

The top-voted notebooks for the Vesuvius Challenge Surface Detection task predominantly focus on inference pipelines and baseline training workflows for 3D volumetric segmentation. They heavily leverage pre-trained architectures like TransUNet and SegFormer, emphasizing memory-efficient sliding window inference, extensive test-time augmentation, and domain-specific 3D morphological post-processing to refine ink surface predictions. While most entries are inference-focused, a few provide complete training baselines utilizing advanced loss functions (e.g., topology-aware CLDice, skeleton recall) and framework-specific optimizations like nnUNet auto-configuration or GPU-accelerated MONAI augmentations.
