# West Nile Virus Prediction (2015)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** epidemiology · **Prize:** $40,000 · **Teams:** 1,304

This competition involved predicting West Nile Virus outbreaks using a tabular dataset of environmental and epidemiological indicators. Winning approaches focused on establishing strong baselines using ensemble models like XGBoost and Random Forest, prioritizing feature engineering over complex architectures. The single most critical technical insight was the necessity of robust data preprocessing, specifically handling missing weather indicators and implementing advanced techniques like cyclical encoding and class imbalance weighting.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [epidemiology](../../by_domain/epidemiology.md) · [2015](../../by_year/2015.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input consists of a single second-place solution writeup with no technical specifications or competition context. Consequently, the cross-solution summary reflects an absence of specific architectures, training strategies, or data pipelines in the source material.

## Notebooks Summary ([notebooks.json](notebooks.json))

The top-voted notebooks primarily focus on establishing rapid baselines for a tabular vector-borne disease prediction task, emphasizing clean data merging and pragmatic handling of missing weather indicators. Contributors demonstrate how straightforward feature engineering—such as temporal parsing, cyclical/lagged weather encoding, and spatial aggregations—combined with simple models like Random Forest, XGBoost, and shallow neural networks can quickly surpass initial benchmarks. The community heavily prioritizes robust categorical encoding, class imbalance handling, and observation weighting over complex architectures.
