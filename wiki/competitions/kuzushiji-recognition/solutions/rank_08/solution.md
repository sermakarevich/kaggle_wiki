# 8th place solution: Two stage & kuzushiji data augmentation

- **Author:** t-hanya
- **Date:** 2019-10-19T10:25:03.320Z
- **Topic ID:** 113419
- **URL:** https://www.kaggle.com/competitions/kuzushiji-recognition/discussion/113419

**GitHub links found:**
- https://github.com/t-hanya/kuzushiji-recognition

---

Thanks to organizers and Kaggle for such an interesting competition and congrats to everyone who enjoyed this challenge!

My approach is two stage pipeline. I used CenterNet [1] for character detection, and MobileNetV3 [2] for classification. The overview of my approach is shown in the figure below. All models were trained with single GTX 970 GPU installed on my home server, so my solution is relative resource efficient.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F394597%2Fb352a774b803ab9abedbd8d1b4333437%2F2019-10-19%2013.51.21.png?generation=1571478495979958&amp;alt=media)

## Detection

I chose CenterNet because of its anchor-free simple design. Kuzushiji characters have wide aspect ratio range and relative small to page size, so it seemed to be difficult to find good anchor box setting. 

* Architecture: ResNet18 + U-Net
* Data: Full training set to train single model
* TTA: Scale adjustment -&gt; Multi-scale + Bounding box voting (bbox voting is proposed in [3])

## Classification

I combined various data augmentation to improve accuracy.  (black grid lines are only for visualization)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F394597%2Fcacf64aafe6e31d4e81bb381fd3e9d65%2F2019-10-19%2016.44.51.png?generation=1571478553323751&amp;alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F394597%2F47aa0cd704c01ebf1bf7d5466f10d669%2F2019-10-19%2016.44.59.png?generation=1571478576515188&amp;alt=media)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F394597%2F0718a01671e0ab60beb6681908f24b42%2F2019-10-19%2016.47.18.png?generation=1571478604246238&amp;alt=media)

Other normal augmentation operations such as color, brightness, contrast, rotation and noise are also applied. Actual input images for training are as follows. These operations are implemented with `albumentations` library.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F394597%2F3194d2fb645ce38501df86ef26596315%2F2019-10-19%2016.53.23.png?generation=1571478627485652&amp;alt=media)

* Architecture: MobileNetV3 Large
* Loss: Standard softmax cross entropy loss
* Training: Use full training set to train single model
* Fine-tuning: Use full training set + pseudo label (filtered by score &gt; 0.9) with reduced data augmentation.
* No TTA (I tried multi-scale inference, but its contribution was very small.)

## Local validation

As discussed, group splitting by book title is important. The appearance of characters varies largely depending on the book. I used group split by book title for local validation to select hyper parameters, data augmentation types and threshold values for testing. I set the score threshold for detector to be 0.3 (&lt;- default = 0.5) to reduce false negatives predictions, and score threshold for classification to be 0.5 to reduce false positive predictions.

## Discarded ideas

* [Classifier] Oversampling of minor class and class balanced loss [4]. I tried these techniques to handle the class imbalance problem, but its contribution was very small.
* [Classifier] Sequence based training to use context (Reading order prediction -&gt; CNN + Bi-LSTM), but did not work.
* [Detector/Classifier] Collect large amount of unlabeled images from CODH web site, and use it for representation learning or semi-supervised learning. I gave up this idea because it requires huge computational resources and disk spaces.

## Code

All models were written with Chainer. Please check my github repo for more details.

- https://github.com/t-hanya/kuzushiji-recognition

## References

- [1] Objects as Points: https://arxiv.org/abs/1904.07850
- [2] Searching for MobileNetV3: https://arxiv.org/abs/1905.02244
- [3] Object detection via a multi-region &amp; semantic segmentation-aware CNN model: https://arxiv.org/abs/1505.01749
- [4] Class-Balanced Loss Based on Effective Number of Samples: https://arxiv.org/abs/1901.05555