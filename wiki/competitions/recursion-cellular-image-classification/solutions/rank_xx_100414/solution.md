# [LB 0.583] simple metric learning approach

- **Author:** phalanx
- **Date:** 2019-07-18T11:56:54.917Z
- **Topic ID:** 100414
- **URL:** https://www.kaggle.com/competitions/recursion-cellular-image-classification/discussion/100414

**GitHub links found:**
- https://github.com/pudae/kaggle-humpback

---

share my approach, but only overview.
it is so simple and just baseline solution.
<strong> dataset </strong>
* only this competition's data, no external data
* image size: 384x384
* use 6 channels
<strong> model </strong>
* arcface approach is used
* densenet201(imagenet pretrained)
<strong> train </strong>
* train model with all data, then separate all data into each experiment
<strong> inference </strong>
* cosine similarity of train and test feature vectors