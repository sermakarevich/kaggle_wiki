# Cervical Cancer Screening (2015)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** medical_screening · **Prize:** $100,000 · **Teams:** 40

This competition aimed to predict cervical cancer screening outcomes using complex relational claims data. Winning strategies emphasized aggressive feature engineering, domain-driven aggregations, and meticulous detection of cross-table data leakage. The most critical technical insight was that simple, robust tree-based models, such as XGBoost, are highly effective when paired with expertly engineered features that capture the underlying medical signal.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [medical_screening](../../by_domain/medical_screening.md) · [2015](../../by_year/2015.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)

This competition focused on cervical cancer screening prediction using relational claims data, where winning approaches prioritized aggressive feature engineering and data leak detection over complex model architectures. Top solutions leveraged domain-driven aggregations, cross-table leakage patterns, and targeted error analysis to build highly predictive feature sets. Ultimately, simple tree-based models like XGBoost, paired with custom neural networks, proved sufficient to capture the underlying signal and secure top rankings.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_paweljankiewicz-pawel-maks-insights](notebooks/votes_01_paweljankiewicz-pawel-maks-insights/pawel-maks-insights.ipynb)
- [votes_02_hurlburt-plottest5](notebooks/votes_02_hurlburt-plottest5/plottest5.ipynb)
- [votes_03_hurlburt-plot-test3](notebooks/votes_03_hurlburt-plot-test3/plot-test3.ipynb)
- [votes_05_hurlburt-diagnosiscodesetcv2](notebooks/votes_05_hurlburt-diagnosiscodesetcv2/diagnosiscodesetcv2.ipynb)
- [votes_06_hurlburt-afterdeadline](notebooks/votes_06_hurlburt-afterdeadline/afterdeadline.ipynb)
- [votes_09_hurlburt-age-and-screeners](notebooks/votes_09_hurlburt-age-and-screeners/age-and-screeners.ipynb)

The community's top notebooks primarily focus on SQL-driven exploratory data analysis to identify high-impact patient subgroups for cancer screening, leveraging diagnosis and procedure code aggregations alongside demographic stratification. A minority of entries introduce lightweight baseline modeling with engineered interaction features, while others serve as minimal environment setup or visualization utilities. Collectively, they emphasize simple, statistically grounded groupings over complex architectures to maximize public health targeting feasibility.
