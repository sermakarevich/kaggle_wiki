# 2nd Place Solution Overview

- **Author:** beluga
- **Date:** 2018-01-25T21:23:48.660Z
- **Topic ID:** 48294
- **URL:** https://www.kaggle.com/competitions/statoil-iceberg-classifier-challenge/discussion/48294
---

# Summary
Thanks for Statoil, C-CORE and kaggle for organizing this interesting and challenging competition!
Congrats to the other gold medal winners especially to the teams who got below 0.09 logloss. It was a close finish and without some luck I could not finish in the top 3.

**TL;DR** Hundreds of XGBs trained on hundreds of CNNs with tricky incident angle features could lead you to the top. The brute force approach was useful to get stable results in terms of local/public/private validation scores.

# Layer1 -  CNN
Hundreds of CNNs with different random parameters were trained with fix 5 fold cross validation. The folds were based on incident angle in order to avoid leakage in my validation results. Inc_angle was dropped the networks were trained on the dual polarization imagages. I kept the training images with missing incident angles.
I used three main model families:

 * Most of the time I used **custom** CNNs trained from scratch on 2 channel input.
 * I tried finetuned **VGG16** too by adding third channel as (band1 + band2)/2.
 * I was able to double my training set with **pseudo** labeling although it did not help much.

Due to the relatively small train set I rather trained an army of weaker but different models instead of trying to optimize my best single model. For augmentation I used flip, flop, zoom, rotation and shift. Random parameter search was tried with the following setup.
 
* preprocessing in ['mean_std', 'minmax', 'raw']
* cnn_type in ['simple', 'double']
* conv_layers in [[32, 48, 64], [32, 64, 128], [64, 128, 256], [64, 128, 128, [32, 64, 128, 256], [64, 100, 128, 150]]
* dense_layers in [[64, 32], [128, 64], [256, 128], [512, 256], [128, 64, 32]]
* conv_dropout in [False, 0.1, 0.2]
* dense_dropout in [False, 0.25, 0.5]
* learning_rate in [0.0004, 0.0008, 0.001, 0.002, 0.004, 0.005]
* optim_type in ['Adam', 'RMSProp', 'SGD']
* flip0 in [0, 0.25, 0.5]
* flip1 in [0, 0.25, 0.5]
* rotation in [(0, 0, 0), (0.25, 0, 20), (0.5, 0, 20)]
* zoom in [(0, 0, 0), (0.25, 0.8, 1.2), (0.5, 0.8, 1.2)]
* shift in [(0, 0, 0), (0.25, 0, 0.1), (0.5, 0, 0.1)]

TTA was in plan but eventually was not used.
The training had some stability issues (stopped with logloss higher than 0.6) so I saved each model oof prediction for each fold separately.

# Layer2 -  XGBoost
Dropped observations with missing incident angle.
The best N = 5, 10, 15, 20 models for each fold were selected from the three model families (custom, VGG16, pseudo).
Each category was tested on the leaderboard they had scores between 0.165 - 0.173 on both public and private LB.

Additional features were extracted for each

Observation

 * L1 prediction stats (min, mean, geomean, median, max, std)
 * Raw inc_angle
 * Raw stats for both HH and HV (min, mean, median, max, std, quantiles)

Distinct incident angle groups

 * Count, train count, ship count, iceberg rate
 * L1 prediction stats (min, mean, geomean, median, max)

Closest K incident angle groups

 * Distance
 * Mean Prediction

Incident angle bins

 * Mean Prediction
 * Count, train count, iceberg count

XGBs were trained with random parameter search on the same fix CV splits as in the previous layer.

# Layer3 -  Model average

9 days before the end I jumped to the first place with my first submitted L2 model. I spent lot of time during the last week trying to improve the submission. I tried bigger CNNs, even trickier angle based features, more XGBs... My training CV went down from 0.116 below 0.1 but I could not improve my public score and others started to leapfrog me.

On the final day I retrained thousand XGBs with more conservative setting to avoid CV overfitting as much as possible.

 * round all features to the 3rd decimal
 * min_child_weight &gt;= 3
 * colsample &lt;= 0.5
 * max_depth in [3, 4, 5]
 * switched off early stopping

###Final submission
 * 95% model average of the 100 best xgb models.
 * 5% model average of the 100 best xgb model without using inc_angle

Quite a few interesting postprocessing technique were suggested in kernels and discussions. I experimented with clipping, geometric mean, rounding for confident predictions. They did not gave stable improvement in my local validation so I rejected any postprocessing. To be on the safe side I wanted to clip my final submission anyway but model averaging already solved the problem all my predictions were in (0.005, 0.995).
I selected my best public LB and latest submission the best would be 8th on the private leaderboard while the final gave me the 2nd place.

# Env
I used keras with tensorflow for the cnns. I do not have my own GPU which is actually quite painful in computer vision challenges. I used to rent spot p2.xlarge EC2 machines with K80. Unfortunately they are not exactly cheap (0.37$/hour) and they are actually quite slow compared to the best cards. In general I prefer more data however here I enjoyed the quick training times  and fast iteration a lot (single model could be trained in minutes instead of hours or even days!). At the beginning I used my custom AMI with manual installed libs. It could be painful to keep everything uptodate so I was happy that free (at least free in terms of software) maintained [Deep Learnning AMI][1]s are available now.


  [1]: https://aws.amazon.com/machine-learning/amis/