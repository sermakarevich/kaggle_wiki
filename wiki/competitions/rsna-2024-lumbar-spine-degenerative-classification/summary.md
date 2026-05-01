# RSNA 2024 Lumbar Spine Degenerative Classification (2024)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,874

The competition required classifying lumbar spine degenerative severity using multi-view MRI sequences. Winning solutions utilized two-stage pipelines involving anatomical landmark localization to crop regions of interest, followed by sequence modeling and attention-based classification. The most critical technical insight was the necessity of robustly handling label noise and leveraging sophisticated ensembling across both cropped and full-image architectures.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2024](../../by_year/2024.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_xx_533240](solutions/rank_xx_533240/solution.md)
- [rank_xx_541279](solutions/rank_xx_541279/solution.md)

The RSNA 2024 Lumbar Spine Degenerative Classification competition focused on predicting spinal severity scores from multi-view MRI sequences. Winning approaches predominantly adopted two-stage pipelines that first localize anatomical landmarks or slice indices to crop regions of interest, followed by sequence modeling and attention-based classification. Key differentiators included robust handling of label noise, strategic use of external pre-training, and sophisticated ensembling techniques that leveraged both crop-based and single-stage full-image architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_abhinavsuri-anatomy-image-visualization-overview-rsna-raids](notebooks/votes_01_abhinavsuri-anatomy-image-visualization-overview-rsna-raids/anatomy-image-visualization-overview-rsna-raids.ipynb)
- [votes_02_satyaprakashshukl-rsna-lumbar-spine-analysis](notebooks/votes_02_satyaprakashshukl-rsna-lumbar-spine-analysis/rsna-lumbar-spine-analysis.ipynb)
- [votes_03_shubhamcodez-rsna-efficientnet-starter-notebook](notebooks/votes_03_shubhamcodez-rsna-efficientnet-starter-notebook/rsna-efficientnet-starter-notebook.ipynb)
- [votes_04_hugowjd-rsna2024-lsdc-densenet-submission](notebooks/votes_04_hugowjd-rsna2024-lsdc-densenet-submission/rsna2024-lsdc-densenet-submission.ipynb)
- [votes_05_itsuki9180-rsna2024-lsdc-submission-baseline](notebooks/votes_05_itsuki9180-rsna2024-lsdc-submission-baseline/rsna2024-lsdc-submission-baseline.ipynb)
- [votes_06_itsuki9180-rsna2024-lsdc-training-baseline](notebooks/votes_06_itsuki9180-rsna2024-lsdc-training-baseline/rsna2024-lsdc-training-baseline.ipynb)
- [votes_07_vsahin-3d-vit-single-stage-classifier-inference](notebooks/votes_07_vsahin-3d-vit-single-stage-classifier-inference/3d-vit-single-stage-classifier-inference.ipynb)
- [votes_08_itsuki9180-rsna2024-lsdc-making-dataset](notebooks/votes_08_itsuki9180-rsna2024-lsdc-making-dataset/rsna2024-lsdc-making-dataset.ipynb)
- [votes_09_namgalielei-lsdc-yolo-approach](notebooks/votes_09_namgalielei-lsdc-yolo-approach/lsdc-yolo-approach.ipynb)
- [votes_10_hugowjd-rsna2024-lsdc-training-densenet](notebooks/votes_10_hugowjd-rsna2024-lsdc-training-densenet/rsna2024-lsdc-training-densenet.ipynb)

The top-voted notebooks for the RSNA Lumbar Spine Degenerative Classification competition span foundational EDA and DICOM preprocessing, tabular baselines, and advanced deep learning pipelines. They predominantly focus on handling multi-sequence MRI data by stacking slices into multi-channel tensors or 3D voxel grids, leveraging architectures like EfficientNet, DenseNet, and Vision Transformers, while addressing class imbalance and missing labels through weighted losses and ordinal regression.
