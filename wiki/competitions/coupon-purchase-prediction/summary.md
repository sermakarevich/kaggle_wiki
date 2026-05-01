# Coupon Purchase Prediction (2015)

**Modality:** tabular · **Task:** classification · **Metric:** map · **Domain:** marketing · **Prize:** $50,000 · **Teams:** 1,072

This competition required predicting coupon purchases by analyzing complex user-coupon interaction data. Winning solutions focused on refining existing benchmark codebases, emphasizing rigorous feature engineering and advanced similarity metrics to model user-coupon relationships. The most critical technical insight was effectively quantifying the strength and nature of these user-coupon relationships to improve predictive accuracy.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [marketing](../../by_domain/marketing.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_15320](solutions/rank_xx_15320/solution.md)

This competition focused on predicting coupon purchases by analyzing interactions between users and coupons. The winning approach centered on refining existing benchmark codebases, with a strong emphasis on rigorous feature engineering and similarity metrics to capture user-coupon relationships effectively.

## Notebooks Summary ([notebooks.json](notebooks.json))

The top-voted notebooks primarily focus on lightweight utility scripts for translating Japanese text columns and simple, non-ML recommendation baselines for coupon purchase prediction. They emphasize practical data preprocessing techniques, such as dictionary-based lookups, dummy-user alignment for train/test merging, and straightforward feature engineering over complex architectures. A minimal logistic regression baseline is also included to demonstrate a complete end-to-end tabular workflow.
