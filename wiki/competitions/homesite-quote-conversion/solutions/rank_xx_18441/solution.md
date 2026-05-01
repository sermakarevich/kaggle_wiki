# How to get to 0.96814 and a question of adding features

- **Author:** narsil (jobs-in-data.com)
- **Date:** 2016-01-18T09:00:36.370Z
- **Topic ID:** 18441
- **URL:** https://www.kaggle.com/competitions/homesite-quote-conversion/discussion/18441
---

Hello.
I wanted to share with you some testing results

1.	I started with version 8 of a XGBoost stop script presented by Shize Su (great job!). https://www.kaggle.com/sushize/homesite-quote-conversion/xgb-stop
This gave me LB of 0.96803, a result shared with other adopters of this script. Although the script claims to achieve 0.96817, Windows 7 users for some reason get 0.96803 on LB.

2.	Then I converted NAs into “-1” instead of “0”, as per suggestion from yilisg in his great post 
https://www.kaggle.com/c/homesite-quote-conversion/forums/t/18225/two-insights-for-0-96852
This boosted LB from 0.96803 to 0.96809

3.	Then I changed the number of rounds from 1800 to 3000. 
This boosted LB from 0.96809 to 0.96814

4.	Then I added a new feature: counting missing values for observations (summing 0 and -1 across observations). I omitted quote conversion flag in counting 0, to prevent leakage.
This decreased LB from 0.96814 to 0.96792. My question is the following: How can adding a new feature can decrease a LB? (assuming no leakage of information from conversion flag to the new feature). I thought in the worst case the LB won’t change, and adding new feature (especially recommended by others) should improve the LB, but it didn’t. Any  ideas why?
