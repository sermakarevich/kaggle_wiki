# #11 Solution and Code

- **Author:** Vopani
- **Date:** 2016-12-22T13:20:31.807Z
- **Topic ID:** 26823
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/26823

**GitHub links found:**
- https://github.com/rohanrao91/Kaggle_SantanderProductRecommendation

---

Hi,

We were quite late to the party, with our first 0.03+ submission just 8 days back. But, since then, we've been working day and (mainly) night, and are quite satisfied with the insights, models, progress and final results we managed to achieve.

Here are some key points of our approach:

* We modelled only 19 of the 24 target variables. Removed ahor, aval, deco, deme and viv, completely from the data.<br><br>

* We had two models, one using June-15 data, the other using May-16 data. This was key for us. The idea behind it was to capture seasonality using June and to capture trend using May.<br><br>

* We faced an interesting situation, where SRK's model on only new products always performed a bit worse compared to my model on the entire data. We couldn't really figure this part out, so we had to stick with my 'much longer' modelling time, unfortunately. I think we missed something here.<br><br>

* Main features for June model: Lag1 to Lag5 target variables (in the form of historic averages), raw features as numeric or label-encoded, count of products owned in previous months, 19-digit binary string of products owned in previous month, binary flag for new products. We had some other small minor features, but they were negligible.<br><br>

* Additional features for May model: Lag6, Lag9, Lag12 target variables (in the form of historic averages).<br><br>

* Our 10-fold CV scores moved in sync with the LB, so we kept faith in it. Bagging or parameter tuning did not give any improvement, so we spent most our time in feature engineering.<br><br>

* We did a very 'unnatural' form of ensembling the two models, which pushed our score from 0.0303 to 0.0306.<br><br>

While exploring the data, we found a glaring mix of seasonal and trend components.

It was evident that certain products have a very different distribution in June-15 compared to Jan-15 to May-15, so we termed them as ‘seasonal products’ and felt the seasonality model would do better, and certain products have a very different distribution in Jan-16 to May-16 compared to Jan-15 to May-15, so we termed them as ‘trend products’ and felt the trend model would do better.

We tested this by adding 50% of May-16 data to our June model and sure enough, we went from 0.0301 to 0.0303. Then, we built separate models for Jun and May, but the ensemble didn’t work. We weren’t surprised because June data is better for seasonal products, and May data is better for trend products. And vice-versa, June data is bad for trend products and May data is bad for seasonal products. So, they sort of cancelled each other out.

And that’s when SRK made a magical suggestion of ensembling the two models using different weights for each product individually. I was skeptical and unsure since this leads to the sum of probabilities of a customer across all products not equal to 1. But I guess since it is a recommendation challenge where we’ve to pick the ‘top’ products, this form of ensembling worked wonders.

Eg: cco and reca show sharp spikes in Jun-15, so we gave higher weightage to the seasonal model over the trend model for these products.
Similarly, dela and fond substantially decrease over the months upto May-16, so we gave higher weightage to the trend model over the seasonal model for these products.

Essentially, it helped the model give better weightage to seasonal and trend products.

You can find a complete working code here: https://github.com/rohanrao91/Kaggle_SantanderProductRecommendation

I’ve tried to squeeze in most of our main features in a single script for convenience and this scores ~ 0.03102 on the private LB (ranked ~ 11th or 12th).

Forgive me for the exorbitant number of times I’ve used the word ‘prev’ in the code :-)
Feel free to post any queries here or on GitHub, we’ll be happy to respond.

Thanks to SRK for teaming up, and it was a fun contest to collaborate and work on together. Thanks to Kaggle and Santander for the dataset and hosting this competition.

A little disappointed on being bumped out of Top-10, but it seems like [raddar wanted it more][1] than us, and I was just praying for a Top-13 finish so that I get my 5th gold and become a GrandMaster.

So I guess everyone goes home happy :-)<br>
Kudos to all the wonderful Kagglers who make the forums so resourceful. Wish you all Merry Christmas and Happy Holidays!

**P.S.** Interesting to see that at the time of posting this, the teams who have shared their solutions are #5, #7, #9, #11, #13. So, is it 'odd' to share your solution? ;-)


  [1]: https://www.kaggle.com/c/santander-product-recommendation/forums/t/26562/leaderboard-shakeup-with-map?forumMessageId=151709#post151709