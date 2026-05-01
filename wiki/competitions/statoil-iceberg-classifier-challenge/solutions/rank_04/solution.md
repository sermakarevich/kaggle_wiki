# 4th Place Approach

- **Author:** Andrii Sydorchuk
- **Date:** 2018-01-24T04:10:39.110Z
- **Topic ID:** 48163
- **URL:** https://www.kaggle.com/competitions/statoil-iceberg-classifier-challenge/discussion/48163

**GitHub links found:**
- https://github.com/asydorchuk/kaggle

---

Thanks to everyone for the competition! Our 'best submission' gave score '0.0854' on the private leaderboard, but wasn't selected by us as the score on the public leaderboard was '0.0951'. From the final results one can see that there was a minor shake up within people who stayed on the top, so my guess is it was really hard to be sure about which submission is the best, either due to the size of the training data or outliers in the test set.

Our final solution looks as follows:

 1. Train 5 NNs on image data (excluding incidence angle). Each model is using CV5 with the same split. NN tuning was done in the following areas: 1) NN architecture; 2) best augmentation parameters; 3) best CV5 seed that gives similar scores on all folds.
 2. Take subset of NNs, with mean prediction that gives the best CV score on train data.
 3. Group mean predictions from the previous step by incidence angle (train and test data together). For each group calculate the following features: mean prediction, median prediction, total number of samples in a group. During this calculation original train labels can be used to boost precision even further, as long as they don't propagate to the sample predictions itself.
 4. Run KNN regressor on predictions from step 2) and incidence angle.
 5. Train LightGBM model on the features from the steps 2), 3) and 4) (only 5 features in total).
 6. Fine tune LightGBM using CV on train data.
 7. Clip final probabilities towards interval (0.001, 0.999), mainly as a precaution.

Additional notes:

 - we ended up using a simple NN architecture from this paper: https://arxiv.org/pdf/1612.00983.pdf
 - It's important to skip incidence angle while training NNs in step 1), so that they can prioritize image features.
 - It's important to calculate group features in step 3) on both train + test data, to avoid overfitting towards train data distribution.
 - it's important to do a proper CV at every step any parameters are tuned in the algorithm.
 - the fact that images with similar incident angle have similar object class on them is exploited by LightGBM in step 6), based on features in step 3).

Looking forward to see other solutions!

Code: https://github.com/asydorchuk/kaggle/blob/master/statoil/README.md