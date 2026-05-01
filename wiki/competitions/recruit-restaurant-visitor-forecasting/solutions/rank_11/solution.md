# My first kaggle and 11th place solution sharing

- **Author:** Xiuqi
- **Date:** 2018-02-07T16:27:51.367Z
- **Topic ID:** 49177
- **URL:** https://www.kaggle.com/competitions/recruit-restaurant-visitor-forecasting/discussion/49177
---

Congrats to all the winners! Thanks to Kaggle and the Recruit Holdings!
It's my first kaggle competition, I learnt a lot from the discussion and public kernels. It's a great community! Thanks all ^_^

I used time series CV for my local CV. I mainly tuned my parameters based on the CV result for the 33 days starting from 12/29/2016 and 33 days ending on 04/22/2017 . My thought was New Year should share some similarity with Golden Week. And I also wanted to look at the CV result for the most recent period.

For feature engineering, I borrowed some features from 'surprise me'. A thing I found was those features['min_visitors', 'max_visitors','median_visitors','mean_visitors','count_observations'] brought my local CV score up significantly(~0.1).  I'm not sure why?
I excluded reservation data which was made for visit within 7 days  in training set to avoid overfitting.

I used the rolling weighted mean(similar to the method of hklee, I adjusted some parameters based on CV ) as a feature, which turned out to be a very important feature in my models.
I also used 'day to nearest holiday', 'day from nearest holiday' as my features, since I noticed there was some after-holiday effect in the data.
I added weather data(rain and avg temp) for 2 of my models. It improved the local CV for ~0.02.

I trained LGBM, XGB, RF and used the mean of the 3. I also added the prediction by prophet to my final submission. Adding prediction by prophet improved my private LB score from 0.511 to 0.509.

Happy Kaggling!

 

