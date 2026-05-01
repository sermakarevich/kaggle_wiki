# 5th place solution (0.9836 with pure feature engineering)

- **Author:** mamas
- **Date:** 2018-05-09T13:15:27.740Z
- **Topic ID:** 56406
- **URL:** https://www.kaggle.com/competitions/talkingdata-adtracking-fraud-detection/discussion/56406
---

Thank you my briliant team, all teams who competed with us, and all people in the competition. 
and Congrats Danijel, who became grandmaster in this competition! <br>
It's my first Kaggle competition and I'm really happy to get 5th in this competition. <br>
My model is based on simple LightGBM, with lotta feature engineering. I made 2 models, one with 561 features, the other with 695 features. but increasing the number of features from 561 to 695 gave very small score up, so I'll explain only about 561 features model. <br>
I posted the '9836\_features.txt', which shows the feature name and the importance(num\_split). <br>

# Features (only effective ones)
actually I made more than 30 types of features. Here I show the 6 types which are effective.

## 1. time\_diff\_k\_for, time\_diff\_k\_back
time\_diff\_1\_for means the click time difference with next click, <br>
time\_diff\_1\_back means the click time difference with previous click. <br>
time\_diff\_2\_for means the click time difference with next next click. <br>
when k = 1, 2, it is very effective.<br>

## 2. nunique\_counts\_ratio, 3. top\_counts\_ratio, 4. top10\_hoge
For example, if specific ip has 100 samples and the distribution of the device is <br>
2(30 samples), 3(25 samples), 5(20 samples), 7(15 samples), 8(10 samples), <br>
nunique\_counts is 5, nunique\_counts\_ratio is 0.02, top\_counts is 30, top\_counts\_ratio is 0.3, <br>
top2\_counts is 25, top2\_counts\_ratio is 0.25, top3\_counts is 15, top3\_counts\_ratio is 0.15. <br>
top\_device is 2, top2\_device is 3, top3\_device is 5, top4\_device is 7, top5\_device is 8. <br>

## 5. tdf\_top\_counts\_ratio
sometimes, there are ip or (ip, os, device) that has always similar timedeltas. for example, if specific ip's click log is like this, <br>
00:00:00 <br>
00:00:05 <br>
00:00:10 <br>
00:00:15 <br>
they always have 5 sec timedeltas. <br>
so, I got top\_counts, top2\_counts, top3\_counts from timedeltas.<br>

## 6. lagged\_dl\_counts\_ratio
lagged target encoding. <br>
in day1, this features are missing. <br>
for day2, I used target mean in day1. <br>
for day3, I used target mean in day2. <br>
for day4, I used target mean in day3.<br>

# Adding Features &amp; Feature selection
I tried many patterns and select features using feature\_importances, which were really time consuming. I made more than 7000 features, but most of the experiments failed.<br>

#Ensemble
As https://www.kaggle.com/c/talkingdata-adtracking-fraud-detection/discussion/56319 says, Michael's blend NN improved the score and finally got 0.9840 :)

#Comments
I tried very hard to deal with duplicate problem, but finally couldn't find the leak. <br>
I was very sad to see this. We could have won this competition if we had noticed it... <br>
https://www.kaggle.com/c/talkingdata-adtracking-fraud-detection/discussion/56268 <br>
Anyway I really enjoyed my first kaggle competition, I'll continue kaggle and want to win the next competition. <br>
<h3>Thanks all, see you again!</h3>
