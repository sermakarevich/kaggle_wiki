# My Learnings from 18th place solution

- **Author:** SVJ24
- **Date:** 2017-08-15T07:33:16.367Z
- **Topic ID:** 38120
- **URL:** https://www.kaggle.com/competitions/basket-analysis/discussion/38120
---

My solution was nothing fancy, a single lightgbm model with Faron's F1 optimization code. I ended up creating more that 170 features in the end, but doing feature selection became very difficult with them in the end. Apart from the common frequency/distribution and interaction based features here are some interesting features that I created:

 - **product name length:** seems weird why this should matter but it did improve the model a little bit
 - **product name rarity:** basically mean of idf of each word in a product (I guess these features help captures people who are connoisseurs of exotic products)
 - **product/user/aisle/department cluster** based on their word2vec
 - **product similarity with none:** captures if the product is usually present in orders with no reorder
  - product vector * user vector
 - product organic/gluten_free

Apart from these I created many features to capture recency, streak and past order similarity and diversity which helped.
 
Another thing that I tried was a voting ensemble of my final submissions which gave me decent lift on public LB whenever there was enough diversity in submissions (roughly 0.0005-0.001)...but in the end apparently my best ensemble was overfitting and would have dropped me 20 positions had I not selected my single best model (4th best submission on public LB) also.

Finally I had a lot of fun with this competition especially because of the clean and un-anonymised  and learned a lot from all the insightful discussions on the forums.

Thank You