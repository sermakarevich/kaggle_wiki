# 4th Place Solution

- **Author:** yoniko
- **Date:** 2016-12-22T21:47:45.263Z
- **Topic ID:** 26845
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/26845

**GitHub links found:**
- https://github.com/yoniko/xgboost

---

I'd like to start by saying that this is my first competition and it was a hell of a ride. Props to everyone competing and participating in the discussions, it's been a pleasure to compete and learn from you guys.

During this competition I've tried multiple approaches, most of them have failed, my final best submission is actually pretty simple. I'll try to portray here what worked and what failed.

**Data**

After trying multiple approaches I've ended up using all the rows in which a product was added. In truth, most of my big public score bumps were just due to the fact that I've used more data (started with 200K rows, moved to 80% and then 100%).

Dealing with this kind of data on my laptop and in a time efficient manner required smart usage and tricks with numpy alongside using numba when applicable, I've learned alot about both.

Missing values were just left as-is (actually, based on a forum post, I've assigned -1 to missing values to free up space).

I've tried multiple cleaning techniques during this competition, the thing that bothered me the most was the fact that it seemed like some user-ids were re-used (seniority suddenly drops to 0 or they would disappear for a few months after going inactive, etc..) while some of the data (mostly age and income) seemed to belong to the old client. Trying to clean these turned out to only hurt my score, I still don't fully understand why.

One of the biggest problems I've had in this competition was having a reliable CV. Each time I thought I've figured something out, it turned out to be not consistent enough with the public. I ended up not having and just relying on my public score, I still feel sore about that.

**Features**

My most prominent features were:

 - Exponential weighted average of each product's presence per client as time goes. I've used two different alphas - 0.5 and 0.1 (tried others, but these two seemed to be the best). The reason I chose EWM is that I wanted features that could hold some temporal meaning but that would at the same time portray long lasting effect, and I wanted to do it a way that is least susceptible to the amount of given data points each time it's generated (for example, do I have 3 or 12 months of data for a given client).
 - Ratios of income to mean income of city, age group and join-channel.
 - Month & Year of current row (fecha_dato) - these ones are tricky as they might really hurt when overfitting. I've included them because I wanted the model to understand what's "special" in month 6 and how is 2016 different than 2015. This is due to the different trends observed in both. I feel like I've managed to achieve it.

Additional features were mostly similar to what others have used:

 - Lag products (didn't add much on top on the EWM).
 - Lag previous categorial data.
 - For every categorial data - was it changed since last month.

**Model**

I've implemented a custom objective function for XGBoost - "multi:map" which I ended up using for the last two weeks of the competition and my final submission. Basically, I wanted the LambdaRank with MAP objective function but using an interface similar to multiclass classification. The reasons being that using the normal rank:map objective required using groups, which basically meant I needed to multiply each row 24 times and assign some OHE to tell the model which product is being predicted (which also meant that I'd probably need my trees to be deeper). I've based my code on XGBoost's original rank:map implementation, but have changed the interface to receive row_num*n_classes labels so I could mark each row,class pair as pos/neg/don't-care (don't care was important as I truly didn't care about products that were present the month before).

My best submissions (which I ended up not choosing for private LB) scored 0.0313112 and was one XGBoost model with the multi:map objective, 400 estimators, 0.05 learning rate and depth 6.

I've also used simple ensembles (summing different models' values), those seemed to provide nice moderate bumps in public score.
As for post-processing I've only used the nomina => nom_pens rule, giving nom_pens the score of nomina if it's higher.

**Compute**
For most of this competition I've used a Macbook pro 15' with 16 GB Ram and a 2.5GHz Core i7.
At the last two weeks of the competition I've also used EC2 X1 instances at times.



Until next time, yoniko
