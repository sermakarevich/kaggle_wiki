# 2nd Place Solution

- **Author:** Tom Van de Wiele
- **Date:** 2016-12-22T13:26:00.163Z
- **Topic ID:** 26824
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/26824

**GitHub links found:**
- https://github.com/ttvand/Santander-Product-Recommendation

---

Congratulations to all contestants, you made this another great competition where I learned a lot from the amazing knowledge sharing. Idle_speculation was substantially ahead of the rest in the end on the private leaderboard and I look forward to learn about his approach. The fight with Jack for the second spot was decided by a coin toss so I hope luck will be on his side in the next competition. Thank you Santander for hosting this cool competition. The funny thing is that I would never have participated had I not quit my pilgrimmage on the famous Spanish "Camino del Norte" because of food poisoning in... Santander :-D

I am very happy with the second spot but I would be lying if I said that I hadn’t hoped for more for a long time. There was a large gap between first and second for several weeks but this competition lasted a couple of days too long for me to secure the top seat. I was able to make great progress during my first 10 days and could only achieve minor improvements during the last four weeks.

In this topic I intend to discuss how I approached the feature engineering, the base model building and combination of the models as well as the major post processing rules of the predictions.

**Feature Engineering and exploratory analysis**

Most of the valuable features are present in the lag information of previously owned products. I posted a basic version of my exploratory analysis in an earlier [post][1] and have now uploaded the [full version][2] which allows a richer analysis and can for example be used to study the fascinating age distribution of users that buy nom_pens in a certain month but don't buy nomina. I added lagged features of all products and also included features of the number of months since the (second) last positive (new product) and negative (dropped product) flanks. The counts of the positive and negative flanks during the entire lag period were also added as features for all the products as well as the number of positive/negative flanks for the combination of all products in several lags. One interesting observation was the fact that the income (renta) was non-unique for about 30% of the user base where most duplicates occured in pairs and groups<10. I assumed that these represented people from the same household and could result in valuable features since people in the same household could show related patterns. Sadly all of the features I tried added little value.

**Base models**

I built xgboost models for all 24 products for all of the 16 months that showed positive flanks (Feb 15 - May 16). **My main idea here was to use all the available data, both in the features as well as in the positive flanks**. This means that the models trained on for example June 15 were trained using 5 lag months of data and the models of May 16 used 16 lag months of data. Initially I was using a "marginal" model to calculate the probability of any positive flank and a "conditional" model to calculate the probability of a product positive flank given at least one positive flank but I found that I got consistently better results when modeling using all of the data (the "joint" model).

The hyperparameters were decided based on the number of training positive flanks, the more positive flanks I observed in the train data, the deeper the trees.

All models were built using all of the train data as well as on 10 random folds. 
I tried several ways to stack the base model predictions but it seemed that the pattern differences were too variable over time for the value of stacking to kick in compared to a weighted average of the base model predictions.

I tried to bootstrap the base models but this gave results that were consistently worse. I am curious if anybody got bootstrapping to work in this setting.

**Base model combination**

The base models from the previous section were fit to the test data where the number of used test lags was set to the number of lags in the train data. Most weight was given to June 15 but other months all contained valuable information too although I set the weight to zero for products where the patterns changed over time. In this respect it was a good idea to look at the data interactively. The [second shiny application][3] compares the base model predictions on the test set for the most important products and also shows other base model related information such as the confidence in the predictions. 

Different weights were used for different products. Cco showed particularly different behavior in June and December 15 compared to other months and it seemed like a mixed distribution of typical cco patterns and end of (tax) year specific patterns.

Some product positive flanks such as nomina and nom_pens mostly rely on information from the previous lag but product positive flanks like recibo get more confident when more lag information is available. Let's say for example that recibo was dropped in Oct 15 and picked up in Nov 15. The June 15 model would not be able to use this information since only 5 test lag months are used to evaluate the model on the test set (Jan 15 - May 15). In these cases I adjusted the probability to the probabilities of the models that use more data in some of my submissions.

**Post-processing**

At this point in the pipeline there are positive flank probabilities for all users and products. Four more steps were taken before ranking the products by probability:

 1. Confidence incorporation: Through a simulation study I was able to confirm my suspicion that in order to optimize the expected MAP, less confident predictions should be shrunk with respect to more confident predictions. I applied this in some of my submissions and this added limited but significant value to the final ensembles.

 2. Normalisation: The probabilities are transformed by elevating them to an exponent such that the sum of the product probabilities matches the extrapolated public leaderboard count. An exponential transformation has the benefit over a linear transformation that it mostly affects low probabilities. Here it was important to realise that the probed public leaderboard scores don't translate directly into positive leaderboard counts. Products like nomina which are frequently bought together with nom_pens and cno to less extent are thus more probable than their relative MAP contribution.

 3. Like BreakfastPirate mentioned: nomina is never bought without nom_pens if nom_pens was not owned in the previous month. I simply swapped their predicted probabilities if nomina was ever ranked above nom_pens and if both were not owned in the previous month.

 4. MAP optimization: Imagine this situation: cco has a positive flank probability of 0.3 and nomina and nom_pens both have a probability of 0.4 but they always share the same value. All other product probabilities are assumed to be zero. Which one should you rank on top in this situation? cco! Do the math :) I also closed "gaps" between nomina and nom_pens when the relative probability difference was limited. This MAP optimization had great effects in local validation (~0.2% boost) but limited value on the leaderboard. I guess this was mainly because of bias in the predictions. Anyway, trying many unrelated approaches is always good with the final ensemble in mind.

**Ensembling**

I submitted two ensembles: one using my last 26 submissions where the weighted probability was calculated and where the weights were calculated based on the correlation with the other submissions and the public leaderboard score. The second ensemble consisted of a manual selection of 4 of these 26 submissions that were again selected and weighted using their correlation with other submissions and public leaderboard feedback.

Link to the code on [GitHub][4].
Extended story on [my blog][5].


  [1]: https://www.kaggle.com/c/santander-product-recommendation/forums/t/25831/interactive-exploratory-analysis-using-a-shiny-app?forumMessageId=146781#post146781
  [2]: https://tvdwiele.shinyapps.io/Santander-Product-Recommendation/
  [3]: https://tvdwiele.shinyapps.io/Santander-Product-Recommendations-MonthModels/
  [4]: https://github.com/ttvand/Santander-Product-Recommendation
  [5]: https://ttvand.github.io/Second-place-in-the-Santander-product-Recommendation-Kaggle-competition/