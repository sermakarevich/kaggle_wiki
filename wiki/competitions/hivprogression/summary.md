# Predict HIV Progression (2010)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** clinical_health · **Prize:** $500 · **Teams:** 107

This competition was a tabular clinical prediction task focused on forecasting HIV progression using patient health data. Winning approaches established rapid baselines using standard models like XGBoost and scikit-learn, primarily leveraging core clinical features such as viral load and CD4 count. The most critical technical insight involves rigorous data handling, specifically addressing class imbalance through synthetic oversampling and ensuring robust evaluation using stratified holdout splits.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [clinical_health](../../by_domain/clinical_health.md) · [2010](../../by_year/2010.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input contains no solution data, so no competition characteristics or winning approaches can be characterized. Please supply the per-solution analyses to generate a complete cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_lingyuxiong-predict-hiv-progression](notebooks/votes_01_lingyuxiong-predict-hiv-progression/predict-hiv-progression.ipynb)
- [votes_02_mohammedsakibrahman-hiv-progression-prediction-newbie-approach](notebooks/votes_02_mohammedsakibrahman-hiv-progression-prediction-newbie-approach/hiv-progression-prediction-newbie-approach.ipynb)
- [votes_03_cristianfat-hiv-progression](notebooks/votes_03_cristianfat-hiv-progression/hiv-progression.ipynb)
- [votes_04_elaynejones-hiv-progression](notebooks/votes_04_elaynejones-hiv-progression/hiv-progression.ipynb)
- [votes_05_habibmrad1983-predict-hiv-progression-450bef](notebooks/votes_05_habibmrad1983-predict-hiv-progression-450bef/predict-hiv-progression-450bef.ipynb)
- [votes_06_asadali047-predict-hiv](notebooks/votes_06_asadali047-predict-hiv/predict-hiv.ipynb)
- [votes_07_tiwaris436-predict-hiv-progression](notebooks/votes_07_tiwaris436-predict-hiv-progression/predict-hiv-progression.ipynb)
- [votes_08_renemichleniangoran-hiv-progression](notebooks/votes_08_renemichleniangoran-hiv-progression/hiv-progression.ipynb)
- [votes_09_habibmrad1983-predict-hiv-progression](notebooks/votes_09_habibmrad1983-predict-hiv-progression/predict-hiv-progression.ipynb)
- [votes_10_habibmrad1983-hiv-progression](notebooks/votes_10_habibmrad1983-hiv-progression/hiv-progression.ipynb)

The community's top-voted notebooks for this competition predominantly focus on establishing rapid, reproducible baselines for a tabular clinical prediction task. Authors consistently leverage minimal feature sets (primarily baseline viral load and CD4 count), standard scikit-learn and XGBoost classifiers, and stratified holdout splits to quickly benchmark performance. Several notebooks also address critical data quality issues like class imbalance through synthetic oversampling, while a few explore basic EDA workflows and sequence-to-tabular preprocessing for biological data.
