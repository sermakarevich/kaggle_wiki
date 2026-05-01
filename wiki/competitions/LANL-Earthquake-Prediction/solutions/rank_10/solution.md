# Top 10 - Solution - Giba and Amjad

- **Author:** Giba
- **Date:** 2019-06-04T17:35:10.707Z
- **Topic ID:** 94466
- **URL:** https://www.kaggle.com/competitions/LANL-Earthquake-Prediction/discussion/94466
---

I joined later this competition, but I found its interesting in the end. Fortunately my team mate had build hundreds of good features based on wavelet decomposition that worked very well, but I will let Amjad describe it in a separate post [here](https://www.kaggle.com/c/LANL-Earthquake-Prediction/discussion/94467#latest-543680) and feature engineering [here](https://www.kaggle.com/amjad85/10th-place-feature-engineering?scriptVersionId=15179664) . Thanks @amjad85 !

Our Top10 solution is basically a blend of 2 LGB models trained from 2 very similar datasets (build from different wavelet transformations). The trick we used is to adapt the mean of the predictions to match the mean of the testset as described in the p4677 paper. Using the paper we measured and calculated the mean to be around 6.51 and used it in our final submission. After the end we realized that the mean is a bit less than that.

The equation used to post- process the top-10 solution was:
ypred = ypred * 6.51 / mean(ypred)

Also we normalized all time_to_failure target of all quakes to 1.  It improved our CV score by 0.01+ but it showed the opposite behavior in Private LB. Using the original target scored 0.01 better in Private than normalized target.

Also I found that LGB parameter must be very conservative and you must add a lot of regularization to work well. I finished using: 

`objective="gamma",
max_depth = -1,
feature_fraction = 0.025,
bagging_fraction = 0.250,
bagging_freq     = 1,
num_leaves = 7,
min_data_in_bin = 2,
max_bin = 25,
min_data_in_leaf = 4,
lambda_l1 = 1.1,
lambda_l2 = 0.1,
learning_rate=0.01`

To find best features and LGB parameters we used a nested based CV schema. 
We split trainset in two random parts: a train with 10 quakes and a validation with 7 quakes.
We perform that split 30 times choosing 30 different pairs of train and valid sets.
So for each run we perform Kfold CV in the trainset and use early stop to find the best iteration only using train folds like lgb.cv function. Then using the models trained on train we predict on the valid set and apply the post processing knowing a-priori the validset mean (similar of what we have for testset thought p4677 paper).
Then we average the 30 runs results. 
Its relatively stable and provided us a good way to evaluate the parameter and features. 
Based on that and other experiments we decided to drop from the datasets all the statistical features calculated before.

Some experiment that didn't worked:
- DeepLearning: our best DL models scored around 1.498
- Reverse engineering testset segments order using DL.
- Use lgb weights to try to match testset mean.

[This](https://www.kaggle.com/titericz/top-1-lb-2-252-private) is a kernel showing a single model performing top 1 with the post-processing trick

Post mortem 1:  The validation technique we performed is very good to validate our parameters, features and post-processing approach. But once we finish doing that, its usual to refit the model using all data available in trainset. I just forgot to do that step and submitted our final solution using models trained on 60% of the trainset. Performing the full trainset fit we would have placed #2 :_(

Post mortem 2:  Using the mean test of 6.3 would have placed us in the money :_(

Post mortem 3:  Using the mean test of 6.3 and training on 100% of the trainset will bring a single model winner [here](https://www.kaggle.com/titericz/top-1-lb-2-252-private)