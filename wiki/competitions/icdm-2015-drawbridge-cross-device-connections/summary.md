# ICDM 2015: Drawbridge Cross-Device Connections (2015)

**Modality:** tabular · **Task:** classification · **Metric:** f1 · **Domain:** cross_device_identification · **Prize:** $10,000 · **Teams:** 338

This competition required classifying drawbridge handles using co-occurrence data derived from device, cookie, and IP addresses. Winning solutions utilized XGBoost models combined with device-partitioned learning-to-rank objectives and rigorous IP filtering. The most critical insight was that targeted feature winnowing and strategic data aggregation provided superior performance compared to complex ensembling techniques.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [cross_device_identification](../../by_domain/cross_device_identification.md) · [2015](../../by_year/2015.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_14](solutions/rank_14/solution.md)

This competition centered on predicting drawbridge handles from device-cookie-IP co-occurrence data, demanding rigorous feature engineering and careful handling of IP overlaps and hash collisions. Winning approaches converged on XGBoost models, leveraging device-partitioned learning-to-rank objectives, heavy IP filtering, and conditional probability bounds to maximize predictive performance. Ultimately, the top strategies demonstrated that targeted feature winnowing and strategic data aggregation often outweigh complex ensembling or auxiliary modeling efforts.

## Notebooks Summary ([notebooks.json](notebooks.json))

The top-voted notebooks in this competition focus on practical data ingestion utilities rather than modeling or feature engineering. They demonstrate lightweight, dependency-free techniques for handling malformed CSV files and querying local SQLite databases directly within the Kaggle environment. These approaches emphasize robust data preparation and quick data inspection to streamline downstream analysis.
