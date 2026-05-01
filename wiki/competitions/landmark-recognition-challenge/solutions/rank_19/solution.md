# My single-(ok, 1.5-)model solution and source code [19th place]

- **Author:** jan
- **Date:** 2018-05-30T22:41:02.223Z
- **Topic ID:** 57919
- **URL:** https://www.kaggle.com/competitions/landmark-recognition-challenge/discussion/57919

**GitHub links found:**
- https://github.com/jandaldrop/landmark-recognition-challenge

---

My solution consists of two stages, the first stage is given by a finetuned Xception model with sigmoid activation layer trained on landmark and non-landmark images to more naturally reject non-landmark images. I used a generalized average pooling layer, which has been shown to improve landmark recognition performance (https://arxiv.org/pdf/1711.02512.pdf). Also, I implemented a slightly reweighted loss, but I am not sure if this makes a difference (at least it doesn't seem to hurt, see the explanations in the repo for details).

This NN classifier alone resulted in a (public/private) GAP of 0.145/0.149. (On an easy dev set comparable to the training data without non-landmark images, this model has a GAP of about 0.96).

As a second step I use Google DELF features (https://arxiv.org/abs/1612.06321) to rescore every image by comparing it to (up to) 32 landmark images of the proposed category (max num. of inliers in one image). 

The total confidence for the prediction is then computed by a weighted average of NN and DELF confidence, so that the NN and the DELF confidences contribute roughly half for images with typical DELF-based scores (wheras very high DELF scores dominate the average).

The full model lead to a GAP of (public/private) 0.211/0.192.

I uploaded the source code (as jupyter-notebooks) on github: https://github.com/jandaldrop/landmark-recognition-challenge/
and I'd be happy to receive some comments ;)