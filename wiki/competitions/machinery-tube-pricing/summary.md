# Machinery Tube Pricing (2015)

**Modality:** tabular · **Task:** regression · **Metric:** rmsle · **Domain:** manufacturing · **Prize:** $30,000 · **Teams:** 1,320

The Machinery Tube Pricing competition was a tabular regression task in the manufacturing domain, evaluated using Root Mean Squared Logarithmic Error (RMSLE). Winning approaches relied on refining strong baselines using established models like XGBoost and Keras, rather than novel architectures. The most critical technical insight was the necessity of applying target transformations, such as log1p, to ensure model predictions align correctly with the RMSLE evaluation metric.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmsle](../../by_metric/rmsle.md) · [manufacturing](../../by_domain/manufacturing.md) · [2015](../../by_year/2015.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_16264](solutions/rank_xx_16264/solution.md)

Based on the provided writeups, this competition appears to focus on regression tasks, with top solutions relying on minor adjustments to baseline benchmarks rather than novel architectures. The available technical breakdowns are minimal, suggesting that early-stage or benchmark-heavy competitions often prioritize straightforward implementations over complex engineering. Consequently, the specific methodologies driving the winning approaches remain largely uncharacterized due to the lack of detailed technical disclosures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_crawford-python-groupby-and-merge-exercises](notebooks/votes_02_crawford-python-groupby-and-merge-exercises/python-groupby-and-merge-exercises.ipynb)

The top-voted notebooks primarily focus on establishing strong tabular regression baselines using XGBoost and Keras, with a heavy emphasis on target transformations (log1p/power) to align with RMSLE evaluation metrics. Alongside these predictive models, the community shares foundational pandas tutorials for data reshaping and standalone utility functions for metric calculation. Collectively, they highlight practical workflows for handling missing values, joint label encoding across train/test sets, and stabilizing predictions through simple model averaging.
