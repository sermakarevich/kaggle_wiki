# My Solution

- **Author:** Miner's Brain
- **Date:** 2015-09-01T05:02:37.870Z
- **Topic ID:** 16254
- **URL:** https://www.kaggle.com/competitions/liberty-mutual-group-property-inspection-prediction/discussion/16254

**GitHub links found:**
- https://github.com/alpop/data-science

---

Hi,
This is the competition that i participated with lot of enthusiasm and followed quite closely. With my final selected submissions, i am sitting at 81'th position on a private leaderboard. If i had selected another model, my score could be 0.393273 (with a possible rank of 55). I tried few  following things:

1. I mainly used XGBoost, K-nearest neighbor and Random forests.
2. Trained these models with different parameters, i.e. mainly XGBoost with Linear, and POisson objective. Also, used RMSE criteria along with GINI metric.
3. For K-Nearest Neighbor, i tried different number of neighbors and weighting schemes
4. Random forest: I did not get a chance to fine tune it that much, but managed to get @0.357 GINI with RF. 
5. I then ensembled all these models and tried different weights on each of these models to check how it improves the public leaderboard score.

This ensemble i selected as a final entry which scored 0.392898 on a private leaderboard.

The another ensemble containing only 3-XGBoost models would have scored 0.393273 on a private leaderboard. This ensemble contains, XGBoost model with linear objective, and RMSE criteria, Poission objective with default error metric (i.e. negative log likelihood) and Poisson objective with RMSE criteria. 

Lessons learnt:
1. Model themselves have limitations in terms of how much you can improve on a single model.
2. Feature engineering is quite crucial. I did not use any synthetic feature in my simulations. I wish i have focused more on feature engineering (may be in the next competition).
3. Model stacking is something that seems to be promising. I did not get a chance to implement it here. 

I will post my codes soon on the forum.

Best,
abhijit