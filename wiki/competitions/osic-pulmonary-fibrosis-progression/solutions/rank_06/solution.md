# 6th place solution

- **Author:** Y.Nakama
- **Date:** 2020-10-07T02:49:25.750Z
- **Topic ID:** 189220
- **URL:** https://www.kaggle.com/competitions/osic-pulmonary-fibrosis-progression/discussion/189220
---

I would like to thank kaggle & host for the interesting competition and to all the participants for giving me a lot of ideas. And congrats to winners!

My work is based on 
- My tabular approach notebooks
  - https://www.kaggle.com/yasufuminakama/osic-lgb-baseline 
  - https://www.kaggle.com/yasufuminakama/osic-ridge-baseline 
- Image approach notebooks
  - https://www.kaggle.com/miklgr500/linear-decay-based-on-resnet-cnn
  - https://www.kaggle.com/khoongweihao/k-fold-tf-efficientnet-models-training

# Solution Overview
![OSIC-solution-overview](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1695531%2F1f5423ba0fc5e5bb3bc182c0b8a75b5a%2FOSIC-solution.png?generation=1602040115132884&alt=media)

# How to construct input data
As I showed in [my notebook](https://www.kaggle.com/yasufuminakama/osic-lgb-baseline), I constructed input data by treating every single measurement as if it were a “baseline” measurement. And “Week” is used to create “Week_passed” for each measurements. We don’t know which “Week” is given in test data, so this input data construction gives us robustness to build models.

# How to treat image data
Based on image approach notebooks, I used efficientnet-b0 for image size 320x320. 
I tried other efficientnet models but there are not so much different results among them when I fix quantile value as 0.5, so I used the smallest one.
This efficientnet-b0 output is used for FVC & Confidence model training with tabular features.

# FVC prediction
FVC prediction is almost same as my notebooks, the difference is I prepared 5 models and blend them automatically using ```sp.optimize.minimize```, weight is [Lasso, Ridge, ElasticNet, SVM, NN] = [0.68573749, 0., 0., 0.07551167, 0.23750526].

# Confidence prediction
Confidence labels are made using FVC oof & ```sp.optimize.minimize``` as shown in my notebooks.
Confidence prediction is almost same as my notebooks too, the difference is I prepared 5 models and blend them automatically using ```sp.optimize.minimize```, weight is [Lasso, Ridge, ElasticNet, SVM, NN] = [0.22062125, 0., 0., 0., 0.80819966].

# About shake up
There are so many public notebooks which overfits Public LB.
Public LB has not so much data, so you don't need to care about Public LB so much.

# CV and LB Transition
|  Model |  CV  |  Public  | Private | Medal |
| ---- | ---- | ---- | ---- | ---- |
|  LGB | -6.85094 | -6.9605 | -7.0037 | None |
|  Ridge | -6.73738 | -6.9357 | -6.8562 | Bronze |
|  Efficientnet-b0 + Ridge | -6.58651 | -6.8921 | -6.8443 | Silver |
|  Efficientnet-b0 + Blend models v1 | -6.54917 | -6.8922 | -6.8421 | Top Silver |
|  Efficientnet-b0 + Blend models v2 | -6.53815 | -6.8972 | -6.8363 | Gold |

# Final result 
I selected my best CV, and it was the best Private LB submission.
CV (4fold): -6.53815
Private LB: -6.8363