# 4th place solution

- **Author:** Qishen Ha
- **Date:** 2019-09-08T09:08:46.720Z
- **Topic ID:** 107987
- **URL:** https://www.kaggle.com/competitions/aptos2019-blindness-detection/discussion/107987
---

# My Submissions

My best public LB:  `0.842` (with quick submit, so no private LB available)
My FINAL submit v1, with public LB `0.838` , private LB `0.932` , is based on my 6 models with best local CV.
My FINAL submit v2, with public LB `0.840` , private LB `0.933` , with more variance in ensemble models. 
My best single model, with public LB `0.840` , private LB `0.929`, which is EfficientNet-B7 with 224x224 input.

# Preprocessing

## Crop From Gray (Both training and predicting)

This function is shared in [here](https://www.kaggle.com/ratthachat/aptos-updatedv14-preprocessing-ben-s-cropping) (search keyword `crop_image_from_gray` in the page, thanks @ratthachat for sharing!)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F448347%2F0405798d336f82857988977e629f108b%2F_20190908171800.png?generation=1567930710772532&amp;alt=media)

## Apply Image Type (Only For Training)

I apply image type for every image in training set (2015 &amp; 2019) using the brightness of image boundary. 
From left to right in the following picture: `Type_0` , `Type_1` , `Type_2` 

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F448347%2F0fd5e78191a5373707c4faf3c83f1ad6%2F_20190908211528.png?generation=1567944954429547&amp;alt=media)



## Transform All Image to Type 2 (Only For Training)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F448347%2F8439f5c3e2a27fd2d548e460eb2da46c%2F_20190908173231.png?generation=1567931590044112&amp;alt=media)


# Augmentation

After crop &amp; resize all images to type\_2, I heavily transforming those images by:

Dihedral, RandomCrop, Rotation, Contrast, Brightness, Cutout, PerspectiveTransform, Clahe.

# Model

I find that large model training on high resolution images is much more likely to be overfitting, due to the small size of training set. So I use small model for high resolution / large model for low resolution.

* EfficientNet-B7 (224x224)  LB 0.840
* EfficientNet-B6 (240x240) LB 0.832
* EfficientNet-B5 (256x256) LB 0.831
* EfficientNet-B4 (320x320) LB 0.826
* EfficientNet-B3 (352x352) *LB Don't Know
* EfficientNet-B2 (376x376) LB 0.828

**LB is came from 5-fold testing x 8 Dihedral TTA**

Despite the difference in Public LB, all of these model have a similar local 5-fold CV around 0.933

↑ My FINAL submit v1 is simple avg these models.

And the FINAL submit v2 is based on v1, replaced B2 &amp; B3 models with a B7 and a B5 that trained on Ben's preprocessing data (image type, along with other tricks are also applied).

* EfficientNet-B7 (224x224 Ben's)  LB 0.834
* EfficientNet-B5 (256x256 Ben's) LB 0.833

local 5-fold CV of these 2 models is around 0.927

# Training Process

Pretrain on 2015 full dataset (both train and test) for 25 epochs without validation. Then do 5-fold CV on 2019 dataset.

# Predicting Process

Because of the 5-fold CV, I got 5 model files for each experiment.
For each experiment do 5 models * 8 Dihedral TTA predicting.
**I only do image preprocessing once for 5*8=40 test as for saving time.** In this case 40 times test cost ~10mins for predicting 1928 images.
With ensemble 6 models, the kernel took 50mins for committing, 6h for submitting.

