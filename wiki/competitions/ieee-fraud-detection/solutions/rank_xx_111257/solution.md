# Very short summary

- **Author:** Konstantin Yakovlev
- **Date:** 2019-10-04T10:30:06.417Z
- **Topic ID:** 111257
- **URL:** https://www.kaggle.com/competitions/ieee-fraud-detection/discussion/111257
---

Still waiting for Chris to make a post about our journey.
Till that time here is a very short summary.

---

**Main magic:**
* client identification (uid) using card/D/C/V columns (we found almost all 600 000 unique cards and respective clients)
* uid (unique client ID) generalization by agg to remove train set overfitting for known clients and cards
* categorical features / supportive features for models
* horizontal blend by model / vertical blend by client post-process

---

**Features validation:**
We've used several validation schemes to select features:
* Train 2 month / skip 2 / predict 2
* Train 4 / skip 1 / predict 1

We were believing that it was the most stable option to predict future and unknown clients.

----

**Models:**
We had 3 main models (with single scores):
* Catboost (0.963915 public / 0.940826 private)
* LGBM (0.961748 / 0.938359)
* XGB (0.960205 / 0.932369)

Simple blend (equal weights) of these models gave us (0.966889 public / 0.944795 private). It was our fallback stable second submission.


The key here is that each model was predicting good a different group of uids in test set:
* Catboost did well on all groups
* XGB - best for known
* LGBM - best for unknown


----

**Predictions:**
* 6 folds / GroupKfold by month
* almost no fine-tuning for models

----

Solid post about everything only Chris will be able to prepare. 
Please wait for his posts and kernels.


But I'll be glad to answer your questions.