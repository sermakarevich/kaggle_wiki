# 2nd Place Solution

- **Author:** hirune924
- **Date:** 2021-08-19T01:47:38.143Z
- **Topic ID:** 266397
- **URL:** https://www.kaggle.com/competitions/seti-breakthrough-listen/discussion/266397
---

Thanks to Kaggle and Berkeley SETI Research Center for this competition. Finding the aliens was very exciting. I tried many things to close the gap between cv and lb, but few succeeded, and as a result, my solution is very simple.

## Abstract
My solution is a two-step process. The first stage is training with train data only, and the next stage is training with test data and pseudo labels. In the first stage, I use only vflip, cutout, and mixup to prevent the model from being confused by losing the signal due to unexpected augmentation. In addition, StochasticDepth and Dropout are strongly used to prevent overtraining. The mixup uses logical OR instead of alpha blending when mixing targets. This allows creating a model that responds strongly to weak signals. At this stage, we achieved PublicLB 0.800 by training efficientnetB5.

In the second stage, we finetune the first stage model using pseudo-labels created by using the pre-trained model from the first stage. In this case, we refer to NoisyStudent and use Stochastic Depth and Dropout more strongly to prevent overfitting to the pseudo-label. By repeating this process several times, the PublicLB 0.813 is reached. Finally, I simply averaged the five submissions with the highest LB scores.

## 1st Stage Details
You can see a sample of the code here.
https://www.kaggle.com/hirune924/2ndplace-solution
* The input images are merged in the time direction and resized to a size of 512x512.
* The mixup target can be mixed by using the following expression to express a logical OR, which also supports soft targets when using pseudo labels.
```
y = y + y[index] - (y * y[index])
```
* TTA with vflip is used for inference

Sometimes, the loss became nan or the validation auc became 0.5 and the training did not progress. In this case, I solved the problem by training only the head and encoder BNs for one epoch first.

## 2nd Stage Details
The code is almost the same as the first step, adding pseudo-labels and making Stochastic Depth and Dropout even stronger for training.

## Didn't work
* Unsupervised Domain Adaptation by finetune only BN
* Add artificial signal, chi2noise, referring to setigen.
* input stem stride=1
* using old data
* Anomaly detection based metric learning
* Semi Supervised Learning
* many other things...

