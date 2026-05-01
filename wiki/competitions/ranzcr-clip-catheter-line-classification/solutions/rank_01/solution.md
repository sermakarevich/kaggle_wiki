# Our CV 0.976057 Ensemble Wins!

- **Author:** Qishen Ha
- **Date:** 2021-03-17T01:58:55.860Z
- **Topic ID:** 226576
- **URL:** https://www.kaggle.com/competitions/ranzcr-clip-catheter-line-classification/discussion/226576
---

Congratulations to all winners and thanks to the kaggle, the host and my wonderful teammates! @boliu0 @garybios

Our winning submission is based on 5 segmentation models (1024x1024 ~ 1536x1536) and 67 classification models (384x384 ~ 512x512), which took 8.7h to run.

Among our 22 submissions, this one has the 3rd highest pvt score but with the highest local cv —— **0.976057**

The cv strategy we use is Stratified Group K Fold.

Brief summary of our solution has been released by @boliu0 :
https://www.kaggle.com/c/ranzcr-clip-catheter-line-classification/discussion/226633

Furthermore, I've released our minimal pipeline here: https://www.kaggle.com/c/ranzcr-clip-catheter-line-classification/discussion/227128 which is able to reach **pub/pvt LB 0.972+** by training only on a single 16GB GPU.