# RSNA Intracranial Hemorrhage Detection (2019)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $25,000 · **Teams:** 1,345

The competition required classifying multiple hemorrhage types from CT scans. Winning solutions moved beyond single-slice analysis by integrating spatial context using sequential models and multi-slice concatenation. The most critical technical insight is the necessity of robust, metadata-aware preprocessing and windowing to accurately capture anatomical continuity across the scan volume.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_117242](solutions/rank_xx_117242/solution.md)

The RSNA Intracranial Hemorrhage Detection competition required participants to classify medical CT scans across multiple hemorrhage types, with winning approaches heavily favoring sequential modeling and spatial context integration over isolated slice classification. Top solutions consistently combined radiological windowing, multi-slice concatenation or sliding windows, and sequence architectures (LSTMs or MLPs) to capture anatomical continuity, while leveraging robust cross-validation, patient-balanced sampling, and multi-stage ensembling to stabilize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_marcovasquez-basic-eda-data-visualization](notebooks/votes_01_marcovasquez-basic-eda-data-visualization/basic-eda-data-visualization.ipynb)
- [votes_02_akensert-rsna-inceptionv3-keras-tf1-14-0](notebooks/votes_02_akensert-rsna-inceptionv3-keras-tf1-14-0/rsna-inceptionv3-keras-tf1-14-0.ipynb)
- [votes_03_allunia-rsna-ih-detection-eda](notebooks/votes_03_allunia-rsna-ih-detection-eda/rsna-ih-detection-eda.ipynb)
- [votes_04_jhoward-don-t-see-like-a-radiologist-fastai](notebooks/votes_04_jhoward-don-t-see-like-a-radiologist-fastai/don-t-see-like-a-radiologist-fastai.ipynb)
- [votes_05_braquino-pytorch-resnext-32x8d-centercrop](notebooks/votes_05_braquino-pytorch-resnext-32x8d-centercrop/pytorch-resnext-32x8d-centercrop.ipynb)
- [votes_06_jhoward-some-dicom-gotchas-to-be-aware-of-fastai](notebooks/votes_06_jhoward-some-dicom-gotchas-to-be-aware-of-fastai/some-dicom-gotchas-to-be-aware-of-fastai.ipynb)
- [votes_10_jhoward-cleaning-the-data-for-rapid-prototyping-fastai](notebooks/votes_10_jhoward-cleaning-the-data-for-rapid-prototyping-fastai/cleaning-the-data-for-rapid-prototyping-fastai.ipynb)

The top-voted notebooks primarily focus on exploratory data analysis and robust DICOM preprocessing, emphasizing metadata handling, pixel scaling, and class imbalance mitigation. Several entries establish baseline pipelines using pre-trained vision architectures like InceptionV3 and ResNeXt, while others introduce novel normalization techniques and GPU-accelerated preprocessing workflows. Collectively, they highlight the critical importance of metadata-aware pixel conversion, consistent windowing or histogram scaling, and strategic undersampling for medical imaging tasks.
