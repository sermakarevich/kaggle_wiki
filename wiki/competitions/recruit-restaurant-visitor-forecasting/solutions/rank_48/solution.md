# My 7 day journey in this competition and solution sharing 

- **Author:** Shize Su
- **Date:** 2018-02-07T15:10:28.227Z
- **Topic ID:** 49174
- **URL:** https://www.kaggle.com/competitions/recruit-restaurant-visitor-forecasting/discussion/49174
---

**Update:** It seems that the "golden week" holiday adjustment is indeed the key missed in my solution. By simply applying the holiday effect adjustment by 30CrmnSiA https://www.kaggle.com/h4211819/holiday-trick, my best single xgb model scored 0.508 on private LB (without golden week holiday adjustment, it scored 0.470 on public LB and 0.516 on private LB).

____________________________________________________________________________________________________________________
____________________________________________________________________________________________________________________

Congratulation to the winners, and thanks to Kaggle and the sponsor for organizing this competition^_^

I entered this competition when there were only 7 days left. Those shared awesome kernels (especially this one https://www.kaggle.com/nitinsurya/surprise-me-2-neural-networks-keras) gave me a great starting point ( I climbed to 4th place on public LB with score 0.469 in the 3rd day), so here I am briefly sharing my approach to give back to the community.  

I finished at 4th place on the public LB, but unfortunately shaked down quite a bit to 48th place on the private LB.  My best single xgb scored 0.470 on public LB and 0.516 on private LB, my NN scored 0.476 on public LB and 0.528 on private LB. 0.7-0.3 ensemble of xgb+nn scored 0.468 on public LB and 0.515 on private LB. I used last 6 weeks of train set as validation set (or more precisely, used 39 days starting from Mar 12 (Sunday) 2017, to be made more similar to LB period). My best public LB scored submission is also my best private LB scored submission (excluding my last one 0.467 public LB submission, which was made just for fun (I didn't even use valid model predictions for private LB period for that submission), where I blended my solution with LB0.480 h2o surprise-me public kernel to see public LB score).

For now, I am not sure what exactly contributed to my larger public-private LB score gap (compared with other top teams on the private LB), but one possible main reason might be that my time was a bit limited in this competition and I didn't spend time investigating how to deal with the "golden week" (/holiday effects). Maybe later (if I have time) I could add the simple holiday trick by 30CrMnSiA (https://www.kaggle.com/c/recruit-restaurant-visitor-forecasting/discussion/49100 ) to my script and see whether that is the key point I missed.

I spent most of my time on feature engineering, mostly with file "air_visit_data.csv" (which only include 3 columns, 'air_store_id', 'visit_date' and 'visitors"). In total I generated 300+ engineered features from this single file "air_visit_data.csv", and they are the most important features in my solution based on my xgb/lgb feature importance output. These 300+ engineered features are basically the lagging visitors features 1-14 (by  'air_store_id' and by dayOfWeek), lagging visitors features 1-14 (by  'air_store_id' only),  the lagging-difference visitors features 1-13,  the lagging-difference-delta4 visitors features 1-10,  WeightedMovingAverage for the lagging visitors features, mean/median/min/max/(percentile10,30,70,90)/sum/count visitor stats features for past 14 days, 28 days, 60 days, 90 days, 120 days, 180 days, 364 days (by  'air_store_id' and by dayOfWeek), mean/median/min/max/(percentile10,30,70,90)/sum/count visitor stats features for past 14 days, 28 days, 60 days, 90 days, 120 days, 180 days, 364 days (by  'air_store_id'  only). 

At high level, my feature engineering ideas in this competition are similar to our 1st place solution to the most recent master only kaggle competition (that's also one main reason for me to make good progress within only one week). One essential tip for the above feature engineering is that, we need to generate these features separately for each day of the 39 days of the LB period, so in total I have generated 39 feature sets (about 10+GB csv files), and I train the xgb/lgb/nn model separately for each of the 39 days. The reason is that, when we want to make prediction for day n (n=1, 2, ..39) of the LB period, the past visitor (target) info for the past 1, past 2, past 3,.., past (n-1) days are unavailable on test data, and thus we need to also exclude the corresponding days visitor information in the train data when preparing feature sets for the model used for day n prediction. Similar thing for using the reservation data. Namely, when we want to make prediction for day n (n=1, 2, ..39) of the LB period, we should only use those reservation data whose reserve_visit-dateDifference &gt;= n days. In this way, we would avoid the overfitting (to public LB and/or CV) issue caused by utilizing unavailable future information (including both reservation data, or visitor (target) data) for feature generation. Such a tip is actually essential for our 1st place winning in the most recent master-only kaggle competition.

Above engineered features (300+ features from "air_visit_data.csv", and 39 separate models for each day of the LB period) might be basically the main difference between my approach and other teams' approach. All my other engineered features are basically almost the same as the public kernel https://www.kaggle.com/nitinsurya/surprise-me-2-neural-networks-keras (except address the time gap issue for reservation data). Based on such a feature set, my single xgb (but trained for each day of the 39 days period separately) scored 0.470 on public LB and 0.516 on private LB, my NN scored 0.476 on public LB and 0.528 on private LB, 0.7-0.3 average of xgb and NN scored 0.468 on public LB and 0.515 on private LB. 

That's all, and see you in some other future competition. Have a great day!

(P.S.: It seems that 7 days are still a bit insufficient for me to extensively explore a competition^_^ Next time if I want to play a competition seriously, I will enter it when there are at least half a month left~ )



Best regards,

Shize