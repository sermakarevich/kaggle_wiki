# Intel & MobileODT Cervical Cancer Screening (2017)

**Modality:** image · **Task:** classification · **Metric:** logloss · **Domain:** medical_imaging · **Prize:** $100,000 · **Teams:** 848

This competition required classifying and localizing cervical cancer from noisy medical images, necessitating robust image processing and deep learning techniques. Winning solutions utilized pre-trained CNN ensembles combined with heavy data augmentation and bounding box extraction to focus on regions of interest. The most critical technical insight was the necessity of rigorous EDA to diagnose and mitigate severe class imbalance and potential data leakage across validation splits.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_35097](solutions/rank_xx_35097/solution.md)

This cervical cancer detection competition required robust image classification and localization techniques to handle a relatively small, noisy dataset with potential label inconsistencies. Winning approaches predominantly leveraged pre-trained CNN ensembles, heavy data augmentation, and bounding box extraction to focus on regions of interest, while carefully balancing validation strategies against public/private leaderboard splits.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_philschmidt-cervix-eda-model-selection](notebooks/votes_01_philschmidt-cervix-eda-model-selection/cervix-eda-model-selection.ipynb)
- [votes_02_grfiv4-plot-a-confusion-matrix](notebooks/votes_02_grfiv4-plot-a-confusion-matrix/plot-a-confusion-matrix.ipynb)
- [votes_03_chattob-cervix-segmentation-gmm](notebooks/votes_03_chattob-cervix-segmentation-gmm/cervix-segmentation-gmm.ipynb)
- [votes_04_vfdev5-data-exploration-1](notebooks/votes_04_vfdev5-data-exploration-1/data-exploration-1.ipynb)
- [votes_05_kambarakun-how-to-start-with-python-on-colfax-cluster](notebooks/votes_05_kambarakun-how-to-start-with-python-on-colfax-cluster/how-to-start-with-python-on-colfax-cluster.ipynb)
- [votes_06_ashery-cervical-cancer-screening-transfer-learning](notebooks/votes_06_ashery-cervical-cancer-screening-transfer-learning/cervical-cancer-screening-transfer-learning.ipynb)
- [votes_07_aamaia-leeak](notebooks/votes_07_aamaia-leeak/leeak.ipynb)
- [votes_08_chiebukar-cervical-cancer-screening-full-data](notebooks/votes_08_chiebukar-cervical-cancer-screening-full-data/cervical-cancer-screening-full-data.ipynb)
- [votes_09_poonaml-intel-cervical-cancer-eda](notebooks/votes_09_poonaml-intel-cervical-cancer-eda/intel-cervical-cancer-eda.ipynb)
- [votes_10_jordandahan-cancer-classification](notebooks/votes_10_jordandahan-cancer-classification/cancer-classification.ipynb)

The top-voted notebooks collectively focus on exploratory data analysis to diagnose severe class imbalance, image dimension heterogeneity, and data leakage, alongside establishing robust baselines using transfer learning architectures like VGG, ResNet, and EfficientNet. Contributors also share practical utility pipelines for classical segmentation (GMM, HSV color space), metadata extraction, and custom evaluation metrics, while highlighting critical preprocessing tricks such as Focal Loss, targeted augmentations, and aspect-ratio-preserving padding.
