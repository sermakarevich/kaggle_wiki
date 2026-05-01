# Solution 1178 Public / 29 Private

- **Author:** CPMP
- **Date:** 2017-11-30T09:50:01.493Z
- **Topic ID:** 44614
- **URL:** https://www.kaggle.com/competitions/porto-seguro-safe-driver-prediction/discussion/44614
---

First, let me say you'll learn way more useful things from top teams than from this solution.  Like many I'm eagerly waiting for Michael Jahrer magic to be disclosed.  But other teams, esp #2 already shared very insightful info.  Reading what top teams share is how one can really learn on Kaggle.

Second, let me thanks the organizers for this challenging competition.  My strength is in feature engineering based on understanding of the underlying real world phenomenon, but here, with anonymous features in an industry I don't know was very challenging to me.

Third, let me thank all those who shared a lot, starting with @Tilii and @Olivier. There are many more, and I wish I could list them all.

Back to my own solution, nothing really fancy, mostly XGBoost models, with few LGBM, RGF, and Keras models. Let's look at ingredients one by one.

**Cross Validation**

It became clear very rapidly to all that there was a huge variation of gini scores among folds, whatever the model used.  To me it meant that public LB was no different, and therefore was not reliable.  Relying on pubic LB was like optimizing for a single fixed fold throughout the whole competition: just too risky.  I therefore focused on decreasing variance of my models.  One great way to do it is averaging.  There is some math behind this, known as central limit theorem.  If we assume gini score is a random variable of unknown distribution and standard deviation S, then each model training creates one instance of that random variable.  Then averaging over N runs has a std of S / sqrt(N).  In order to achieve this we need independence of each random variable, which means that we should not rely on the same random seeds in our algorithms.

My CV setting was therefore to run 5 stratified cross validations, with a different fold generator seed each.  Each CV was a 5 fold.  And I ran 3 model training for each fold, again with different seeds.  Therefore I train 75 models each time.  I then average the out of fold predictions, and the test predictions over the 75 models.  For NNs, given the longer training time, I only ran each fold with one seed.

The score for averaged OOF predictions was very well correlated with public LB, which enabled me to tune parameters and feature engineering effectively, and ignore the public LB till the end.  I only checked that public LB and CV evolved the same way, which they always did for first level models.  

**Feature Engineering**

Very simple, too simple obviously when I see top teams solutions.  I removed some features as it is another way to decrease variance.  I started from @Olivier feature selection kernel, and removed car_14 and the two calc features he had still.  

Categories were one hot encoded, numerical were either left as is, or binned using @Tilii entropy based binning.  When numerical were not binned I created a binary for their missing value.  I trained models using both variants.  The only new feature I introduced was counts of feature interaction for (ind_0 and ind_17_bin).  This alone gave me a 0.0005 lift.

A last variant was to replace categorical features by embeddings from NN models, following the idea of [categorical embedding paper][1].  These models performed well on public LB but a bit less than the ones with original categorical values on the private LB.

**First level models**

XGBoost, LightGBM, RGF, and NN.  I spent time tuning XGBoost parameters.  Parameter tuning gave me at least 0.004 LB improvement.  Here is what worked best for me

    params =  {
      "objective"           : "binary:logistic",
      "eval_metric"         : "rmse",
      "eta"                 : 0.02,
      "max_depth"           : 5,
      "min_child_weight"    : 6,
      "gamma"               : 10,
      "subsample"           : 0.7,
      "colsample_bytree"    : 0.5,
      "alpha"               : 16,
       "lambda"              : 1,
       'tree_method'       : 'hist',
       'nthread'           : 20,
       'base_score' : y_train.mean(),
        'max_delta_step'    : 1,
        'scale_pos_weight' : 3
    }


Idea  for min_child_weight and scale_pos_weight is to go as deep as what can isolate at least two claims.  The rest is heavy regularization.  In hindsight, the need for such heavy regularization should have led me to consider linear models more seriously.

I trained xgb and lgb models with several objectives, logistic regression, regression, and poisson.

For NNs I used 3 architectures.  One is a feed forward model with 3 levels, a second one is an extension of a libffm model , and the third one is an extension of a libfm model.  I'll share the libffm and the libfm models in more detail later.

**Ensembling**

I was fearing overfit like hell, and went for a very (too) conservative approach.  I use a weighted combination of models, but restricted weights to be positive.  I tried various ways to do it, and best for me was to use Ridge regression  It gave results similar to using scipy minimize() as proposed by @FabienDaniel for a tiny fraction of the time.  Maybe using scipy minimize would have got me few place higher, but I did not have time to run it in the last day of the competition.  Allowing negative weights was better at first, but led to overfit when the number of base models increased.

Given Ridge implementation in sklearn does not support positive weights, I iterated: run it, remove the model with the largest negative coefficient, and repeat until all coefficients are positive. I ran Ridge in the same 5 stratified 5 folds as for first level.  To be clear, for each fold seed, I ran Ridge on the oof predictions corresponding to the same folds, i.e. I ran a Ridge selection process 5 times, one for each fold seed.  Using different folds at level 1 than level 0 overfit for me.  That was the bug I have been chasing in my ensemble till I found it the last day.  It is ironic I made that mistake because I [explained why one should not use different folds when ensembling][2]

**What did not work**

I noticed that there was a correlation with rows that were quite different from the rest.  I tried to capture that in various ways, using knn, isolation forrest, gaussian mixture models, clustering, but they all led to overfit.  Just using isolation forrest in particular yield a gini score above 0.23 which is quite amazing to me.  I'm sad I didn't manage to use it effectively.

I spent too much time on XGBoost instead of looking at other models less prone to overfit.

Lambda rank was disappointing, both for xgboost and for NNs, I didn't use any resulting model in my ensemble.

**Public Kernels**

I decided to not use them after I saw a few very popular kernels that were obviously overfit to public LB.  This was too extreme as several kernels proved to be very useful to others.  I did reuse some of @Tilii and @Olivier's code though, but I should have looked at more kernels.

**Final words**

Trust what you do.  Here one has to trust local CV.  Beware, this may not be the case in other competitions. 

I can't say I was not impacted by my rank sinking by more than 1000 during the last weeks of the competition, and my inability to reach 0.287 on the public LB, but I was convinced people were overfiting to public LB in mass.  I'm very happy to have been right on this.

  [1]: https://arxiv.org/abs/1604.06737
  [2]: https://www.kaggle.com/c/porto-seguro-safe-driver-prediction/discussion/43467#245043