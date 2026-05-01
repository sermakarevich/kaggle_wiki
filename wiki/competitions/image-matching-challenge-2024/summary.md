# Image Matching Challenge 2024 - Hexathlon (2024)

**Modality:** image · **Task:** metric_learning · **Metric:** other · **Domain:** computer_vision · **Prize:** $50,000 · **Teams:** 929

The Image Matching Challenge 2024 focused on robust camera pose estimation and 3D reconstruction from challenging scenes containing reflective or transparent elements. Winning approaches employed hybrid pipelines that separated scene types, combining high-resolution keypoint detectors (e.g., ALIKED) with robust matchers and classical Structure-from-Motion (SfM) tools. The most critical technical insight was mitigating inherent pipeline randomness through meticulous validation, advanced feature fusion, and strategic ensembling of sparse feature detectors.

---

**Tags:** [image](../../by_modality/image.md) · [metric_learning](../../by_task/metric_learning.md) · [other](../../by_metric/other.md) · [computer_vision](../../by_domain/computer_vision.md) · [2024](../../by_year/2024.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_16](solutions/rank_16/solution.md)
- [rank_26](solutions/rank_26/solution.md)
- [rank_39](solutions/rank_39/solution.md)

The Image Matching Challenge 2024/2023 focused on robust camera pose estimation and 3D reconstruction from challenging image sets, particularly those containing transparent, reflective, or symmetric scenes. Winning approaches predominantly relied on hybrid pipelines that separate transparent and non-transparent scenes, leveraging high-resolution keypoint detectors like ALIKED paired with robust matchers such as LightGlue, followed by COLMAP-based SfM or direct pose estimation. Success hinged on meticulous validation strategies to mitigate COLMAP's inherent randomness, scene-specific preprocessing (e.g., rotation augmentation, targeted cropping, and global feature fusion), and strategic ensembling of sparse feature detectors rather than dense matching methods.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_asarvazyan-imc-understanding-the-baseline](notebooks/votes_01_asarvazyan-imc-understanding-the-baseline/imc-understanding-the-baseline.ipynb)
- [votes_02_nartaa-imc2024-starter](notebooks/votes_02_nartaa-imc2024-starter/imc2024-starter.ipynb)
- [votes_03_motono0223-imc-2024-multi-models-pipeline](notebooks/votes_03_motono0223-imc-2024-multi-models-pipeline/imc-2024-multi-models-pipeline.ipynb)
- [votes_04_oldufo-imc-2024-submission-example](notebooks/votes_04_oldufo-imc-2024-submission-example/imc-2024-submission-example.ipynb)
- [votes_05_vostankovich-imc2024-1st-place-solution](notebooks/votes_05_vostankovich-imc2024-1st-place-solution/imc2024-1st-place-solution.ipynb)
- [votes_06_smahtheo-imc-understanding-the-baseline](notebooks/votes_06_smahtheo-imc-understanding-the-baseline/imc-understanding-the-baseline.ipynb)
- [votes_07_asarvazyan-eda-imc-interact-w-3d-plots-locations](notebooks/votes_07_asarvazyan-eda-imc-interact-w-3d-plots-locations/eda-imc-interact-w-3d-plots-locations.ipynb)
- [votes_08_yowamishi-imc-understanding-the-baseline](notebooks/votes_08_yowamishi-imc-understanding-the-baseline/imc-understanding-the-baseline.ipynb)
- [votes_09_oldufo-colmap-3d-visualization-with-rerun-io](notebooks/votes_09_oldufo-colmap-3d-visualization-with-rerun-io/colmap-3d-visualization-with-rerun-io.ipynb)
- [votes_10_tabassumnova-feature-matching-and-image-pair-finding](notebooks/votes_10_tabassumnova-feature-matching-and-image-pair-finding/feature-matching-and-image-pair-finding.ipynb)

The community's top-voted notebooks primarily focus on educational tutorials and baseline pipelines that chain foundation models like DINOv2 with learned matchers (ALIKED, LightGlue) and classical SfM tools (COLMAP/pycolmap). They also explore advanced inference strategies, such as multi-model ensembling, multi-scale feature extraction, and TSP-based pose estimation for transparent scenes, alongside comprehensive EDA and 3D visualization techniques.
