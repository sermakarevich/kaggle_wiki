# Avito Duplicate Ads Detection (2016)

**Modality:** multimodal · **Task:** classification · **Metric:** auc · **Domain:** ads_detection · **Prize:** $20,000 · **Teams:** 546

This competition required classifying multimodal ads to detect duplicates, demanding extensive cross-domain feature engineering and strict time-aware validation. Winning solutions prioritized robust, hand-crafted features and cluster-based extraction over complex model architectures, using meta-modeling only for minor refinement. The most critical technical insight was preventing validation leakage from the time-ordered data structure while establishing strong, interpretable baselines.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [ads_detection](../../by_domain/ads_detection.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)

This competition demanded extensive cross-domain feature engineering and strict time-aware validation to prevent severe overfitting to specific products and sellers. Winning approaches prioritized hand-crafted features and robust cross-validation schemes over complex model architectures, using meta-modeling primarily as a minor refinement step. Ultimately, success hinged on cluster-based feature extraction, careful regularization of text features, and avoiding validation leakage from time-ordered data.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_10_bguberfain-get-hash-from-images-4x-faster](notebooks/votes_10_bguberfain-get-hash-from-images-4x-faster/get-hash-from-images-4x-faster.ipynb)

The top-voted notebooks primarily establish fast, interpretable baselines for pairwise duplicate item detection using tabular feature engineering and linear or gradient-boosted models. Alongside these ML workflows, two utility-focused notebooks demonstrate lightweight, vectorized perceptual hashing (dHash) for image deduplication and similarity matching. Together, they highlight the value of explicit cross-item difference features, standard scaling, and efficient image preprocessing as foundational steps before advancing to complex architectures.
