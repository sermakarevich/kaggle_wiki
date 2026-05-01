# Apology,Story and solution summary

- **Author:** Ellioz
- **Date:** 2016-09-01T13:22:46.380Z
- **Topic ID:** 23255
- **URL:** https://www.kaggle.com/competitions/grupo-bimbo-inventory-demand/discussion/23255
---

I am from a team which removed by the Admin, I must make a apology to everyone at first.

I will share my story and make a summary in this post.

I am from a little group of guys interesting in machine learning and deep learning,we take part in this competition for a simple and a little crazy idea: Why can not we built a framework to generate and find features and train the model automatically on large dataset?<br/>
So we start the competition in our group with each other as a game (and a little bet on the result) it is a very good dataset, it is large, we need to predict ahead two week. 

In the first week, my score is very pool, 600+ on LB, after some very very hard work, I try to generated 1000+ features and can evaluate on my 32G RAM computer, find it very effective, in last two weeks of the before the end of the competition, I can get 0.430 score on LB, I found the guys in our group can manage large features can get 0.428 score and even better 0.427 in a single model (perhaps top 3-4 in private LB).

From that point, We begin analyze the rule of the Kaggle, we found we must team up, but we found the total submissions is exceed the max times allowed. If we team up into 2 or 3 team, we still be treated as multi accounts holder. 

So, I refuse the team up request from others, we don’t want affect them, and I realize It is unfair to keep us all at the top of LB, so I select the model I think will be drop to 200+ in last minutes, but some of us refuse to do so, because they think they get the score independently, they want to see which position will be on private LB. Perhaps, they are wrong, although we did not exchange codes and “features” even now.

After the final result came out, We discussed the rule of the kaggle carefully, and refer to other competitions, we decide not contact compliance team, because we checked the submission files of us, I find the correlation is so high(0.95, 0.99+), we can not prove we do the work independently. After I try to train a deep learning model use my feature vectors, I find the correlation is very very low. We realize we have no hope. Let alone we submit on some computers with same IP even in  the same browser……………such a mess! We must obey the rule!

I train two models:<br/>
the first one: use 3-8 weeks data to train week 9 and predict 10 and 11.<br/>
the second one: use 3-7 weeks to train 8-9 and predict 10 and 11.

We fount that if we generate more features for selection, the correlation of results increase, even we use different code use different data (model 1 and model 2).

And I tried to test it on other competition which has been finished in these weeks such as Santander customer satisfaction (3000+ features automatically), we find we can get high score and the submission is highly correlated…….I guess, perhaps,our idea and algorithm grasped the some hidden magic of the dataset automatically as deep learning… If the features are good , they must be generated and selected by the model.

It is really a very hard work, 40+ days and nights…. thousands lines of codes, exciting time and sorry time…

Apologies to all of kagglers and thanks for the kaggle.com and bimbo provide such a good competition, I learned a lot from this competition.

Congratulations to the winners!
