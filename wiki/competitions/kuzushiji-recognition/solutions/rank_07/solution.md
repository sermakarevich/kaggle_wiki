# 7th place solution

- **Author:** K_mat
- **Date:** 2019-10-16T03:52:56.097Z
- **Topic ID:** 112899
- **URL:** https://www.kaggle.com/competitions/kuzushiji-recognition/discussion/112899
---

Thanks to organizers for this interesting challenge and congrats everyone who enjoyed this challenge!
I joined this competition to learn CNNs. That’s why I don’t have a personal GPU(so my work is conducted on google colab) and didn’t use any pretrained/predefined model, but that gave me a lot of knowledge and experience.

## Approach
Most of my solution is written in [my kernel](https://www.kaggle.com/kmat2019/centernet-keypoint-detector). The overview is drawn in the attached figure.

- Two stage (Detection and Classification)
- Validation: Group Split by book titles.
  -&gt; This results gave me the idea of domain adaptation, but in vain except pseudo labeling.


![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F2938236%2Fc91592a8f1bed77658962edb705723d0%2Ffig.jpg?generation=1571197209830549&amp;alt=media)



## Detection
- Architecture: CenterNet (input:512x512, output:128x128)
- Augmentation: Cropping, Brightness, Contrast, Horizontal flip
- TTA(flip) &amp; Ensemble

As I wanted to use a shallow model(smaller than Resnet34) due to the lack of machine resource, I focused on the specific resolution of CNN layers. Considering the size of the objects, 64x64 or 32x32 is important and smaller than 16x16 is useless for my model. Finally, I got a very accurate model with IoU~0.90, F1(IoU&gt;0.5)~0.98 and F1(center)~0.99.

## Classification
- Architecture: Resnet base (input:64x64), aspect ratio and size of object are concatenated at FC layer
- Augmentation: Cropping, Erasing, Brightness, Contrast, 
- TTA(Size, Brightness) &amp; Ensemble
- Pseudo labeling

Classification model is not unique at all. I wanted to try other models and augmentations.

## I also tried...
- Language model with LSTM
-&gt; very small improvement

- Domain Adaptation like DANN
-&gt; Pseudo labeling worked better.

Thanks again to everyone!