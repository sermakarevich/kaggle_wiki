# How to get a top 1% scoring solution with no ensembles

- **Author:** Aladdin Persson
- **Date:** 2021-05-30T14:45:13.003Z
- **Topic ID:** 242755
- **URL:** https://www.kaggle.com/competitions/diabetic-retinopathy-detection/discussion/242755

**GitHub links found:**
- https://github.com/aladdinpersson/Machine-Learning-Collection

---

For practice I tried to obtain a high score on this competition, obviously it's not fair since there's been a lot of advances since the deadline of the comeptition but nevertheless I think my solution is quite simple and obtains a top 1% solution in the leaderboard with a single model and no ensemble. 

I've created a YouTube video of me detailing each step of the solution: 
https://youtu.be/YxQYvhap3kE

Here is the GitHub code:
https://github.com/aladdinpersson/Machine-Learning-Collection/tree/master/ML/Kaggles/DiabeticRetinopathy

But let me also do a quick summary of what works (and what didn't for me). I first did a baseline solution with EfficientNet-B3 and image size of 120x120 in order for relatively quick iterations.

BASELINE (B3, 120x120 image resolution):
* Val score: 0.55
* Public score: 0.52648

I then added preprocessing of the images by removing the black borders and maining the aspect ratio of each.

+ Preprocess the images:
* Val score: 0.60 (+0.05)

I then improved the loss function, first I used CrossEntropyLoss but since this doesn't correspond very well to the QuadraticWeightedKappa score, I changed to MSE.

+ Improve the loss function (MSE -> convert to integer predictions):
* Val score: 0.65 (+0.05)

+ Get balanced data loader (Didn't work for me)
(class_weights=[1,2,2,2,2] -> Doesn't work either)

+ Heavy data augmentation (for some odd reason, this didn't work?)
* Val score: 0.63 (-0.02)

Weird that we didn't get an improvement here. Thinking maybe it's the
image size, maybe using some bad augmentation?

+ Blending (Left and Right eye information)
* Val score: 0.67 (+0.02)

+ Increase image resolution
Res 300x300: 0.736 (+0.08)
Res 500x500: 0.787 (+0.05)
Res 728x728: 0.837 (+0.05)

Then using left and right eye information and trained the small neural network on top of it got me:
Public score: 0.84613
Private score: 0.83880

Ideas for improving further:
* Train on the validation data (4000 examples)
* Larger model (B4,B5,B6,B7?)
* Larger image resolution
* Better data augmentations method (Randaugment?)
* Ensemble for the blending model (fast to train)
* Ensemble of various CNN models
* Tweaking hyperparameters
* Better loss function, better proxy for WeightedKappa
* ? Comment ideas below



