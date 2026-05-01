# Data Science Bowl 2017 (2017)

**Modality:** image · **Task:** classification · **Metric:** logloss · **Domain:** medical_imaging · **Prize:** $1,000,000 · **Teams:** 1,972

The Data Science Bowl 2017 challenged participants to classify lung nodules and predict malignancy using CT scans. Top solutions utilized advanced 3D convolutional architectures, such as U-Nets and ResNets, to perform joint segmentation and classification. Success was critically dependent on addressing severe class imbalance and integrating multi-zoom level feature aggregation into a multitask learning framework.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2017](../../by_year/2017.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_27800](solutions/rank_xx_27800/solution.md)
- [rank_xx_31583](solutions/rank_xx_31583/solution.md)
- [rank_xx_32555](solutions/rank_xx_32555/solution.md)

This competition focused on lung nodule detection and malignancy prediction using CT scans from the LIDC and LUNA16 datasets. Top-performing solutions predominantly employed 3D convolutional architectures, such as U-Nets and ResNets, for simultaneous segmentation and classification tasks. Success hinged on rigorous data preprocessing to address severe class imbalance, strategic feature aggregation across multiple zoom levels, and the integration of multitask learning with external clinical labels.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gzuidhof-full-preprocessing-tutorial](notebooks/votes_01_gzuidhof-full-preprocessing-tutorial/full-preprocessing-tutorial.ipynb)
- [votes_02_sentdex-first-pass-through-data-w-3d-convnet](notebooks/votes_02_sentdex-first-pass-through-data-w-3d-convnet/first-pass-through-data-w-3d-convnet.ipynb)
- [votes_03_arnavkj95-candidate-generation-and-luna16-preprocessing](notebooks/votes_03_arnavkj95-candidate-generation-and-luna16-preprocessing/candidate-generation-and-luna16-preprocessing.ipynb)
- [votes_04_anokas-exploratory-data-analysis-4](notebooks/votes_04_anokas-exploratory-data-analysis-4/exploratory-data-analysis-4.ipynb)
- [votes_05_olegtrott-the-perfect-score-script](notebooks/votes_05_olegtrott-the-perfect-score-script/the-perfect-score-script.ipynb)
- [votes_06_ankasor-improved-lung-segmentation-using-watershed](notebooks/votes_06_ankasor-improved-lung-segmentation-using-watershed/improved-lung-segmentation-using-watershed.ipynb)
- [votes_08_vishwas09-lung-cancer-detection](notebooks/votes_08_vishwas09-lung-cancer-detection/lung-cancer-detection.ipynb)
