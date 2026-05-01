# The 11th place solution

- **Author:** DanilaSavenkov
- **Date:** 2017-07-12T14:32:02.047Z
- **Topic ID:** 36242
- **URL:** https://www.kaggle.com/competitions/mercedes-benz-greener-manufacturing/discussion/36242

**GitHub links found:**
- https://github.com/Danila89/kaggle_mercedes

---

The solution is here: https://github.com/Danila89/kaggle_mercedes/blob/master/solution_11_place.ipynb.
I found that putting the data on github is against the rules, so you can't just clone the repository and ran the code. You have to put the data in the right place (../input/), sorry for that.

The brief description:

1. I did not use probed values. At all.

2. The target's distribution consists of four components. Every estimator captures it: if you do cross_val_predict with any estimator and plot a histogram – you will observe 4 distinct components.

3. These components can be estimated particularly well using the X0 feature. This solution is a good baseline, here we are returning the group means by X0 and by doing this we split the components: https://www.kaggle.com/paulorzp/one-line-solution-in-python-lb-0-55453. Here you can find the approach I used to split the components: https://www.kaggle.com/daniel89/mercedes-cars-clustering/

4. The main question is how can we do inside this components. Actually we can do poor.

5. The main point of my solution is to investigate the clusters independently. I built four algorithms, I've tuned them independently, I've selected for them subsets of features and then combined the answers.

6. I ended with three clusters predicted by xgboost. They all used the entire training set to fit, but they had different parameters and the features for them also differ a bit. The fourth cluster was really very hard. I just return cluster mean for all such objects at the test set. Luckily it was the least populated cluster.

Now some details if someone is interested.

Cross-validation. It was really essential here. The leaderboard was absolutely uninformative due to the probing. The test set was of the same size as train set, public test set was only 0.2 of test, so we can't do anything without CV here. I used 10 times 5-fold cross-validation, 50 folds totally. I did not compare means, instead I calculated the t-statistic (scipy.stats.ttest_rel does it well in this case) and I tried to guide myself with this statistic. I tried not to go forward if the p-value was more than 0.05. And I tried to reduce the number of fits because I'm aware about the multiple testing problem. This framework was robust, it gave good results, I've managed to come to 0.58 local score without dropping the outlier.

However although I tried to do less fits, changed my random seeds for cv regularly, the overfitting has encountered. The problem was that by improving the score we are fitting better almost on outliers only. That's how I came to the second cv framework, suggested by Evgeny Patekha (https://www.kaggle.com/johnpateha) after the Sberbank competition. I've done cross_val_predict with xgboost and removed 1% of objects with the biggest errors. And tried to do everything the same on this subset. And I found that my feature selection was good mostly for outliers, the n_estimators was far to large (but the best on the entire dataset). I decided to trust the second cv framework, changed the parameters and feature subsets and that was my final submission.

The best feature selection for this problem for me was colsample_bytree=0.6, colsample_bylevel=0.8. I tried to add features greedy, tried the adddel method (adding, deleting, adding, etc.), tried shuffling the feature's value and see how does the cv changes. But in my case all these methods caused overfitting. The outliers overfitting.
I found that gamma parameter helps a lot in controlling the depth of the trees in xgboost. This parameter helped me a lot to increase my score.

I didn't use categorical features in the final submit. However I tried target encoding and it showed good results on the private leaderboard (0.55263). But it was not so good on cv and I didn't use it.

Thanks for reading, questions, suggestions and discussions are appreciated