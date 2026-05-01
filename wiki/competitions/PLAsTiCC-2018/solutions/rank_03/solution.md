# 3rd Place Part I -CNN

- **Author:** yuval reina
- **Date:** 2018-12-18T16:52:57.073Z
- **Topic ID:** 75116
- **URL:** https://www.kaggle.com/competitions/PLAsTiCC-2018/discussion/75116
---

First I want to thank the organizers for a very challenging and exciting competition.
I also want to thank all the kagglers who already shared a lot of very useful information during and after the competition.
And mostly I want to thank my team mates @mamas and @nyanp who thought me a lot and were great company. 

Our solution was an ensemble of 3 different solutions: LGB and CatBoost  with different features by @nyanp and @mamas and a CNN. The 3 solution where very different which meant, averaging really worked well for us.
 
In this post I will mostly describe the CNN.

Our CNN is a Fully 1D Convolutional Neural Network with 256 * 8,5,3 convolution kernels followed by a GlobalMaxPulling , this FCN is close to the one described here ["Time Series Classiﬁcation from Scratch with Deep Neural Networks: A Strong Baseline"]( https://arxiv.org/pdf/1611.06455.pdf)

To the output of the last layer is concatenated with the output of a small MLP whose inputs are some meta features which would be described later.

The inputs to the convolution layer is an 18 channels 128 long vectors:

1. 6 channels are built by linear interpolation of the Flux time series
2. 6 channels are built by linear interpolation of Flux*detected time series
3. 6 channels describe the distance of the current sampling point to the nearest valid sampling point in the corresponding channel (i.e. this channel have a high value if the interpolation is done with very distant points)

There were 3 different NNs with different meta features as inputs to the MLP:

1. Minimal - only 4 meta features:  hostgal_photoz, distmod, delta mjd, Flux std (the two later ones are designed to keep the normalization data) 
2. Minimal + 16 best features from @mamas's model
3.  Minimal + 15 best features from @nyanp's model

For augmentation during training we used:


**Before interpolation**

1. Deletion - up to 30% of the time samples in the training set where deleted (the deletion was done over all the set, not per object)
2. Noise - random value proportional to  flux_err

**After interpolation**

1. Cyclic shift
2.  Skew - every flux channel was multiplied by 1+k where k is a small random number
	
We didn't use TTA as it degraded the LB

Training was done on 4 folds, with changing learning rate,  and  averaging the best weights (More details can be found in [this kernel](https://www.kaggle.com/yuval6967/3rd-place-cnn)) 

The best LBs scores of the individual NNs were 0.857, 0.857, 0.814  and the average scored 0.791

