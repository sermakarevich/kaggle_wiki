# Solution #5 tidbits (revised with code)

- **Author:** CPMP
- **Date:** 2018-12-18T06:18:03.017Z
- **Topic ID:** 75050
- **URL:** https://www.kaggle.com/competitions/PLAsTiCC-2018/discussion/75050

**GitHub links found:**
- https://github.com/jfpuget/Kaggle_PLAsTiCC

---

First, I want to congratulate Kyle for his awesome victory, due to a data driven approach rather than sophisticated machine learning.  Congrats also to all who managed to get something out of this complex and very unusual data set.  I am still not sure about why there is such gap on the leaderboard, as it seems that crossing 0.8 in the private LB was hard.  Passing the 0.7 bar on the public LB is yet another story, and all those who did it deserve special kudos IMHO.  In particular,  Ahmet's solo performance is impressive.  I also want to thank two of my team mates, SomethingIsWrong and Kun Hao Yeh for their contributions, especially on NNs and on stacking.  The third team member hasn't been active once I joined the team.   I'd also like to thank those who shared useful info, Kyle, Olivier, Grzegorz, Giba, to name a few.  Please excuse me if I don't cite you.  Last, but not least, the organizers deserve special kudos for preparing such a challenging dataset.  I learned a lot during this competition, and have no regret about it, even if for some time we hoped we would win it.

Here are some highlights of my part of our solution.  I almost only ran lightgbm given my team mates had decent NN models, RNN and MLP.  

There were several difficulties in this competition compared to others:

 1. Unevenly sampled time series.
 2. Biased training dataset
 3. Small training dataset
 4. Open classification with a catch all class

**Baseline**

Before looking at these issue I set a baseline with feature engineering on the light curves.  
I hand crafted all of them, as features from packages light gatspy, cesium, tsfresh where not as good, and were way slower to compute.  Features were computed with pandas, see  [here][1] for how to do it efficiently.  For eahc object_id, features were computed passband per passband, but also on the overall flux.   Some feature groups that proved useful:
 - Std, skewness, kurtosis.  Goal is to differentiate curves with peaks (supernova) for the other ones.  It also captures a bit the shape of the peak
 - Ratios.  For instance take the max for each passband, then divide by the largest one.  This give a view of the spectra.
 - Features based on difference between successive measurements (delta): average of delta sign change from one measurement to the next one (very strong), ratio of delta std over flux std: this isolates rapidly varying sources from others.
 - Magnitude. First issue was to estimate the absolute flux given we only have a difference to an unknown background.  I used flux max minus flux min, given flux min corresponds to a positive absolute flux once you add the background.  Then I tried two ways: the exact way, using distmod (I gave a link to a [page containing the way to do it][2] in the forum).  But I found that using max minus min times the square of hostgal_photoz was best.  Not sure why.  
 - Mjd diff. This was shared by Grzegorz Sionkowski in the forum.  std of detected days was also useful.
 - Flux was normalized by dividing by the max value, for each object_id.  The normalization factor was kept as a feature, but it wasn't important, as magnitude was capturing the scale more appropriately.
 - Bazin and [Newling][3] curve fitting.  I used fitted parameters as features, max values, rise and decay rates.  I used `scipy.optimize.curve_fit()` for fitting these curves.  These curves were only fit for extra galactic sources.  I extended the curves with a randomly generated measures before and after to capture cases where the peak was before or after the observation period.   

**Objective function**

Thanks to Giba probing we know the class weights in the competition evaluation function.  Compared to log loss, the evaluation function take the average class per class.  One  way to mimic this is to use sample weights.  For each sample, the weight is the class weight divided by the class frequency.  I found this right away which is why I reached top 10 scores within a couple of days after entering the competition.  There was absolutely no need to implement complex loss functions.  For NN, I saw some using frequencies computed batch per batch.  This is unstable IMHO.

**Training time data augmentation**

While a common practice in deep learning, training time augmentation is not widely used with other models.  Not sure why.  Here I generated variants of each training source using the flux err. I generated new flux by adding a Gaussian noise with flux err std.  Best I found was to add 5 randomized version of each object light curves. The only trick is to make sure that all derived light curves stay in the same fold than the original, otherwise we face a severe target leak issue.  This improved my LB by 0.003 if I remember well.

This baseline led me to a 0.855 public LB obtained by blending a lgb model with a mlp trained on a subset of the features.   This is when I was invited to join my team mates, which I accepted easily given they were leading the competition LB at the time.

**Stacking**

