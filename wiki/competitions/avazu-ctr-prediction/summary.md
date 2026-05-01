# Click-Through Rate Prediction (2014)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** ads_ctr · **Prize:** $15,000 · **Teams:** 1,602

This competition required predicting the probability of a click (CTR) using tabular ad data, optimized via Log Loss. Winning approaches successfully combined advanced models like XGBoost and DeepFM with efficient memory handling techniques. The most critical insight was that top performance was achieved not through novel architectures, but through the robust tuning of established algorithms and sophisticated categorical feature engineering.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [ads_ctr](../../by_domain/ads_ctr.md) · [2014](../../by_year/2014.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_11246](solutions/rank_xx_11246/solution.md)

This competition centered on surpassing a specific benchmark score, with top submissions achieving leaderboard values around 0.403. Winning approaches demonstrated high methodological diversity, ranging from constant prediction baselines and memory-constrained implementations to specialized libraries like LIBFFM, Vowpal Wabbit, and H2O, alongside standard scikit-learn pipelines. The sparse technical details across many entries suggest that straightforward, well-tuned implementations of established algorithms were sufficient to secure top placements.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_akishen74-ctr-practice](notebooks/votes_01_akishen74-ctr-practice/ctr-practice.ipynb)
- [votes_02_sharanharsoor-ctr-analysis-of-different-ml-models](notebooks/votes_02_sharanharsoor-ctr-analysis-of-different-ml-models/ctr-analysis-of-different-ml-models.ipynb)
- [votes_03_leejunseok97-deepfm-deepctr-torch](notebooks/votes_03_leejunseok97-deepfm-deepctr-torch/deepfm-deepctr-torch.ipynb)
- [votes_04_warazubairkhan-mobile-advertisement-ctr](notebooks/votes_04_warazubairkhan-mobile-advertisement-ctr/mobile-advertisement-ctr.ipynb)
- [votes_05_ozlerhakan-counting-eggs-in-the-age-of-robotic-chickens](notebooks/votes_05_ozlerhakan-counting-eggs-in-the-age-of-robotic-chickens/counting-eggs-in-the-age-of-robotic-chickens.ipynb)
- [votes_06_pointerfly-easy-catboost](notebooks/votes_06_pointerfly-easy-catboost/easy-catboost.ipynb)
- [votes_07_sagu123-ctr-analysis-ipynb](notebooks/votes_07_sagu123-ctr-analysis-ipynb/ctr-analysis-ipynb.ipynb)
- [votes_08_braincai-0322-deepctr-difm](notebooks/votes_08_braincai-0322-deepctr-difm/0322-deepctr-difm.ipynb)
- [votes_09_egorandreasyan-click-through](notebooks/votes_09_egorandreasyan-click-through/click-through.ipynb)
- [votes_10_nakshatramshreyas-ctr-final](notebooks/votes_10_nakshatramshreyas-ctr-final/ctr-final.ipynb)

The top-voted notebooks for the Avazu CTR prediction competition primarily focus on establishing efficient tabular baselines and exploring memory-constrained data handling techniques. They extensively cover categorical encoding strategies (target, label, hashing, and bin counting), class imbalance mitigation, and temporal feature extraction. While many rely on tree-based ensembles (XGBoost, CatBoost, Random Forest) and simple linear models, several also demonstrate deep learning architectures like DeepFM and DIFM that automate feature interaction learning.
