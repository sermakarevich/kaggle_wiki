# Fine tuned XGB

- **Author:** ChrisCC
- **Date:** 2015-09-01T20:25:24.007Z
- **Topic ID:** 16271
- **URL:** https://www.kaggle.com/competitions/liberty-mutual-group-property-inspection-prediction/discussion/16271
---

I ended up with PB 25th and here's my confession:

I mainly used the public XGBoost scripts.

Set min_child_weight to 100.

Train each model with the best iteration from early stopping, then predict. 

With the first two step, I successfully improved the XGBoost script's PB score to 0.3914.

Train another XGB model with mean hazards and counts by each original features.

Simply combine the ranked predictions from the above two models with weights.

The end.

I tried ensemble RF, Elastic Net, Linear, SVM models, but didn't work effectively at all.

I also tried a variety of  other feature engineerings which didn't help either.

Other things I tried: use Gini for XGB early stopping, use ranked hazard as labels, use rank model for XGB. None of them seemed work.

Thanks,

Chris,