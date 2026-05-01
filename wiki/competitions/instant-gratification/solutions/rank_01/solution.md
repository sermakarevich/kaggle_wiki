# 1st Place Solution Sharing

- **Author:** infinitezxc
- **Date:** 2019-06-21T05:25:22.710Z
- **Topic ID:** 96549
- **URL:** https://www.kaggle.com/competitions/instant-gratification/discussion/96549
---

It is really a surprise to me that we finished first, a bit of luck lol

I looked into the problem in the last few days and the sharing really helps a lot, especially Chris's [post](https://www.kaggle.com/cdeotte/pseudo-labeling-qda-0-969) explaining QDA and Pseudo Labeling, and Infinitewing's [post](https://www.kaggle.com/infinitewing/create-validation-datas-by-make-classification) explaining how many clusters are in each class. Many thanks!

Our solution is kind of simple and direct,
### Step 1
use QDA to get cv predictions
### Step 2
add pseudo labels to testing data and flip y with not matched labels for training data to generate new training data
### Step 3
use GMM to divide each batch to 6 clusters, with a simple method to evaluate the clustering performance, and transform clustering labels to class labels
### Step 4
repeat step 2 and step 3 once.

We didn't do much tuning except for some threshold selections and got 0.9754 for CV, 0.9744 for public LB and 0.97598 for private LB.

The full code is [here](https://www.kaggle.com/infinite/v2-all-gmm).

So just keep it simple and happy kaggling. :)