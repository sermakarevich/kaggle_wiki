# 5th place solution (Kazanova|Faron) and some thoughts

- **Author:** Μαριος Μιχαηλιδης KazAnova
- **Date:** 2016-09-07T11:21:05.973Z
- **Topic ID:** 23445
- **URL:** https://www.kaggle.com/competitions/talkingdata-mobile-user-demographics/discussion/23445

**GitHub links found:**
- https://github.com/kaz-Anova/ensemble_amazon

---

This was a *controversial* competition, and partly it has left me with a bad taste in my mouth, because I saw many excellent data scientists having their ranks demolished after the leakage was found and personally (our team actually) because we spent lots of time to make useless models to try and maintain our ranks – it felt like a bad investment that we just had to somehow reverse! 

For these reasons (albeit the wrong reasons), this competition had me quite engaged both on the forums and on the court (!) and many things have been said. Let it be in the heat of the moment and I hope we can learn from this and improve processes so that we have more leaky-free competitions in the future. 

Irrespective of the leaky data (that needs to be prevented), I think that we (as competitors and data scientists) ought to think of leaks responsibly, because at the end of the day we care about the reputation of data science and what Kaggle stands for (as the home of data science) as well as the work that we do here, apart from the wasted hours producing non-useful models, it backfires on all of us when we cannot solve the host’s problems appropriately. Of course there will always be people that will try to leverage leaks to win competitions and money, but **this was not the intention** in this competition and with different handling we could possibly have saved ourselves the finish-line drama. 

We still ought to not let the competition finish without some solutions on the forums as it was great for most part of the challenge :)

We deem our solution before utilizing the leak to be 99.+% leak-free since all our models are bagged with shuffled data and we did not make use of any sort of local collaborative filtering that could potentially capture the leakage. We estimate our score would have been on public LB around 2.222 – 2.223. 

Feature-wise before leakage:
----------------------------

We produced device id features based on events such as : 

    count(*) as event_count,
    count(distinct(DAY)) as distinct_days,
    range(date) as range_date,
    min(date) as minimum_date,
    max(date) as maximum_date,
    min(hour) as minimum_hour,
    max(hour) as maximum_hour,

and some more date-based features (like how many events on hour ‘18’)

We encoded the brand device model in many different ways, such as creating likelihoods (based on gender) or creating averages (based on age) or combinations of both. We also use them as one-hot encoded variables too. 

We then created some aggregates based on event_id from app_event data , such as :

    count(*) as appevent_count,
    count(distinct(app_id))/count(*) as appid_proportion,
    mean(is_active) as appevent_meanactive,
    max(label_id) as appevent_maxlabel,
    mean(label_id_count) as appevent_labelcount,
    mean(app_count) as appevent_appcount,
    mean(app_active) as appevent_meanappactive,
    max(app_active) as appevent_maxappactive,
    range(app_active) as appevent_rangeappactive

And after joining back with event data, we created further aggregates as :

    sum(case when appevent_count = .  then 1 else 0 end)/ count(*) as appeventnull,
    mean(appevent_count) as mean_appevent_count,
    mean(appid_proportion) as mean_appid_proportion,
    mean(appevent_meanactive) as mean_appevent_meanactive,
    mean(appevent_maxlabel) as mean_appevent_maxlabel,
    mean(appevent_labelcount) as mean_appevent_labelcount,
    mean(appevent_meanappactive) as mean_appevent_meanappactive,
    mean(appevent_maxappactive) as mean_appevent_maxappactive,
    mean(appevent_rangeappactive) as mean_appevent_rangeappactive,
    
    min(appevent_count) as min_appevent_count,
    min(appid_proportion) as min_appid_proportion,
    min(appevent_meanactive) as min_appevent_meanactive,
    min(appevent_maxlabel) as min_appevent_maxlabel,
    min(appevent_labelcount) as min_appevent_labelcount,
    min(appevent_meanappactive) as min_appevent_meanappactive,
    min(appevent_maxappactive) as min_appevent_maxappactive,
    min(appevent_rangeappactive) as min_appevent_rangeappactive,
    
    range(appevent_count) as range_appevent_count,
    range(appid_proportion) as range_appid_proportion,
    range(appevent_meanactive) as range_appevent_meanactive,
    range(appevent_maxlabel) as range_appevent_maxlabel,
    range(appevent_labelcount) as range_appevent_labelcount,
    range(appevent_meanappactive) as range_appevent_meanappactive,
    range(appevent_maxappactive) as range_appevent_maxappactive,
    range(appevent_rangeappactive) as range_appevent_rangeappactive


