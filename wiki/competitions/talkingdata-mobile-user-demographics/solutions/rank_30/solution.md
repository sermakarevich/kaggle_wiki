# My approach of single model with 2.234 public LB (without leak)

- **Author:** Yiyun Chen
- **Date:** 2016-09-06T22:47:49.477Z
- **Topic ID:** 23424
- **URL:** https://www.kaggle.com/competitions/talkingdata-mobile-user-demographics/discussion/23424
---

Hi, I want to share my approach of single model with 2.23390 public LB without leak. 

First I split the data into two parts, with events and without events.

For without events part, I train only on phone brand and phone model. I use 1 NN and 1 XGB and train on all the training data. The weighted average can reach 2.38409 public LB.

For with events part, I have several versions of features.

1, one hot of app, app labels, hours, day of the week ; entropy of app, app label, hours, day of the week ; count of app, app labels ; average of non zero longitude and latitude (if all the longitude, latitude of a device is 0,0, then I mark it in a binary column called 'missing longitude latitude') ; phone brand and phone model; For this version, all the apps are installed ones.

2, similar to 1, but use TF-IDF for app labels

3, similar to 1, and also create features for active apps

4, similar to 1, and also add TF-IDF for label categories (the text description)

Among them, version 1 with NN with 1024*128 (two hidden layers) and dropout 0.8, 0.5, activition sigmoid, performs the best. It has 5 fold CV as 1.918 for the data with events. Combined with the data without events, it can reach 2.23390 public LB.  If we run it with different seeds 10 times , it can reach 2.23210 public LB, which ranks about 30 on the leaderboard before the leak, and the total running time is about 2 hours on gtx 980ti.

I'm not good at stacking models. I use the different versions of features and train them using NN and XGB and only reach 2.227 public LB. I think the reason may be for the data without event, I always use the same prediction. In other words, I only stack models on data with events, which is only about 30% of the data.

Hope this helps.

