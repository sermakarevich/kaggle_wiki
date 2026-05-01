# 2nd place solution | team brain-afk

- **Author:** Faron
- **Date:** 2017-01-21T15:53:22.413Z
- **Topic ID:** 27977
- **URL:** https://www.kaggle.com/competitions/outbrain-click-prediction/discussion/27977

**GitHub links found:**
- https://github.com/alno/kaggle-outbrain-click-prediction
- https://github.com/alno/batch-learn

---

Hi fellow kagglers,

Before starting ... a big thanks to Outbrain and Kaggle for hosting this competition.  Also congratulations to code monkeys for a well deserved win, to Three Data Points and last but not least to my teammates: This has been a really fun competition, the teamwork was just great and there was plenty of things to learn.

Our solution involved a lot of feature engineering, model diversity, stacking and a custum implementation of FFM by Alexey, which allowed very fast iterations and yielded a very strong single model at the end.

<br>**Our most important features**<br>

 - rcarson's leak feature. This was very strong. It was slightly
   improved by    bucketing it into rows where the page_view doc was
   before, 1 hour after, 1 day after and > 1 day after the display
   timestamp.
 - Competing ads – on each row, we hashed each individual competing ad
   as a feature in FFM.
 - Hashed all combinations of the document/traffic_source clicked by a
   user in     page_views. So if a user came to a document from
   'search', it would be treated differently to a user coming to the
   same document from 'internal'. Any documents occurring less than 80
   times in events were dropped.
 - Hashed sources (from documents_meta) of all the page view
   documents for each user. This gave slight improvement, perhaps due to
   the fact that it better captured rare documents.
 - One hour after clicks – hashed as a new feature the documents clicked
   by a user within one hour of the ad click. This is a form of leak, as
   it is likely after clicking the ad, there are further links in the ad
   to other documents, or users search content related to the    ad.
 - Interaction of ad_doc_category and doc_category. Weekdays – worked
   well in the stack – and hour.
 - Log of time difference between display doc creation time and current
   time; as well as difference between display doc creation time and ad
   doc creation time Within     page_views, if user viewed ad documents
   of the same publisher, or same source
 - Flags, if user viewed ad documents of similar
   category, or similar topic.
 - Flags, if user viewed this ad in the past, if he
   clicked it in the past; Same for publisher, source, category and
   topic.
 - Flags, if the user viewed this ad in the future, same for ad doc, or if user not
   viewed this ad in the future, but viewed ads of the same campaign.
 
<br>**Models used @ L1**<br>

 - LibFFM
 - Vowpal Wabbit FTRL as well as tingrtu's version
 - Liblinear
 - XGBoost
 - Keras
 - Logistic regression
 - SVC

As mentioned above, Alexey wrote a custom version of FFM which was much faster and consumed considerably less memory. This will be published soon on github for reuse. 

<br>**CV & Meta Modelling**<br>
We used a subset of around 6M rows as our validation set, which we sampled according to the structure of the given test test (2 future days, 50% common days / 50% future days rows). Additionally, we used a training subset of around 14M rows in order to be able to test new ideas faster. 

Before our team merge with Alexey, stacking around 20 L1-models on this 6M-set has given us a gain of around 0.003 at the public leaderboard. For that, we used a blend of Xgb & Keras models trained on the 6M set at once (=> no common days / future days separation).

 During the last week, we improved our single model performance significantly and the gain from stacking decreased to roughly 0.001. On top of the L1-predictions we used normalized time as feature at L2, which yielded a gain of around 0.00020. 
Alexey had its own meta-stack ready by the time we merged, and we blended that into our final submission (both stacks showed low correlation until the very end of the competition, even though Alexey rebuilt his models for our 6M validation set). 


<br>**Final solution**<br>
Our final submission is a geometric mean blend of Alexey’s meta stack, a bagged XGBoost and a bagged Keras model. Weights have been chosen by gut feeling and LB scores (we had no out-of-fold predictions for L2 to optimize the weights on).

<br>**Best single model**<br>
Our best single model comes from Alexey's custom FFM implementation (2 times bagged). It scores 0.70017 at public LB and 0.70053 at private LB.

