# [LB0.155] baseline solution

- **Author:** phalanx
- **Date:** 2021-01-05T08:45:41.233Z
- **Topic ID:** 208837
- **URL:** https://www.kaggle.com/competitions/vinbigdata-chest-xray-abnormalities-detection/discussion/208837

**GitHub links found:**
- https://github.com/trent-b/iterative-stratification
- https://github.com/PeizeSun/SparseR-CNN

---

share my solution overview, it is just baseline solution
```
[detection]
dataset
  - no external data
  - image resolution: 512x512
  - use only abnormal images (remove class 14)
model
  - sparse rcnn
  - use this repo: https://github.com/PeizeSun/SparseR-CNN
  - encoder: resnet34(imagenet pretrained)
  - others: random initialize
train
  - single fold
  - augmentation: hflip, scale, shift, random brightness/contrast
  - cls loss: focal loss, regression loss: l1 and giou loss
  - epochs: 60
  - optimizer: Adam
  - scheduler: cosine annealing

[classification]
classify abnormal image
dataset
 - no external data
 - image resolution: 512x512
 - use all images
model
  - resnet50(imagenet pretrained)
 train
  - 5fold
  - augmentation: hflip, scale, shift, rotate, random brightness/contrast
  - loss: bce
  - epochs: 15
  - optimizer: Adam
  - scheduler: cosine annealing

CV: 0.332, LB: 0.155
```