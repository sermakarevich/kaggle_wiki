# Final findings/thoughts (UPD: site_id=13 public data)

- **Author:** Dmitry Labazkin
- **Date:** 2019-11-11T11:23:41.863Z
- **Topic ID:** 116773
- **URL:** https://www.kaggle.com/competitions/ashrae-energy-prediction/discussion/116773

**GitHub links found:**
- https://github.com/buds-lab/island-of-misfit-buildings

---

Because of last findings about site locations and public/private set available, I decided to stop  participating in this competition.
It was the first serious competition for me, I spent a lot of hours and learn a lot from Kaggle discussion/notebooks (thanks to all authors) and internet search, but it seems that now competition is more trying to search relevant info than about creating models for accurate predictions.

But anyway it was very interesting and useful :)

I've decided to share with my current findings and thoughts:

- I think I've found two new locations for sites:
  - site\_id=4 is probably UC Berkeley - https://www.ucop.edu/facilities-management-services/_files/deep-efficiency-and-cogen.pdf
I found matches with table 6.5
  - site\_id=10 is probably Weber State University  - https://apps.weber.edu/wsuimages/sustainability/Plans%20and%20Reports/ESIP%20II%20Manual%20wAppendices%202-1-2015.pdf
I found multiple matches there, as I remember in tables and probably also in text

- If we plot test data by site\_id in the order of row\_id, you can find 3 separates increasing stepwise lines, it seems that some data was added later to main block. Number of records for 2 last blocks (grouped by site\_id, building\_id) are suspiciously equal in multiple cases. 
I thought that maybe there are nans/zeros, but public LB doesn't confirm it for me. 

- Using CatBoost and Parameter tuning in documentation (https://catboost.ai/docs/concepts/parameter-tuning.html), model training can be increased in 3-4x times with increasing (in my case) accuracy. So one model with ~15 parameters and ~22 minutes of training can give 1.09 LB score.

- I was surprised that although site\_id and building\_id is used in almost every public model, for me not using these 2 features in model gives me better results

- One of the features that I used is “feels like” feature, using meteocalc package and formula for relative humidity based on air and dew temperatures. So feature calculation includes 2 temperatures and wind speed, and gives me more feature importance than these features separately

- Besides trimming data leading zeros for site\_id=0 as was discussed earlier, I tried to use some empirical method to truncate leading zeros with probable outliers - for example, cut leading data while cumulative mean of meter_reading is less than specific threshold. This method is not precise of course, but it can automatically truncate almost the same data for site\_id=0 and also for other sites, and it helps me to descrease rmse locally and on LB.

- There are a lot of repositories in github.com/buds-lab organization that can be useful (not only 
that were mentioned already):
  - the-building-data-genome-project
  - building-prediction-benchmarking
  - island-of-misfit-buildings
  - energystar-plus-plus
  - temporal-features-for-nonres-buildings-library
  - enerNOC-100-building-open-dataset-analysis
  - forensic-analysis-of-building-energy-data  

You can find there information about preprocessing, tz conversion, modeling etc for building energy data

- I found the files that can be another potential data leak: 
https://github.com/buds-lab/island-of-misfit-buildings/blob/master/data/raw/DGS_322_Buildings-15m-By_Building-DST-gap-filled-3-2-18-508pm.csv
It contains data of 15-min meters reading with buildings which name is very similar to site\_id=3 (DC) till December 2018  
In this folder:
https://github.com/buds-lab/island-of-misfit-buildings/tree/master/data/processed 
there is a processed version of this data (resampled by 1 hour), this data is noisy with gaps but it seems that information is correlated with train data for site_id=3  
Also this data contains temperature in F, so hypothesis about unit conversions to C is probably confirmed.
Detailed information about buildings you can find here:  
https://github.com/buds-lab/island-of-misfit-buildings/blob/master/data/raw/dgs_metadata.csv

- Finally, I want to share with 2 articles what I recently read and like very much about time series / signal processing:
http://ataspinar.com/2018/04/04/machine-learning-with-signal-processing-techniques/
http://ataspinar.com/2018/12/21/a-guide-for-using-the-wavelet-transform-in-machine-learning/

P.S. As final submissions I choose 2 best solutions without any leaked data, so my final result will be honest and will not hurt another participants.

Thanks guys!

**UPD**: 
I found my notes for this competition and remember that while searching information about sites, also found probably another data leak for site\_id = 13 (Twin Cities):
https://facilities.umn.edu/energy-management/building-energy-dashboards  

So for example if you search for Coffman Memorial Union which was mentioned and identified by Poe Dator  as building_id=1099 with very large values of steam consumption (https://www.kaggle.com/c/ashrae-energy-prediction/discussion/114830#latest-666076) and click to the link for this building, you will find some information about energy consumption.  

For example, using link "Daily Trend Chart" (http://meters.energy.umn.edu/enweb/HS/064_coffman/daily_trend/dte_today.html)
you can find current electricity/steam consumption, and for steam you will see that there are anomaly values also in the plot, so this is probably not error at all or maybe systematic error.

I didn't search anymore on this site, so maybe another useful information can be found there.