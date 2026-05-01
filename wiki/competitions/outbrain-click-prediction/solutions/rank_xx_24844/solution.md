# Thinks I've tried that are no better than BTB (0.635)

- **Author:** Fractal Feelings
- **Date:** 2016-10-27T21:34:48.010Z
- **Topic ID:** 24844
- **URL:** https://www.kaggle.com/competitions/outbrain-click-prediction/discussion/24844
---

I've tried a number of different approach, none of which is better than the simple Popularity Recommender first implemented by Clustifier.

Since this is a large data set I'm using [GraphLab][1] and AWS spot instance with up to 32 cores and 64GB memory. This has allowed me to try the following:

1) ** [Popularity Recommender][2]**
This is the same algorithm as used in BTB by Clustifier but optimised in the GL library. It's one line of code and takes less than 2 min to create a model. My CV score was **0.6442** and the submission was  0.6352 (i.e., identical to the BTB). 

2) ** [Popularity Recommender][3]**
This ranks items according to its similarity to other items observed for the user in question.  For this I only used the training data where clicked ==1. This took less than a min to run and the CV score was **0.5219**

3) ** [Item Content Recommender][4] 
This algorithm computes the similarity between items using the content of each item.
This uses  nearest neighbours and in many cases took too long. Once simple version  took about 30 min and had a CV Score of **0.4617** at which point I gave up.

4) ** [Factorization Recommender][5]
This learns latent factors for each user and item and uses them to make predictions.

This took about 10 min and the best CV was 0.5965

5) Web page to Ad page similarity
For this I calculated the cosine similarity between the document metadata (i.e., topic, category, entity) for the web page the ads were shown in vs the web page the ad linked to, then used a boosted tree make predictions.  

Since this required a lot of joins I used a 10% subset of the data and the best CV was 0.480



  [1]: https://turi.com/
  [2]: https://turi.com/products/create/docs/generated/graphlab.recommender.item_similarity_recommender.ItemSimilarityRecommender.html
  [3]: https://turi.com/products/create/docs/generated/graphlab.recommender.item_similarity_recommender.ItemSimilarityRecommender.html
  [4]: https://turi.com/products/create/docs/generated/graphlab.recommender.item_content_recommender.ItemContentRecommender.html
  [5]: https://turi.com/products/create/docs/generated/graphlab.recommender.factorization_recommender.FactorizationRecommender.html