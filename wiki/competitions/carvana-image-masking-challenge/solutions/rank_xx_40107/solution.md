# 0.9970 Solution

- **Author:** Aleksei Tiulpin
- **Date:** 2017-09-27T20:37:48.460Z
- **Topic ID:** 40107
- **URL:** https://www.kaggle.com/competitions/carvana-image-masking-challenge/discussion/40107
---

Hi guys,

Here I will breifly describe my approach which I used to make 0.9970 (public and private LB).

 1. **Framework:** Pytorch
 2. **Network:**  Segnet based on VGG16 with batchnorm
 3. **Training:** random crops 768x768, rotation ±10 deg, horizontal flip, scaling ±20
 4. **Inference:** 1920x1280 (made padding+2 to the image width)
 5. **Validation:** each car was assigned an ID which were eventually used to make GroupKFold split (5 folds). The intuition behind this is **to not have the same cars in train and test folds**
 6. **Test set predictions:** average of 5 folds predictions with TTA (flips).
 7. **Hardware:** To make this to work, you need at least 4x1080.

Have fun :-)