# Simple model solution: 0.0305221- Top 5%

- **Author:** Max
- **Date:** 2016-12-22T01:18:57.180Z
- **Topic ID:** 26789
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/26789
---

Hi Kagglers !

First, thanks to everybody and all the help that was shared on the forum.

I wanted to expose my solution as it is a single xgboost model which got me quite far. I think, by its simplicity, that it can be interesting to some.

**Overview :** Single XGBoost model trained on May to December, lag5& lag3 for all products, lag-1 of consumer characteristics from the test file and... that's pretty much it

 **1. Cleaning :** Stripping of all columns, split of dates, removing consumer with missing rows and once the featuring is done, those who will buy nothing. As XGBoost handles NA, i did not go any farther

 **2. Features :** missing renta filled with average of the province (Thanks Alan (AJ) Pryor, Jr. !), 'will_buy' column with the bought products of next month, total products, Lag5 & 3 of all products (did not have time to add all the lags, unfortunately), lag2 of age, renta, total_products and future characteristics from next month.

All categoricals where One Hot encoded, and their values with the less impact (canal_entrada & nomprov) agregated in an "other" column instead of being ignored

-- Cleaning and feature generation were processed in chunks to allow fast iteration / testing

 **3. Fit** : With may to December, 5 folds CV, mlogloss metric

So, pretty simple and in the end, quite efficient

Special thanks to Alan (AJ) Pryor, Jr. !, Tom Van de Wiele and BreakfastPirate for their huge help on the forum