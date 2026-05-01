# 79th Place Solution

- **Author:** Manoj Prabhakar
- **Date:** 2022-04-04T14:01:20.907Z
- **Topic ID:** 316896
- **URL:** https://www.kaggle.com/competitions/womens-march-mania-2022/discussion/316896
---

Congrats to winners. Looking forward to reading their winning solution. 

This is the first time, I participated in this competition. It was a great learning about Basketball. 

My final model was ensemble of 3 models (LGB, XGB and Logistic regression). 

15 features - LGB/XGB/Logistic Regression - Top 3 variables in LGB/XGB based on feature importance and 4 variables in Logistic Regression based on significance. Adding more variables was increasing log loss. So had to reduce the variables. 

The predictions were averaged for final prediction. 

What didn't work?

Tried Adaboost, Random Forest, SVM, Ridge - The log loss was high for these models in last year's results. 

Capping extreme predictions. 

Changed winning team to other team where probability was hovering around 0.475 to 0.525.. (Would have worked in Men's competition, didn't work in  women's competition though)

Plans for next year:

Create better features.


