# Second Annual Data Science Bowl (2015)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** medical_imaging · **Prize:** $200,000 · **Teams:** 192

The competition required predicting cardiac metrics from MRI scans and DICOM metadata using the Continuous Ranked Probability Score. Top solutions demonstrated a split between complex deep learning segmentation and highly efficient, model-free strategies utilizing statistical analysis of the DICOM metadata. The most critical technical insight was that clever statistical and geometric shortcuts often bypassed intensive image processing to achieve competitive scores.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_xx_17928](solutions/rank_xx_17928/solution.md)
- [rank_xx_17966](solutions/rank_xx_17966/solution.md)
- [rank_xx_18079](solutions/rank_xx_18079/solution.md)
- [rank_xx_18375](solutions/rank_xx_18375/solution.md)
- [rank_xx_18548](solutions/rank_xx_18548/solution.md)
- [rank_xx_19385](solutions/rank_xx_19385/solution.md)
- [rank_xx_19524](solutions/rank_xx_19524/solution.md)
- [rank_xx_19541](solutions/rank_xx_19541/solution.md)
- [rank_xx_19558](solutions/rank_xx_19558/solution.md)

This competition focused on predicting cardiac metrics (left ventricular volume and centroid location) from MRI scans and DICOM metadata, evaluated using the Continuous Ranked Probability Score (CRPS). Top approaches diverged sharply between complex deep learning pipelines using U-Nets and FCNNs for pixel-wise segmentation, and highly efficient, model-free strategies leveraging DICOM metadata, piecewise-linear functions, and analytical CRPS derivations. The landscape demonstrates that while architectural experimentation was common, clever statistical and geometric shortcuts often bypassed image processing entirely to achieve competitive scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kmader-mri-heart-processing](notebooks/votes_01_kmader-mri-heart-processing/mri-heart-processing.ipynb)
- [votes_02_tnilsson-bigimaging-complete](notebooks/votes_02_tnilsson-bigimaging-complete/bigimaging-complete.ipynb)
- [votes_03_kmader-systole-cnn-time-as-depth-model](notebooks/votes_03_kmader-systole-cnn-time-as-depth-model/systole-cnn-time-as-depth-model.ipynb)
- [votes_04_kmader-mri-volume-processing](notebooks/votes_04_kmader-mri-volume-processing/mri-volume-processing.ipynb)
- [votes_05_kmader-visualizing-mri-data](notebooks/votes_05_kmader-visualizing-mri-data/visualizing-mri-data.ipynb)
- [votes_06_tnilsson-bigimaging-analysis](notebooks/votes_06_tnilsson-bigimaging-analysis/bigimaging-analysis.ipynb)
- [votes_07_jkronander-bigimg-images](notebooks/votes_07_jkronander-bigimg-images/bigimg-images.ipynb)
- [votes_08_kmader-systole-3d-cnn-time-model-with-tb](notebooks/votes_08_kmader-systole-3d-cnn-time-model-with-tb/systole-3d-cnn-time-model-with-tb.ipynb)
- [votes_09_kmader-3d-lung-volumes-using-simpleitk](notebooks/votes_09_kmader-3d-lung-volumes-using-simpleitk/3d-lung-volumes-using-simpleitk.ipynb)
- [votes_10_tnilsson-qbi-preprocessing](notebooks/votes_10_tnilsson-qbi-preprocessing/qbi-preprocessing.ipynb)

The top-voted notebooks collectively focus on robust DICOM preprocessing pipelines, classical computer vision segmentation techniques (Otsu, watershed, FFT), and baseline deep learning architectures (2D/3D CNNs) adapted for spatiotemporal cardiac MRI data. They emphasize handling heterogeneous medical imaging metadata, stabilizing model inputs through normalization, and implementing careful validation strategies to prevent patient data leakage. Additionally, several notebooks provide utility tools for data visualization, post-hoc regression evaluation, and efficient bulk processing within Kaggle's environment constraints.
