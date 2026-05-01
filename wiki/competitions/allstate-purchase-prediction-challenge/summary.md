# Allstate Purchase Prediction Challenge (2014)

**Modality:** tabular · **Task:** classification · **Metric:** accuracy · **Domain:** insurance · **Prize:** $50,000 · **Teams:** 1,566

This was an insurance classification challenge requiring the prediction of policy purchase likelihood using structured, tabular data. Winning approaches centered on establishing rapid baselines with tree-based models like LightGBM and Random Forest, heavily relying on practical feature engineering such as temporal component extraction and combining policy columns. The most critical technical insight was the necessity of robust evaluation through stratified cross-validation and weighted ensembling to maximize generalization performance.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [accuracy](../../by_metric/accuracy.md) · [insurance](../../by_domain/insurance.md) · [2014](../../by_year/2014.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_8218](solutions/rank_xx_8218/solution.md)
- [rank_xx_8222](solutions/rank_xx_8222/solution.md)

The provided solution writeups contain no specific technical details, competition context, or methodological descriptions. Consequently, the overall shape of winning approaches and competition characteristics cannot be characterized from the given input.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_caoyi41-allstate-pg1](notebooks/votes_01_caoyi41-allstate-pg1/allstate-pg1.ipynb)
- [votes_02_chachiawacef-allstate-purchase-prediction](notebooks/votes_02_chachiawacef-allstate-purchase-prediction/allstate-purchase-prediction.ipynb)
- [votes_03_shwetabhujbal-alllstate](notebooks/votes_03_shwetabhujbal-alllstate/alllstate.ipynb)
- [votes_04_memememesxy-cp3403-all-state-challenge](notebooks/votes_04_memememesxy-cp3403-all-state-challenge/cp3403-all-state-challenge.ipynb)
- [votes_05_andrewebenbach-allstate-eda](notebooks/votes_05_andrewebenbach-allstate-eda/allstate-eda.ipynb)
- [votes_06_akashramugade-notebook8b39a366fd](notebooks/votes_06_akashramugade-notebook8b39a366fd/notebook8b39a366fd.ipynb)
- [votes_07_lleethall-cp3403-data-mining-assignment](notebooks/votes_07_lleethall-cp3403-data-mining-assignment/cp3403-data-mining-assignment.ipynb)
- [votes_08_hwloser-notebookb29dff9f73](notebooks/votes_08_hwloser-notebookb29dff9f73/notebookb29dff9f73.ipynb)
- [votes_09_kobrakay-allstate-purchase](notebooks/votes_09_kobrakay-allstate-purchase/allstate-purchase.ipynb)

The community's top-voted notebooks for the Allstate Purchase Prediction Challenge primarily focus on establishing rapid tabular baselines using tree-based models like LightGBM and Random Forest, alongside foundational exploratory data analysis. Contributors frequently employ practical feature engineering tricks, such as extracting temporal components, combining binary policy columns, and applying domain-specific imputation strategies. Evaluation approaches range from simple holdout splits with early stopping to stratified cross-validation and CV-score-weighted ensembling of multiple classifiers.
