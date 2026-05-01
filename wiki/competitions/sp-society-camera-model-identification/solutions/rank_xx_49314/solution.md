# My solution: Single model with a few quirks.

- **Author:** Andrés Miguel Torrubia Sáez
- **Date:** 2018-02-09T09:56:26.200Z
- **Topic ID:** 49314
- **URL:** https://www.kaggle.com/competitions/sp-society-camera-model-identification/discussion/49314

**GitHub links found:**
- https://github.com/antorsae/sp-society-camera-model-identification

---

Hi all! I had a lot of fun participating in this competition and in retrospect I've learned a few lessons which I'll share. Although I didn't score as high as I intended (my personal goal was to get 0.98 single model, gold medal) I am happy of having helped a lot of teams, both with the code, ideas and dataset.

My latest code is @ [Github repo][1] and you'll see that while I added a BUNCH of features, I didn't have time to even test them all (as most of us I'm limited by GPUs).

# Solution overview #

 - Single model (no ensemble)
 - Inputs: 512x512 crop size, whether the image is manipulated or not,
   and relative location of crop wrt canonical (i.e. vertically
   oriented) sensor resolution (e.g. center is 0,0; top left -1,1,
   bottom right 1,1). Random crops are displaced in 2x multiples since most CFA arrays are 2x2 so it is aligned.
 - Outputs: Class and type of manipulation performed, manipulation prediction is fed to main (class) FC head, with the expectation that knowing the manipulation will help the main classifier.
 - Feature extractor: DenseNet201 using avg pooling
 - Two fully connected layers 512, and 256; with 0.3 dropout each for main 
 - Class-aware sampling
 - Test-time augmentation using 28 total augmentations (for `unalt` images, less so for `manip ones`)
 - Loss function: x-entropy of class + 0.1 x-entropy of manipulation
 - Test probabilities equalization (instead of performing old-school
   inference)
 - Used 2 x 1080 Tis and 1 x 1070 Ti
 - Flickr CC dataset + organization dataset (I wasn't 100% positive Gleb's dataset was clean re: organization rules, so I didn't risk it).

# What worked

 - Class-aware sampling: it got slightly better results than weighted class weights.
 - Fine-tuning FC classes (both architecture and weights) freezing classifier.
 - Flickr CC dataset :-)
 - Equalizing test prediction probabilities: instead of just taking predicted classes, use probabilities to 

# What kind-of-worked

 - Feeding relative crop location to the main FC head. Motivation was that without information of where the crop is the net:  may not learn lens characteristics that easily (focal length, chromatic aberration, etc.) 
 - Validation set: my `val_acc` oscillated 0.01 points during epochs and then I saw a detrimental shakeup on private LB. I had a poor validation set.

# What didn't work

 - Mixup: I had a lot of faith in mixup, however mixup didn't improve training accuracy beyond 0.97, reason is I was feeding random crops taken at different locations with different manipulations; and the dual-output net was expected to classify the mixed-up class PLUS the mixed-up augmentation type. I new it was far fetched, and I should have (for a given mixup pair) used the same manipulation type so the net would have focused much more on learning the main objetive.
 - Experimental loss-function to "force" a flat target distribution. I thought this was so cool: adding a regularization term to the loss function which is basically the mean of the variance of target predictions within a batch. I needed to fine-tune the weight of the regularization term but didn't have time to test it properly. I could do this b/c freezing the classifier allowed me to focus on the FC layers which had ~10% of the net expressive power and do big batch sizes (128+) so the variance calculation was meaningful. Anyway, not sure if it even makes sense.
 - Ensembles: At the end I had 6+ models with ~0.97ish LB. I only had &gt;ONE&lt; submission left and I coded a too far-fetched ensemble code which attempted to reject outliers (softprobs below a certain threshold) and at the same time equalizing the target distribution. I must have introduced a bug b/c the 6-model ensemble only got 0.95 LB... so I didn't use and I didn't have any extra submissions left.

# Lessons learnt

 - Creating a good validation set is critical.
 - Adding extra samples works.
 - Should have used faux-labels
 - Don't get too excited if you can add more features that the resources/time you have to test and compare them.
 - Yes, I know, ensembles rule the LB. ;-)
 - Pytorch is faster than Keras. 

Best and congratulations to all teams, it's been a great learning experience!

-Andres

  [1]: https://github.com/antorsae/sp-society-camera-model-identification