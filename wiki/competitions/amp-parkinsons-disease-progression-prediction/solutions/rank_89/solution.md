# Top 89 - Non Leaky Solution.

- **Author:** Giba
- **Date:** 2023-05-19T17:51:55.723Z
- **Topic ID:** 411561
- **URL:** https://www.kaggle.com/competitions/amp-parkinsons-disease-progression-prediction/discussion/411561
---

    My solution is simple and doesn't use any "magic" in the data. It uses visit_month as a feature +200 peptides stdscaled features. The idea is to minimize the variance of results running multiple train/validation splits and abusing of BaggingRegressor with this simple algorithm:
```python
for fold in range(50):
        valid = <- sample 20 patients data from trainset
        train = <- sample remaining  patients from trainset
        model = BaggingRegressor(
                estimator=SVR(C=2.00),
                 n_estimators=100,
                 max_samples=0.334,
                 max_features=1.00,
                 n_jobs= -1)
        model.fit(tr[features].values, tr['target_1_plus_0']) #  <- put the correct target here
        valid['pred'] = model.predict(valid[features])
        VALID_LIST.append(valid)
```
    This is basically bagging with booststrap and helps a lot stabilize the results. The thing is that using peptides features boosted my baseline score by around CV: +0.3 / LB: +0.3. 

    After the deadline I added the visit_month leak features into this model and it booosted by a lot my scores, but I wasn't able to beat the baseline anymore. What I concluded is that the leak features are so much stronger than the peptides features that makes the model focus only on the magic feats.
Hosts, in a real world application, without any magic feature, this sampling strategy may work to extract a slightly better signal from the data.