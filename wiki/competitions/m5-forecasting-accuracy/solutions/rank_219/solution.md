# Speechless... (219th writeup)

- **Author:** Konstantin Yakovlev
- **Date:** 2020-07-01T10:03:54.880Z
- **Topic ID:** 163206
- **URL:** https://www.kaggle.com/competitions/m5-forecasting-accuracy/discussion/163206
---

First of all, I would like to thank my great teammates again ( @johnpateha @headsortails @cdeotte @gregorytkhmrv ) for all efforts they put into this competition. It was a true delight to work with you. I would call it dream team.

Our lives hold on fire of passion, passion for what you do, for all small and big things that make you wake up each day. During this short period, a saw absolute grade of passion for data science in the eyes of my new friends. It was an unbelievably supportive and amazing feeling.

*Offtopic part:
https://www.youtube.com/watch?v=csmku3VHFS0
Just a great choir performance))*

----

1. Main Pipeline (few parts were dropped out in the end )
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2F8341bffa5ad21bc5f4d17e23915eee53%2FM5---competition-4.jpg?generation=1593597760834487&amp;alt=media)

2.1 Data 
	2.1.1 Trend Analysis 
	2.1.2 Zero patterns 
2.1.3 External data 
2.1.4 Imputations 
2.1.5 Data split by stationarity
2.16 Subsampling

2.2 Feature engineering
	2.2.1 Lags
	2.2.2 Gross sales / Volume 
	2.2.3 Price / Discounts
	2.2.4 Calendar / holidays
	2.2.5 Scaling for NN
	2.2.6 PCA / Clusterization
2.2.7 Features selection
	
2.3 Base models 
	2.3.1 LGBM (CPU) 			
	2.3.2 XGB (GPU) 			
	2.3.3 CatBoost (CPU/GPU) 		
	2.3.4 ARIMA like (stats model)
	2.3.5 Prophet 				
	2.3.6 NN (GPU)
	2.3.7 Regressor for non zero target 	
	2.3.8 Classificator for zero target 	

2.4 Metric and  Objective / Loss function
	2.4.1 Tweedie
	2.4.2 RMSE for non zero regressor
	2.4.3 Binary (AUC) for zero classificator
	2.4.4 Custom (for LGB and XGB)

2.5 CV
2.6 Ensemble
2.7 Postprocess

----

### 2.1.1 Trend Analysis 

There are several options to look at the trend (on the store level or any other sub-level). 

The first option is to analyze the sum of all sales during a specific day. In this case, there are certainly up/down trends that can be detected.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2Fddf3e9978f797d3b8ede9263d91c5d8f%2F2020-07-01%20%2011.11.44.png?generation=1593598362346357&amp;alt=media)

The problem is that we do not take into consideration the size of the group on that particular day. We have additional items in each store each "time block" 
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2Fde99a7dc0a3fb0e9d592399cf6ffb740%2F2020-07-01%20%2011.11.55.png?generation=1593598412284222&amp;alt=media)

and if we look on "mean" sales per day the trend changes drastically. There is also hidden information about volume trends (price*sales). Or just look on products that have significant "history".
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2Ff242a3e2184f203ab67b4685d6522842%2F2020-07-01%20%2011.12.13.png?generation=1593598502630830&amp;alt=media)

Analyzing the "mean" trend we can see that most of the shops are "stable" ones.

Main things we looked at.
- "Structural" changes on the store/subgroup level. As we should remove unrepresentative information to make our models more adequate to recent data.

---

### 2.1.2 Zero patterns

