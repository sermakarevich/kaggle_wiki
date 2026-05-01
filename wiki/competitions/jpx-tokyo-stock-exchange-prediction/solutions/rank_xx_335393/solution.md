# My summary of this competition

- **Author:** UKI
- **Date:** 2022-07-06T00:15:01.443Z
- **Topic ID:** 335393
- **URL:** https://www.kaggle.com/competitions/jpx-tokyo-stock-exchange-prediction/discussion/335393
---

Hi all,

First I'd like to thank the organizers.
I have been in 2nd prizes in both of past two JPX competitions, and I really enjoyed this competition very much too. I am a professional trader and applying machine learing to boost my performance. Actually I got much from the stock market.

It takes three months to get the final results in this competition, and I'd like to summarize my impressions of this competition while my memory is still fresh.


#### About the Competition Specifications

In my brief summary, 
- Out of 2,000 Japanese stocks, 
- long 200 stocks and short 200 stocks every day,
- evaluated by daily profit/loss Sharpe ratio over 3 months period.

Although finance competitions tend to be a game of luck, I felt that the following points were well thought out in task settings.



1) Reducing the impact of outliers by increasing the number of stocks in portfolio

For example, if the number of stocks is small, a participant who fortunately get stock in daily price limits will have a significant advantage. Increasing the number of stocks in portfolio can reduce the influence of outliers, and the forecasting performance can be measured much properly.



2) Evaluation by the Sharpe ratio

Evaluating by the mean or sum of profit/loss is unsane (see below).
The Sharpe ratio is calculated from the mean and standard deviation (=risk) of profit/loss.  Of these, the mean of profit/loss tends to vary widely over time, while the risk can be controlled by certain techniques.
We can improve our scores by risk controll. This is a competition that requires risk control skills.


3) Weighting
The 200 stocks to be long or short are not equal weighted, but rather linearly weighted.
This is another specification that requires portfolio construction skills.



#### What was important in the competition

As explained above, risk control was the most important aspect of the competition.
Risk control methods can be divided into "ex-ante" methods and "ex-post" methods, and in this case, one of the ex-post methods, Feature Neutralization (FN), was particularly effective.
(about FN you should see [here](https://www.kaggle.com/code/code1110/janestreet-avoid-overfit-feature-neutralization/notebook). )

The following is an example of my model.
The training period is until 2020-12-31, and the balance curve below is a completely out-of-sample (no leak).
The daily Sharpe ratio over 18 months period from January 2021 to June 2022 is greatly improved by FN, from 0.066 to 0.22 (yearly Sharpe from 1.04 to 3.49).

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1119191%2F4a1008c2d4416f958def02a10f4b479f%2Ffig01.png?generation=1657066045360125&alt=media)


#### Will the competition be a game of luck?

What will be the Sharpe ratio distribution of private period for the non-FN and FN models?
Predicting stock returns is a tricky business, and it is of course possible that the FN models will lose to the non-FN models depending on the market behavior during the private period.
Before submitting a model, we should be aware of the probability of such an event occurring.

As an example, I randomly picked up the daily profits and losses of the non-FN and FN models and compared their profit/loss mean's and Sharpe's distributions (bootstrap trial).

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1119191%2F1a3946883c8c2852502926486a07537d%2Ffig02.png?generation=1657066068629998&alt=media)

As can be seen from the above, if the mean of profit/loss is used as the evaluation metric, the non-FN model will have a longer tail in positive area. This means that the strategy of submitting a high variance model with no guesswork has an advantage (this is completely a game of luck).

On the other hand, when the Sharpe ratio is used as the evaluation metric as in this competition, the strategy of submitting a high variance model as described above won't be working.

In this random trial, the probability that the non-FN models performs better than the FN models in private period is about 20%. At this level, the participants' trial and error would be relatively rewarding result, I think.


#### Conclusion

The winning score, roughly estimated from the histogram above, could be at least 0.4 and possibly more than 0.5.
I think this competition is very well designed, but we still need a piece of luck in addition to skill to win a prize.

Good luck and blessings to all the participants,
and see you again in three months.
(I wish I won't be in 2nd prize any more...)