On apps and labels we created various datasets:

Some are based on [Dune’s][1]  excellent [script][2] on the kernels (thank you Dune , proud to be a former teammate of yours :) )

Some others are based on tf-idf .

Others are based on tf-dif but maintaining some of the ordering within the event_id (like respecting the order the apps appear within an event id).

Some others we tried to create combinations of all possible apps that may appear within an event id .

For all of these we created some truncated svd outputs to work with densified data.

We built models on different variants and combinations of them. 

After the leakage:
------------------

We included row_id /n as feature. This gave +0.055 uplift to our xgboost (from 2.256 to 2.202 on public lb) model and and + 0.015 to nns (from 2.233 to 2.218).

We experimented with adding previous and next apps and labels’ sequences in each row before creating our tf-idfs …but if failed.

We also tried to include prediction from other models for +- observations for each sample…but also failed! 

Finally we created a simple flag that stated whether +-1 observation of each row shares the same brand or device and that gave a further 0.01 uplift on xgb but made nns slightly worse. It was verified on leader board

With the eye we could have reconstructed the order of the initial data within train-and-test, or we could have come up with some proxy rules to further reconstruct the order, but we thought that to be 

 1. Too time consuming to invest time to
 2. Completely ml-nonsense – e,g it would have been pure leakage – no
    data modelling whatsoever!

Models Before Leakage
------

As my ex-teamate [utility][3]  correctly [proclaimed][4]  

We (or at least I) don’t know how to look at the data and let the models make the work for me.

Hence, our initial ensemble would consist of more than 100 models (possibly much trimmed down via fs, we never finished that). 

Best model was an nn with 2 layers, rectifiers. (1000, 1000) with l2 regularization and 3 epocs (batch size 32) on dune’s data only with LB Public score 2.233. 

We built many other nns with slightly worse score with different architectures all 30-tmes bagged and shuffled using keras. 

Best xgboost was 2.256 but we did not really invest much (e.g. we thought this to be an nn-comeptition). This used many of the aggregate features we mentioned before + the likelihoods and the tf-idf data.

Linear models scored around 2.273.

We created many ETs, RFs, adas from sklearn.

We used libfm too. 

We build many models predicting AGE and Gender separately too, to be used as Meta features. 

Models AfterLeakage
------

All xgbs +0.055-0.065 . 

all nns + 0.01-.015

we just re-constructed the top 20 (based on performance) models via including the leakage and created a level 2 ensemble using 3 meta models nn (50%) xgboost (37.5%), ET (12,5%) to get our final score. 

We saw big uplift via re-adding the leaky features in the Meta modelling step…but was overfitting :)

Conclusion
----------

Ultimately I would like to thank everybody for their contributions in the kernels. (I Always tell myself I should make one , but I am too afraid it will  be really bad , as my coding style comes from the stone age…. If you can even refer to it as coding style. My former teammates can confirm…). 

I have learnt a lot in this competition, especially running nns more efficiently with sparse data :) (credit to [chenglong][5]  )

[Jahrer][6] for his hard work on maintaining the top spot for a long time (before the leakage) as well as for for giving away leakage saving us time from searching for nonsense (as in data/value-wise).

[Alexander’s][7]  [script][8] 

[Fakeplastics][9]  for finding the leak and notifying the moderators about it.

I Share my frustration with lots of other great data scientists that were in top 10 before the leakage but got thrown down like Stas and Giba and many more.

Lastly I would like to thank Kaggle for organizing this and talkdata for providing the data as it was for most part and nice competition and we did find ourselves somehow wiser after this with new tricks in our Arsenal. 

I hope sincerely that more steps will be taken to ensure the integrity of the data in future comps. 


  [1]: http://%20https://www.kaggle.com/dvasyukova
  [2]: https://www.kaggle.com/dvasyukova/talkingdata-mobile-user-demographics/a-linear-model-on-apps-and-labels
  [3]: https://www.kaggle.com/utility
  [4]: https://www.kaggle.com/c/talkingdata-mobile-user-demographics/forums/t/23286/you-were-only-supposed-to-blow-the-doors-off/133972#post133972
  [5]: http://%20https://www.kaggle.com/chenglongchen
  [6]: https://www.kaggle.com/mjahrer
  [7]: https://www.kaggle.com/old/alexxanderlarko/kernels
  [8]: https://www.kaggle.com/alexxanderlarko/talkingdata-mobile-user-demographics/bag-of-apps-keras-11-08-16/code
  [9]: https://www.kaggle.com/fakeplastictrees