An immediate benefit of teaming was stacking proposed by SomethingIsWrong.  Using out of fold prediction for train data, and test predictions from the Kun Hao Yeh RNN, I got a LB of 0.801.  This is the first confusion matrix I shared on the forum.  We used 2nd level stacking in a similar way.  This explains about half of the progress we made since teaming, yielding 0.775 LB score.

Let's now revisit the remaining issues of the competitions

**Unevenly sampled time series**

The way to fix this is to interpolate the curves.  I tried Bazin, Newling, and Gaussian process.  My team mates tried autoencoders, but results were disappointing.  GP seemed the most promising, confirmed since by Kyle solution, but I started too late on it, finished the last day of the competition.  I used celerite with a Matern32 kernel.  Here are examples of fit using the three methods.  For Bazin and Newling I aligned the curves for each passband by refitting the curves using a fixed t0 obtained by averaging the t0 fitted on teach passband.  Here is an example of fit for object_id 4173 with the three techniques.

celerite:

![celerite fit][4]

Bazin:

![bazin][5]

Newling:

![newling][6]

I planned to use these to generate new, evenly samples time series and compute features on these.  Unfortunately, mastering celerite took me too much time and I could only make one submission the last day.  It was promising at 0.766, but a bit worse than my best sub.  Kyle solution makes me regret to not have started this before.  But I'm happy to have learned about this technique, hope I'll reuse in future projects or competitions.

**Biased training dataset**

Training data is biased compared to test data.  First, class 99 is missing.  Second, distribution of sources is different.  For instance ddf sources are way more frequent in train than in test.  Adjusting weights to cope with ddf frequency did not improve my LB, but it did not degrade it either.
Another bias comes from hostgal photoz. Here is the distribution of each class in train data by hostgal_photoz.  Blue background is the full train data.  Orange is each of the extra galactic classes.

![photoz][7]

We can see that two classes have a very different distribution which does not make sense from a physics point of view.  It means that hostgal_photoz will isolate these two classes when it should not.  My fix was to remove hostgal photoz and only keep the binary version 0 or positive as it separates galactic sources from the rest.  I degraded CV but improved LB.   There is also a difference in distribution of source by hostgal photoz between train and test.  I wanted to address it by reweighting samples accordingly, but I only thought of it day before last, and we didn't have enough submissions to test it properly.

**Small training dataset**

I addressed it with TTA both for lgb (see above) and for NN, see above.  I also started using Gaussian process but could not finish in time really.  Issue is to augment data without introducing new bias. Using Gaussian noise with flux_err is easy, but interpolating curve along the time dimension is trickier.   I am not sure I would have done it properly anyway, and I am eager to look at Kyle's solution in detail to see how he did it. 

**Open classification**

We were given an open classification problem, where train data does not contain all classes.  I did quite a lot of research and found relevant papers for deep learning approaches that I passed to my team mates (see Kun Hao Yeh write up for the links).  I also looked at some anomaly detection approaches but didn't found them useful.  In the end we used Olivier's approach with some scaling of class_99 probabilities.  We did not probe LB to find better ways, and maybe we should have.  For some reason, I am extremely reluctant to perform any LB probing. This time it may have cost us some ranks in the LB.

**What did not work**

Lots of things.  The foremost one is that cross validation was not reliable.  This is because train data is too small and biased compared to test..  I think that with more bias correction it can become reliable, but we did not invest enough time in it.  Then a number of techniques we tried unsuccessfully include:
 - Auto encoder, both latent vectors or generated curves
 - Anomaly detection
 - KNN
 - CNN
 - Adversarial validation
 - Gaussian Process (lack of time)
 - k_correction (undo redshift)
 - LombScargle

Edit: I shared some of my code on [github][8].


  [1]: https://www.kaggle.com/c/PLAsTiCC-2018/discussion/71398#latest-430428
  [2]: https://en.wikipedia.org/wiki/Distance_modulus
  [3]: https://arxiv.org/pdf/1010.1005.pdf
  [4]: https://storage.googleapis.com/kaggle-forum-message-attachments/440975/10892/celerite.png
  [5]: https://storage.googleapis.com/kaggle-forum-message-attachments/440975/10894/bazin.png
  [6]: https://storage.googleapis.com/kaggle-forum-message-attachments/440975/10895/newling.png
  [7]: https://storage.googleapis.com/kaggle-forum-message-attachments/440975/10893/hostgal_photoz_all.png
  [8]: https://github.com/jfpuget/Kaggle_PLAsTiCC