We find:
- The distribution of maximum zero gaps looks multi-modal, with peaks at 2, around 8, and around 90 days. Note, that due to no sales being recorded on Christmas Day (Dec 25th) the minimum gap is always 2 days.
- The 2d distribution of maximum gap size vs number or large gaps (&gt;= 25d) reflects the multimodality, and also shows that maximum gaps of ~90 days are associated with somewhat more frequent numbers of gaps.
- One thing that’s obvious is that even in cases where there a no zero gaps we still see large periods with only 1 or 2 sales. Those are pretty suspect.
- CA_3 appears to be a particularly “noisy” store. However, it’s also the store with the highest sale numbers It appears to have similar average sales levels as CA_2
- Sales spikes, like in “FOODS_1_015” or “FOODS_1_030” appear to occur pretty consistently accross stores, although there are exceptions (like “TX_3” for “FOODS_1_030”).
- “FOODS_1_032” is an interesting example; motivating store-level modelling. Pretty much all the features look real.
- We removed the low-count sales that occur within zero gaps on the store level.
- This is especially useful if no other store shows sales during that time. But even if other stores have a cluster of sales, it could be useful to remove spurious events from specific stores. Example: remove all sales for “FOODS_1_011” and “CA_4” in 2013.
- Near zero gaps are pretty clear. For this example, removing the low weekly sum values does not make a big difference for the periodogram (especially the 30-d peak remains practically unchanged).
- There is a clear trend of decreasing sales. The trend could probably be modelled better with e.g. a lowess smoother, but the linear fit works well enough here.
The periodogram shows a very strong spike at a period of ~1 month (30.3 d), alongside a smaller (but still significant) spike at 7 days (weekly seasonality). The 7-day peak is not surprising, but the strength of the monthly period is certainly noteworthy.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2F9018535821819e979a0cfc16bdb08d6a%2F2020-07-01%20%2011.19.27.png?generation=1593598938784677&amp;alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2F947dd7130dc8df413947f5f380bcc519%2F2020-07-01%20%2011.20.09.png?generation=1593598969825545&amp;alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2Fe29cfb513853b6d13a9a20e31f458dab%2F2020-07-01%20%2011.20.53.png?generation=1593598997427333&amp;alt=media)

----

### 2.1.3 External data 

**Sports:**
- NBA games
- NHL games 
- NFL games

**Weather:**
- Disasters by states 
- Weather (partly storms information)

**Religion and holidays:**
- Religion expanded calendars  
- Mexico federal events  
- Canada federal events  

Almost nothing of these were used in final models as we were not sure if we can use 1 day gap information or it should be 28 days gap (to not violate competition rules).

----

### 2.1.4 Imputations

- Remove leading bad periods
- Detect and remove data before "structural" store chages
- Noise imputations based on Zero gaps analysis

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2Fe589253b5deb15f1334d6889855bc620%2F2020-07-01%20%2011.41.47.png?generation=1593600210867258&amp;alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2F8d7e4773162cf4188305e504662f5c28%2F2020-07-01%20%2011.44.46.png?generation=1593600324134329&amp;alt=media)

---

### 2.1.5 Data split 

- We found that model behaves differently for high variance and low variance items. I was trying to make separate models for different sets of items but the work wasn't finished and results were unstable and we didn't use it. 

---

### 2.16 Subsampling

Good subsampling option:
- Do normal fe on full data
- Keep validation fold untouched
- Training set 0.3-0.5 random subsampling
- Correct 'min_data_in_leaf' according to subsampling
- Validation on levels 10,11,12

Seems that such subsampling was stable and it significantly improves training speed and features validation speed.
- Confirmed by Evgeniy tests (up to 0.1 subsampling)
- Confirmed by Konstantin with test (stable for 0.3+ subsampling)

---

### 2.2 Feature engineering

Features were pretty standard for time series.
- Weekdays lags
- Rolling lags
- Period difs and proportions
- Calendar features and events (also with lags)
- Price and "revenue" and lag from it
- Discounts

Final sets of features were 30-50 (distilled Evgeny's models) - 120 - 150 (Mine brute force approach)

We have separate sets calculated - on untouched competition data and others with applied imputations (target cleaning -&gt; conversions to Nans).

As we didn't use id and item_id as a feature we also used encodings and trend clusterizations to describe items.

---

### 2.4 Metric 

First of all, in my opinion, the metric is not a very good one.
Don't get me wrong please. Metric concept is great but daily aggregations are PURE EVIL. It would be better to use weekly aggregations for levels higher than item_id. 

With weekly aggregations, it would be more stable, realistic, and meaningful.

There are also concerns about how data was collected. We believe that organizers took private test period items and extended with historical data. 

It means that we have less and less "zero" gaps in recent periods. It also changes the "weight" balance between folds.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2Fdf6c9bbf7cde5f84da50c37ba9d81fcb%2F2020-07-01%20%2012.18.42.png?generation=1593602353383025&amp;alt=media)
The picture is about items with 0 daily sales for all 10 stores.

