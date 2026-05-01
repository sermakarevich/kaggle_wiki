# Brief 3rd place solution (Kha Vo view)

- **Author:** Kha Vo
- **Date:** 2020-05-26T04:06:31Z
- **Topic ID:** 153734
- **URL:** https://www.kaggle.com/competitions/liverpool-ion-switching/discussion/153734
---

First, I would like to thank Kaggle, the host @richardbj , all competitors, and especially my two wonderful teammates @group16 @zidmie who have quickest and brightest mindsets that I've ever luckily been working with. In the end, we are a little disappointed by the leak present in two top teams, given the tremendous amount of work in this competition as an optimization process. My teammates are writing towards a very detailed blog post about the solution. Now is their bedtime, so I will briefly write our solution. 

FULL BLOG SOLUTION: https://medium.com/@gillesvandewiele/334fab86fc85

NOTEBOOKS: 
Authentic Modelling: https://www.kaggle.com/khahuras/hmm-m318 (private 0.94575)
Leak Exploitation (updated soon)

LEAK EXPLAINED
https://www.kaggle.com/c/liverpool-ion-switching/discussion/153824

----------------- BRIEF SOLUTION ---------------------

PREPROCESSING
We removed drift, add offset/gain to make signal-round(signal) = noise, and we removed some sine peaks, notably 50Hz. We also found some small peaks around 350Hz and 1150Hz. Removing all these is not a perfect process, so we did that by different ways. In the end, we got a few slightly different signals for modelling.

MODEL

Ptran and state discovery

We use a single HMM model, with highly customized forward-backward algorithm. The key thing in the modelling process is to decompose the signal of high cat into subprocesses of lower cats. Let us denote the signal categories as cat 1, 2, 3, 4, 5, 6, corresponding to maximum open_channels 1, 1, 3, 5, 10, 4 (cat 6 only appears in test). Starting from cat1 which has Ptran as a 4x4 matrix of states [0, 0, 1, 1], we extend this matrix into a bigger one for each higher cat. For example: cat3 is combined by three cat1 processes, then it has Ptran of size 20x20, where each state can get value in [0, 1, 2, 3], and it is the combination of 3 states of 0 or 1, which are 3 states of 3 processes of [0, 0, 1, 1]. The similar thing is done for cat4 and cat5, where cat4 has Ptran of size 56x56, and cat5 has Ptran of size 286x286. We optimize the raw matrix (4x4) as an optimization problem. 

Algorithm

We made a highly customized fw-bw algorithm. If we denote the probability of signal at t falling in each state as s(t) (where each state is a row in the expanded Ptran matrix), then the normal forward pass is (roughly, and here for simplicity I skip normalization step for each time step calculation) we denote alpha0(t) = alpha0(t-1) x Ptran. Similarly the normal backward pass stopped at t would be beta0(t) =  beta0(t+1) x Ptran^T, then pred(t) = alpha(t) * beta(t) * Psig. Here, Psig is the Gaussian emission of the noise (signal - round(signal)) at each timepoint, which we can optimize as parameters too, and pred is the prediction.
We found that by integrating a "memory" of forward in doing backpass, the score can be boosted. So the customized procedure is 
beta1(t) = [(beta1(t+1) x Ptran^T )^coef1] * [(alpha0(t))^(1 - coef1)].

This procedure got us better beta. Similarly, we perform another pass where we use beta1 as "stacked" features for alpha2, which is
alpha2(t) =  [(alpha2(t-1) x Ptran )^coef2] * [(beta1(t))^(1 - coef2)].
In the end, a customized sum of these alpha's, beta's got us final result as:
pred =   [ c1 * (beta1) + (1-c1-c2) * alpha2 + c2 * (beta1 * alpha2) ] * Psig, 
where c1, c2 are parameters to be optimized too.

BLENDING and THRESHOLDING

Given the pred, now we have the probability of each state (state here is a state of 4 states [0 0 1 1] of cat1, or 20 states [ 0 0 0 1 1 1 2 2 .....] (maximum 3) of cat 3.  We take optimized averaged sum of several preds from different input preprocessed signals, and then simply calculate the single float prediction by states @ pred. This gives us a prediction like [0.45, 1.23, 0.24, 0.98, 3.55,...]. Now we need to threshold this pred into integer. We do that by an "unsupervised" method. For each signal batch of 100,000 points, we compute how much percentage that signal-round(signal) has absolute value less than a small value (such as 0.1, or 0.25 depending on cat). Then, in that 100K signal batch, we assign the same amount of labels from the prediction spectrum for each open_channel prediction. This method is to ensure that the label distribution estimation for each batch is applied to the prediction, so the prediction will roughly have the same label distribution as "good signal points" in that batch. This simple method seems to be very robust to overfitting, and quite fast. 

The fully optimized single HMM model like this can got us as high as 0.94584 on private LB.

I am sorry if my write-up is too hard to understand. Questions are welcomed.

WHAT DISTILLED IN MY MIND

One should approach this competition as an optimization problem with an element of machine learning, rather than a machine learning problem with an element of optimization. We found that pure optimization works really great for this synthetic data, and no serious overfitting has been observed. That's why we can quickly escalate on LB.

This is an important result for each of us. Personally I truly thank you to all of you again for this great competition, and again especially, to my two wonderful teammates, which I learn a lot from them. We will make our demo Kaggle notebook code public immediately, after getting the green light from the host @richardbj . And we will post another detailed solution write-up later, together with a full-scale github repo.

Thanks for reading!

EDIT: (scroll to the start of topic)
+ Full blog solution posted
+ Kaggle solution notebook published 
+ Leak explained 