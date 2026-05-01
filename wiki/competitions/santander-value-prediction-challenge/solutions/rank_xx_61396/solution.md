# Special Sauce - the Santander Process is a Time Series

- **Author:** Scrooge
- **Date:** 2018-07-18T21:05:56.217Z
- **Topic ID:** 61396
- **URL:** https://www.kaggle.com/competitions/santander-value-prediction-challenge/discussion/61396
---

&gt; I know which customers the sales people should first contact with a friendly
&gt; call tomorrow. Sales go up. Happy bank. Thanks for the prize money.
&gt; 
&gt; said a good programmer probably

Now, lets' explain HOW and WHY her model works...

Let's start at the target value. 


----------


How does a bank measure customer value?
----------------------------------------

(multiple choice - choose the best answer)

(a) The number of times they visit

(b) The size of their transactions

(c) The size of their balance

(d) The number of products they have

(e) The time to respond to a particular incentive offer

(f) Their bank balance

Answer - (e) The time to respond to a particular incentive offer


----------


The Target
----------

The most valued customers have the smallest target values. The target for each observation is the time it takes for a customer to accept an offer after it has been put forward by the bank. The target(customer value) could actually be the time it take to "click" on an "accept" button, or take out a line of credit application. The details are unimportant right now. Also, the probability of the customer accepting the offer decreases with time (*vide infra*). The goal is to identify customers who decide quickly, and determine what factors drive the customers who don't.

Relibility analysis and fraud detection tells me the backstory. I can tell a lot about any process because each type of measurement in a dataset will follow a known probability distribution. Log-normal distrbutions, for example, would mean these data are financial transactions. Poisson means events arriving in a time period. This is the basis of fraud detection, reliability analysis, manufacturing, web traffic, sentiment analysis - pretty well all data analytics. When I first looked at the very peaked target data with a high number of zeros, it reminded me of datasets I had seen in reliability analysis: no negative values, large number of zeros, continuous data, peaked at the low end and very non-normal. It was not multimodal. It has some peaks in the raw data, true, but that is an artifact of the granularity of the data collection.

For the moment, forget about the order of the data and look at all the different probability distributions the data can take: Normal? Uniform(random)? Log-normal(close)? Exponential? Logistic? Weibull? Shifted versions of the above? Zeros coded as NAs? I used the ***fitdistplus*** package in **R** to investigate and looked at a LOT of probability plots. This analysis is robust to the presence of large numbers of values observed at fixed values, like 50000 or 200000.

Bingo!
------

A Weibull distribution with right censored data with NAs coded as zero perfectly fits the target values. The probability plot is a dead straight line from 0.60 to 99.4 percentile. Wait! ...AND variables - row and columns too?  If there is fake data, I can't find it, and I'm talking forensically. Weibull distributions are observed for time durations for an event to occur. **Wow, it's all time data**.

Weibull distributions have two parameters, scale and shape. Scale gives the..., well scale. The shape parameter determines if it is peaked at low values, or more bell shaped. The Weibull distributions for all data here is close enough to unity that the closely related log-normal distribution seems sort of OK - that is a red herring, but you can log-tranform the variables for convenience only.

Back to the Weibull shape parameter. In this data it is always less than unity (0.60-0.70) meaning whatever the process is, the probability for the event to occur is not random, and tends to fade with time. This is true for the target and all rows and columns of the data. This is reasonable that the attractiveness of an offering would fade in time. See that it looks like the blue line here.
![Weibull distributions][1]

The Model
---------

&gt; The time to respond to a particular incentive offer **given a
&gt; transaction history**

This Kaggle is designed to investigate the effect that time-related events like transaction  history(engagement), promotional offers, coupons, or email blasts have on the time customers take to accept something quickly.

This might explain a few things.

- Given that high value customers have very low target values, I want the score to be logRMSE so I don't lose my high value customers with low target values at the expense of my low values customers with extremely high target values. That would happen if I scored using RMSE.
- Why there are about 41 variables with a large number of interactions and the frequency drops off sharply. Are these special offers to all customers?
- Why the target is the last event logged in the customer stream, or close to it given data granularity.
- Why the target seems to be the t(f190486d6)+2 event. Customers who click quickly in the recent past tend to continue to click quickly.
- Why the median value of the variables is a good predictor - middle of the road customers continue to be middle of the road.
- Why I can get a decent model using only the summary statistics of the variable percentiles of the distributions for each customer and their click count (i.e. P05, P10, P20..., P90, P95, Count) while ignoring each individual variable.
- Why the event count (click rate) sort of drives the target response.
- Why short duration is of interest value (event probability fades with time).
- Why there are NO negative correlations in the Xs.
- Why there are high counts of some values - observations were binned during parts of data collection (during training). Also why peaked values of some observations like 60000 don't effect the probability curve.
- Why a decent model can be derived from only the total click count and the average time to respond.

New things to look for and to consider:

- If this is an event log of the history of individual decisions by the customers, then I have to figure out how it is coded for each event. 
- I can sort events by time for each customer, but I have to keep in mind that the column order for each observation might mean something, like a limited time special interest rate offer.
- Does the time between the last two or three transactions drive the target?
- Consider the time since the last offer as driving engagement
- Is there a group of high value customers who are special and get more offers?
- If this is an event log, then I must also keep in mind that this training set is only the customers who did eventually respond - it does not include those that didn't.
- My model must probably have the capability to predict customers who, when presenting these interaction histories, do NOT accept this final offer and have a extremely high value or zero for the target.

Happy Kaggling,

Scrooge


  [1]: https://upload.wikimedia.org/wikipedia/commons/thumb/5/58/Weibull_PDF.svg/650px-Weibull_PDF.svg.png