We had several objectives for this metric
- Tweedie as it punishes more non zero items error
- Tweedie with sell price weighting
- l2 regression for scaled target (by item 99 quantile)

I've played a lot with experimental "colinear" error punishment for all aggregation levels but it was slow in the first place and results for lowest levels (10,11,12) were much worse than normal objectives so we never ended to use it.

The main problems with RMSE:
- We need to have "same" (in quotes - more or less same) zeros distributions in train and test parts 
- We need to have "same" target mean
- Low daily prediction variance

So our choice was to clean the data and do fe/tune on 10,11,12 levels metric - time by time looking on overall score. 

**multiplier***
We never used any recursive model or multiplier:
- Recursive model has huge "cumulative" error and doesn't worth to use it if you have option (time and resources) to build separate models.
- Multiplier is a pure evil (same as daily aggregation metric). It has nothing to do with trend. Just 
aftermath of how data was collected and what you have in train set. If you have target mean in train set 0.5 you will have close to that value mean in predictions (not always true but more or less thats the way how rmse objective works).   
- Recursive model on true features that scores 0.46 gives you only 0.49-&gt; this is true score if we know exactly day - 1 target values. But it gave 0.03 boost - why? Only because of luck and mean adjustment. 

---

### 2.3 Base models

We had 3 high level models:
- LGB for dept store daily values
- LGB for itemid daily values
- Prophet for dept store daily values

Oor CV showed that it is safe to use models oofs as meta-features for full models (it gave significant boost on all levels 9- and didn't affected 10+ levels). We had concerns to use all 3 models in "stacking" so we limited it to LGB for dept store.

For full models we used (with different features sets):
- LGB with high level model stacking
- Clean LGB
- Scaled Target LGB (better 9- levels)
- Weighted loss LGB (better 9- levels)
- Normal Target (better 10+ levels)

All experiments with XGB and Catboost didn't have any CV proof of stability and boost.

As we have many 0 items in train it was interesting to check fe and performance on non zero Target items. Regressor*Classificator predictions gave more or less same score as full model. Interesting part here is that some features work only for regressor and some only for classificator.

Because of time limits we didn't finish that approach and didn't use it in final ensemble. 

---

### 2.5 CV

We had different CV strategy for main models. Evgeny used a more complex solution that should bring "stability" to our predictions (https://www.kaggle.com/c/m5-forecasting-accuracy/discussion/163503).

My approach was more "classical" but at the same time, it's more biased to data collection strategy.

I've split all days into 28 days blocks - our private part became 71st block (70 public).

The main issue for me was 28 zero-days blocks. We had several options:
- Hosts collected data for the private set part and then extended it with historical information. I this case we would have a reducing number of such zero patterns over time and in the private test, there should be almost no id with all 0 over 28 days. Zero patterns are data collection artifacts and should be denoised and removed from the train part. 
- The host collected data for the private and public parts at the same time. In that case, the public and test should be "twin" brothers with almost the same zero pattern distribution.
- The Host did some artificial public/private parts subsampling balancing - that could "kill" the trend and any train set denoising becomes useless.
- Zero patterns are just normal situation and any attention to that part kills model predictions.

Between all choices, I've believed more in the 1st option. With 1 submission it was hard to guess right but that solution was the most reasonable for me.

This led to:
- Have 2 validation subsets - with 28 zero spans and without
- Train on full data (with zeros) and train on denoised data.
- Have at least 3 validation folds (public part / last 28 of train part / same period as private part but with 1-year shift).
wrmsse evaluation metric for all 12 levels and only on 10,11,12 levels

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2405813%2F2acdfde0329470148b0b1ab86057ee05%2F2020-07-03%20%2010.19.03.png?generation=1593769399293755&amp;alt=media)

After all attempts, the most stable option was to train on denoised data and validate on data with a reduced number of 28 zero-days ids. This option is giving the most stable low level predictions - tuning on high level could lead to daily overfit in our opinion. 

----

### 2.6 Ensemble

The ensemble weighting was done based on the last 2 cv folds oof predictions with WRMSSE metric. 

And became 4/3 - Konstantin's models blend/ Evgeny's models blend

----

### 2.7 Postprocess

No postprocess.

----

End.