# RSNA-MICCAI Brain Tumor Radiogenomic Classification (2021)

**Modality:** image · **Task:** classification · **Metric:** auc · **Domain:** medical_imaging · **Prize:** $30,000 · **Teams:** 1,555

This competition required classifying brain tumors using multi-parametric MRI data, a task complicated by significant validation and leaderboard noise. Successful models favored simple 3D CNN architectures implemented with MONAI, prioritizing robust validation and modality averaging over complex feature engineering. The most critical technical insight is the necessity of mastering DICOM preprocessing and spatial alignment to handle variable slice depths and ensure reliable multi-modal data input.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_12](solutions/rank_12/solution.md)

This brain tumor radiogenomic classification competition featured multi-parametric MRI data with extreme validation and leaderboard noise, making reliable model evaluation highly challenging. Winning approaches converged on simple 3D CNN architectures processed via MONAI, emphasizing robust validation strategies, modality averaging, and pragmatic preprocessing over complex ensembling or feature engineering.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_rluethy-efficientnet3d-with-one-mri-type](notebooks/votes_01_rluethy-efficientnet3d-with-one-mri-type/efficientnet3d-with-one-mri-type.ipynb)
- [votes_02_ihelon-brain-tumor-eda-with-animations-and-modeling](notebooks/votes_02_ihelon-brain-tumor-eda-with-animations-and-modeling/brain-tumor-eda-with-animations-and-modeling.ipynb)
- [votes_03_ammarnassanalhajali-brain-tumor-3d-training](notebooks/votes_03_ammarnassanalhajali-brain-tumor-3d-training/brain-tumor-3d-training.ipynb)
- [votes_04_ipythonx-tf-3d-2d-model-for-brain-tumor-classification](notebooks/votes_04_ipythonx-tf-3d-2d-model-for-brain-tumor-classification/tf-3d-2d-model-for-brain-tumor-classification.ipynb)
- [votes_05_susant4learning-brain-tumor-understanding-the-data](notebooks/votes_05_susant4learning-brain-tumor-understanding-the-data/brain-tumor-understanding-the-data.ipynb)
- [votes_06_ren4yu-normalized-voxels-align-planes-and-crop](notebooks/votes_06_ren4yu-normalized-voxels-align-planes-and-crop/normalized-voxels-align-planes-and-crop.ipynb)
- [votes_07_ammarnassanalhajali-brain-tumor-3d-inference](notebooks/votes_07_ammarnassanalhajali-brain-tumor-3d-inference/brain-tumor-3d-inference.ipynb)
- [votes_08_rinnqd-monai-simple-prediction-from-flair](notebooks/votes_08_rinnqd-monai-simple-prediction-from-flair/monai-simple-prediction-from-flair.ipynb)
- [votes_09_mmellinger66-brain-tumor-kerastuner](notebooks/votes_09_mmellinger66-brain-tumor-kerastuner/brain-tumor-kerastuner.ipynb)
- [votes_10_boojum-connecting-voxel-spaces](notebooks/votes_10_boojum-connecting-voxel-spaces/connecting-voxel-spaces.ipynb)

The community's top-voted notebooks primarily focus on establishing robust 3D and 2D CNN baselines, mastering DICOM preprocessing and spatial alignment, and conducting thorough exploratory data analysis. Authors frequently demonstrate how to handle variable slice depths, normalize voxel intensities, and leverage multi-modal MRI sequences for binary classification tasks. Additionally, several notebooks highlight practical workflows for hyperparameter tuning, memory-efficient training via gradient accumulation, and straightforward inference pipelines.
