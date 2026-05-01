# Energy prediction - small summary

- **Author:** Konstantin Yakovlev
- **Date:** 2019-10-15T23:03:21.313Z
- **Topic ID:** 112872
- **URL:** https://www.kaggle.com/competitions/ashrae-energy-prediction/discussion/112872

**GitHub links found:**
- https://github.com/M4Competition/M4-methods
- https://github.com/microsoft/LightGBM

---

I'm stopping share things as we formed a team and it will be not fair to my teammates to disclose information that may affect all team.

Please upvote and comment original topic and kernels authors if you'll find their work interesting and useful (feedback is very important for them to know they are doing good things). Please also indicate what can be done better (especially for kernles) as it helps authors to improve their work (current and future).

Here is small summary for current competition:
- Data minification (https://www.kaggle.com/kyakovlev/ashrae-data-minification)
- EDA
- Baseline model (https://www.kaggle.com/kyakovlev/ashrae-baseline-lgbm)
- CV options (https://www.kaggle.com/kyakovlev/ashrae-cv-options)
- CV
- Baseline FE 
(1.22 - https://www.kaggle.com/kyakovlev/ashrae-lgbm-simple-fe -lgbm)
(1.23 - https://www.kaggle.com/kyakovlev/ashrae-catboost - catboost)
 same kernels with 2 lines change scores 1.13
- Feature selection
- Deeper FE
- Ensembles/Stackings/Blends

----
## Part 1
*Random thoughts about competition.*

This competition is about predicting energy consumption.
When I look at data I see "not very reach" features dataset. Seems that we can and have to use a lot of external data.

Weather - very important (here are some kernels about weather time-series data):
* https://www.kaggle.com/leandrovrabelo/climate-change-forecast-sarima-model
* https://www.kaggle.com/selfishgene/filtering-and-auto-correlation-tutorial
* https://www.kaggle.com/jsphyg/weather-dataset-rattle-package
* https://www.kaggle.com/c/recruit-restaurant-visitor-forecasting (please see discussions and winning solutions)
We don't predict the weather here. But if we do have? What if energy consumption has a strong connection with "people's feelings" about the weather tomorrow.

Geo markers (probably we can supplement data with this information).

Wealth (also with categorical subsets).

Building condition (supplement with some thermal physics data).

etc.

It seems to me now that data that we have just a skeleton and we can and have to find interesting correlated data on external resources. 
My advice here constantly monitor this thread:
https://www.kaggle.com/c/ashrae-energy-prediction/discussion/112841#latest-649772 

More readings:
*Tip: You've already noticed III number in competition name -&gt; search for ASHRAE - Energy Predictor*
* https://www.kaggle.com/c/ashrae-energy-prediction/overview/prior-competitions
* https://repository.upenn.edu/mlab_papers/75/ (just example of search result)
etc

----

## Minification.
One of the first steps that should be done is data minification (just my opinion).
You will need it for:
* Load data faster -&gt; pickle format (best choice for me)
* Consume less memory -&gt; Carefull types downcasting
* Avoid repeated cleaning steps.

**Possible problems:**
* pandas pickle format is "version dependent" and you may have problems with loading data generated with a newer version of Pandas
* Any bad transformation may and will affect your model. Minification should be done very veeeeery careful as you will use it in every single your kernel in the future. If you not sure about downcasting some column -&gt; don't do. If not sure about cleaning -&gt; don't do. All wrong decisions here may and will affect your score. You may spend days searching for error that prevents your model converge well and find that it was you who created an error in the minification step.


**Links:**

* https://www.kaggle.com/kyakovlev/ashrae-data-minification (I do think that my approach is not the best one and not safe to use - just an example)
* https://www.kaggle.com/hamditarek/reducing-memory-size-for-great-energy-predictor


&gt; **DON'T copy that kernels blindly. Try to understand the code and write your own that serves you. You may use that links just for reference.**

----

## Baseline

https://www.kaggle.com/kyakovlev/ashrae-data-minification

The baseline model is a model without any FE and without any model tuning. It will give you an idea of the very base/ground score that you can have with untransformed data. Conducting experiments you have to compare scores with some stable result.  

Let's think about what ways we have to improve a single model score:
* FE obviously
* CV
* Model tuning 
* Evaluation metric 
* Loss function


**CV**
Think about how you can make it reliable and align your CV with LB.
Without good CV all modifications are "blind shoots" and can't be analyzed and evaluated.


**Model tuning**
It's up to you to decide when you want to do tuning, but my advice is to do at least some minimal tuning in the beginning. Normally (in most cases) model performance depends on the data structure and if it will be untouched your initial params can serve you almost until the end of the competition. In the beginning, it is easier to do as you have just a minimal number of features and any GridSearch/Bayesian optimization will run faster. 


**Evaluation metric/Loss function**
In my case, I've used RMSE but the competition metric is RMSLE. If you will use lgbm please consult these examples for custom metric and custom loss function:
* https://github.com/microsoft/LightGBM/blob/master/examples/python-guide/advanced_example.py
* https://github.com/microsoft/LightGBM/blob/master/examples/python-guide/sklearn_example.py


**Other baseline models:**
* https://www.kaggle.com/ryches/simple-lgbm-solution (by @ryches / LGBM)
* https://www.kaggle.com/bejeweled/ashrae-catboost-regressor (by @bejeweled / CatBoost)
* https://www.kaggle.com/tunguz/simple-linear-regression-benchmark (by @tunguz / Linear regression)
* https://www.kaggle.com/yukari17/simple-prediction-do-not-use-model-v2 (by @yukari17 / without any Model)

&gt; **Never copy others solutions, use it as a reference and create your own baseline with model you know better. For sure it will take much more time but you will benefit much more from own code. Others approaches could have mistakes, errors, incorrect code.**

---

## EDA

* https://www.kaggle.com/nroman/eda-for-ashrae
* https://www.kaggle.com/jtrotman/ashrae-heatmaps
* https://www.kaggle.com/sudalairajkumar/simple-exploration-notebook-ashrae

Before reading other's EDAs kernels try to make your own. If you are as lazy as I am - go to read part.

EDA is one of the most important parts of any competition. This your source for FE/CV/Model. Understanding the data and its structure is a crucial step to move on.

---

## CV

https://www.kaggle.com/kyakovlev/ashrae-cv-options

We have several problems here (you may want to check the linked kernel).

* Consumption can't be well generalized (with data we have). For unknown site_id and building_id our predictions are terrible. The same happens with monthly consumption. It means that we should train the final model on all months and all buildings to get the most accurate predictions. You can think of it that consumption is very specific for each building, each zone, and date. Also, it's mean that we don't have all necessary data.
* The previous point shows us the importance of site_id and building_id which seems to me should be enriched by external data.
* Not possible to safely use early stoppings. 
* Features validation is becoming very tricky and not very accurate.
* In my opinion, the best FE validation option is 4/4/4 train/skip/validate - if there is a proved RMSLE boost for the feature it is safe to use it for test predictions.
* Boosting rounds for the final model should be more than for FE validation but not much.

---

## FE

What works:
* Target/mean encoding
* Outliers imputation
* Categorisation 

Adversarial validation shows that test set doesn't differ much from train set:
* https://www.kaggle.com/tunguz/adversarial-ashrae (it's IMPORTANT)

We don't have many features so for features selection you can safely use (if you have stable CV):
* recursive feature elimination (remove 1 by 1)
* permutation importance
* recursive feature acceptance (add 1 by 1)

---

## Blend/Stacking

Blend works - you can have at least 1-2% of RMSLE with different model blending.

Stacking is very tricky as it will overfit hugely for test set. As I see it's almost impossible to use it here. But you may find a way to implement it in your pipeline. 

---

## General findings

Private/Public Test set split:
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/113751

Geo location:
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/114874
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/114447
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/113338
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/113772
* https://www.kaggle.com/patrick0302/locate-cities-according-weather-temperature

Meter split (didn't test by it's interesting):
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/113240
* https://www.kaggle.com/corochann/ashrae-training-lgbm-by-meter-type

Outliers:
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/113254

Holidays:
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/113286

Metric:
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/113064

---

## Utilities

Faster submission:
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/114782

Better score understanding (more than 2 decimals):
* https://www.kaggle.com/c/ashrae-energy-prediction/discussion/113104

Faster stratified split
* https://www.kaggle.com/frednavruzov/faster-stratified-cross-validation-upd