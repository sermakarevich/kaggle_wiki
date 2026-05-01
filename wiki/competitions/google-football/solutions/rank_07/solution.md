# s_toppo: 7th Place Solution

- **Author:** s_shohei
- **Date:** 2020-12-02T11:29:09.687Z
- **Topic ID:** 200912
- **URL:** https://www.kaggle.com/competitions/google-football/discussion/200912
---

### Summary
Our approach is based on imitating top team's replay.  
[Here](https://www.kaggle.com/iiyamaiiyama/s-toppo-solution-lb-1400?scriptVersionId=48345332) is our end-to-end notebook(except collecting episodes) which learned from SaltyFish, scores LB 1400 so far.  

### Things worked
* GBDT(both LightGBM and CatBoost worked well)
* Imitating WeKick or SaltyFish gives excellent result
* Discard frames of idle, release_direction, release_dribble, dribble
* Feature engineering(see notebook)
* The more episodes collected, the better the result
* Clustering Agents(see below)

#### Clustering agents
There are not enough episodes from one agent(submission), then we decided to combine multiple agents' episodes.  
We found naive aggregation of agents(its episodes) lead to poor result(both validation and LB score).  
So we clustered these agents by its action distribution.  
[Here](https://www.kaggle.com/iiyamaiiyama/clustering-agents?scriptVersionId=48346260) is an example notebook of WeKick's replay.

### Things not worked
* Y-invert augmentation
* Y-invert-TTA

### Things we haven't tried
* CNN based feature extraction/prediction
* Average K-Fold models(we struggled to fit our model in 100MB and 0.5sec/f restriction)

Special thanks WeKick and SaltyFish for your strong agents,  
and my teammate @masatomatsui .