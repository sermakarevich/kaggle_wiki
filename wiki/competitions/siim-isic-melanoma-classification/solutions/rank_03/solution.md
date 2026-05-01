# 3rd place solution overview

- **Author:** Masdevallia
- **Date:** 2020-08-18T21:03:58.107Z
- **Topic ID:** 175633
- **URL:** https://www.kaggle.com/competitions/siim-isic-melanoma-classification/discussion/175633

**GitHub links found:**
- https://github.com/Masdevallia/3rd-place-kaggle-siim-isic-melanoma-classification

---

Code available here: https://github.com/Masdevallia/3rd-place-kaggle-siim-isic-melanoma-classification

Hello everybody!

Well... I am speechless. I am quite new at Kaggle and was not expecting such a good result, it has taken me completely by surprise.

First of all, I need to deeply thank the entire Kaggle community. I've learned a lot throughout the entire competition thanks to all the knowledge and insights you have generously shared. Thank you also to the organizers and Kaggle for hosting the competition.

I am away on vacation with a limited internet connection, but I will share my solution as soon as I can.

As a quick summary, my main submission was an ensemble of 8 different models built with various combinations of image sizes (256, 384, 512, 768). Many thanks to @vbhargav875, whose notebook "EfficientNet-B5_B6_B7 TF-Keras" was an incredible starting point. I used CV to implement some experiments, but my finals models where obtained with all available data (without validation). I used 2017-2018-2019 + 2020 TFrecords (huge thanks to @cdeotte), hair augmentation (thanks to @nroman and @graf10a), heavy TTA, EfficientNet-B6 models and metadata (thanks to @titericz). This approach scored: 0.9481 private LB, 0.9596 public LB.

However, I wanted to try to ensemble some public notebooks too, in order to add some diversity. I decided to go ahead with these two amazing notebooks, which introduced some juicy techniques that I didn't have time to test:
- https://www.kaggle.com/rajnishe/rc-fork-siim-isic-melanoma-384x384 (thanks to @rajnishe).
- https://www.kaggle.com/ajaykumar7778/efficientnet-cv (thanks to @ajaykumar7778).

This approach scored: 0.9484 private LB, 0.9620 public LB.

Congratulations to all participants! I know that I still have a long way to go, but I am looking forward to continuing to grow alongside this incredible community.