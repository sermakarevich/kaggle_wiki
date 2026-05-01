# Low Budget LB 0.9759 kaggle-kernels-only solution

- **Author:** Henrique Mendonça
- **Date:** 2019-09-27T02:08:47.467Z
- **Topic ID:** 110346
- **URL:** https://www.kaggle.com/competitions/recursion-cellular-image-classification/discussion/110346
---

I will try to summarise here my part of the 2 months battle with Kaggle kernels in this comp.
Our team's solution was basically entirely run on kaggle GPU's (mostly prior to the new quotas).
The final kernel is here: https://www.kaggle.com/hmendonca/fold1h4r3-arcenetb4-2-256px-rcic-lb-0-9759

**Quick outline in chronological order:**
 1. CV split by experiments about ⅓ of the data, 3 folds.
 2. Trained a quick and dirty classifier (left it training while analysing the data) with all 1108 classes, 6 channels and no augmentation. OK: **LB 0.10-0.25** and established a reasonable learning rate schedule which was used in the rest of the comp.
 3. Normalised the data by experiment mean and std, added random crops: **LB 0.32**
Added more aug: no improvement.
 4. Added ArcNet head with 512 features and default params, using pre-trained model from above, eventually **LB 0.35**
 5. Started training with each cell type as a different class 1108 * 4 = 4432 classes: **LB 0.44**
 6. Cell type balancing in training data: **LB 0.45**
 7. Added the 31 controls to the training data (but not to validation) 1139 * 4 = 4556 classes: LB 0.46
 8. Added a custom cosine distance loss to the ArcNet features (same class should be close to each other, different classes far...) **LB 0.47**
 9. PCA showed that 100 dimensions explained all the variance in features, so I reduced the ArcNet features to 200 (double, just in case ;) **LB 0.52**
 10. Applied plates leak, loads of normalisation and assigned single treatment per plate LB 0.82 !!
More normalisation, and lots of multi-fold ensembles later: **LB 0.88** (Thanks to @aharless and @giuliasavorgnan)
 11. Used the former predictions as pseudo labels and trained further with train + test data, eventually **LB 0.93** (this process was repeated a few times, always training the latest models with pseudo labels from the best possible submission/ensemble in an amazing team effort! Thanks @aharless @giuliasavorgnan @stillsut @lastlegion)
 12. Failed badly trying to blend the new best models (single models had better LB than the blends) probably due to models overfitting to the pseudo labels?
Reduce the amount of pseudo labels in the training data (from 50/50% to 33/66% now) and improved feature distance metric: **LB 0.943**
 13. Out of gas, $$ and quota, but I have never learned so much in a comp before! Super happy with the result

The code for all that is in the [kernel linked above](https://www.kaggle.com/hmendonca/fold1h4r3-arcenetb4-2-256px-rcic-lb-0-9759) (including some visualisations).


**In the beginning**
I basically started looking at the data and decided to just try a normal classifier without any fanciness. I ported an EfficientNetB4 kernel from another comp and watched the batch loss for a few different learning rates.
The loss during cosine annealing with warm restarts is very informative, almost as much as the LR finder scheduler used in fast.ai, so after a couple of runs you can work out what is too high and what is too low, and also how much you need to decrease it from epoch to epoch.
I was training 3 folds and later 3 architectures (EfficientNet B4, B5 and seResNet-xt101). However, the journey described above is actually mainly from the initial B4 I used, and that also ended up being the best model and submission. Its weights were carved slowly by training several different heads one after another, with several branches used to experiment with different ideas.
Unfortunately, we didn't have the budget to do clean experiments and try each idea with their optimal hyper-params and initial conditions. Therefore, some changes used here might not have been optimal but still ended up improving the score, so I had to keep them in the pipeline for the lack of a better reference.

**Normalisation and Post-processing:**
The experiment setup let out a lot of information, and thanks to the public kernels that was made clear for everyone. That played a huge role for us to improve the submission score and create the pseudo labels. Cheers @zaharch and @christopherberner !
Looking at the raw model predictions we could see that the initial models were obviously preferring some treatments to others. The predictions weren't balanced across the different classes, but we knew that they should, so a basic idea was to normalise across all treatments. Each treatment should appear exactly the same number of times in each experiment. Normalising the prediction probabilities across the siRNA already helped increasing the validation and LB score.
Andy and Giulia went further and created normalisation loop iteratively normalising the probabilities vertically and horizontally until convergence.
This process showed great improvements in both validation and LB scores and was crucial to our solution. 

**Platform**
As I mentioned before, the solution was run on GPU only.
TPU's would have been amazing but I had a look initially and wasn't super excited about its pytorch support. I have also trained a ResNet101 model using Colab and the provided notebook in the comp's intro, but I found it a bit too annoying to work with all the deprecated TF code (hopefully it will get better soon as they're fixing the new TF2.0), so I gave up after a few days and went back to PyTorch. Maybe that was a mistake?
We had a few GCP credits but $400 goes really quick, and we only made a few experiments in the beginning. I also used some more (including a bit of my own pocket) to train another few models improving the pseudo labels a bit. However, our best model was trained exclusively in kaggle in about 13 runs in total (100hrs approximately, excluding all abandoned branches)

I tried Colab again after the kaggle quotas were introduced, but I found their GPU notebook quite flaky, as it keeps disconnecting my runs during training :(
Maybe I should buy a GPU lol

Many thanks to all the organisers and the amazing community of kagglers always sharing some much!