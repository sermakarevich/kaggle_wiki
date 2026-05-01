# Quick overview my solution: UNet + regression on masks

- **Author:** Konstantin Lopukhin
- **Date:** 2017-06-28T08:41:53.510Z
- **Topic ID:** 35422
- **URL:** https://www.kaggle.com/competitions/noaa-fisheries-steller-sea-lion-population-count/discussion/35422

**GitHub links found:**
- https://github.com/lopuhin/kaggle-lions-2017
- https://github.com/lopuhin/kaggle-dstl

---

Hi, congrats to @outrunner for an amazing performance, and congrats to everyone who participated! Special thanks to @threeplusone for the lion coordinates!

Quick overview of my solution:

**UNet** with batch normalization and upsampling instead of deconvolution, trained on 256x256 patches with scale (about 0.8 -- 1.6) and rotation augmentation. With probability 0.2 patches were sampled close to some random sea lion. The task was to predict fixed sized squares centered at lion coordinates, softmax output with log loss was used. Here is what it looked like:
![UNet training][1]

And here is what predictions (here all classes are combined) looked like:

![UNet predictions (all classes)][2]

In order to **predict the lion count**, patches of about the same size (240x240) were extracted from predicted masks, and several features were extracted: mostly sum of outputs (with several thresholds) and also blobs were detected and counted. This features were extracted from predictions of each class separately, and for each class a separate regressor was trained (an ensemble of two extra trees regressors from sklearn and one xgboost regressor).

The only **trick for Test** was to predict at 0.5 scale (so I downscaled test 2x) - I determined this value by just looking at the images.

All in all I was very unsure of the leaderboard score as it often did not correlate with my local validation, so I didn't do any per-class LB tuning. For the final submission I averaged several models that were better on the LB (mid-13 public LB / mid-12 private LB), and some models that were better on my validation (they gave about 14 on public LB / 13 on private LB). 

Training took about 12-24 hours on a single 1070, and prediction took another 12 hours. Plus about 3 hours for training and running count prediction.

  [1]: http://imgur.com/I9JlU9g.png
  [2]: http://i.imgur.com/YST2jU1.png