# 7th Place Solution [RaddbotnaKama 200d]

- **Author:** RabotniKuma
- **Date:** 2021-03-17T05:36:49.527Z
- **Topic ID:** 226621
- **URL:** https://www.kaggle.com/competitions/ranzcr-clip-catheter-line-classification/discussion/226621

**GitHub links found:**
- https://github.com/analokmaus/kaggle-ranzcr-clip-public

---

First of all, I would like to express deep gratitude to organizers and all the teams for making this competition possible. Also, I would like to thank my teammates - @yasufuminakama and @raddar .

Code will be available at: https://github.com/analokmaus/kaggle-ranzcr-clip-public

Here is the overview of our pipeline: 
![pipeline](https://pbs.twimg.com/media/EwqG7gdVcAEOmHS?format=jpg&name=large)
(n=7)

## Preprocessing 

Input image size had a good correlation with model performance. We used 768 px input for all models, considering the training / inference time. For data augmentation, we used some common transformations such as horizontal flip, affine transform, random brightness / gamma, optical distortion etc. 

## Architectures 

We used **UNet-CNN** architecture. Output of UNet was segmentation mask consisting of three channels - ETT, NGT, and CVC+SGC. UNet was supposed to play the role of spatial supervision. Thus, compared to normal CNN-only architecture it showed more robust performance and higher CV / LB correlation. 

![model](https://pbs.twimg.com/media/EwqHtBDVgAIorDd?format=jpg&name=medium)

As for backbone, big model in general performed better. We used ResNet200d, EfficientNet-b7, and NFNet-F1. 

Since there wasn’t ResNet200d encoder for segmentation_models_pytorch, we implemented it. [Implementation](https://www.kaggle.com/analokamus/resnet200d-encoder-for-segmentation-models-pytorch?scriptVersionId=56975633)

## Training procedure 

For UNet-CNN model, we trained UNet on additional annotations provided by competition host. And then trained the whole network on all images. Since we were not able to build a stable NFNet UNet encoder, we trained NFNet in the same way as [three stage training](https://www.kaggle.com/c/ranzcr-clip-catheter-line-classification/discussion/207577) by @yasufuminakama.

## External dataset 

Utilising external CXR dataset was another key to improve model performance. We pseudo-labelled NIH and MIMIC CXR dataset using our best performing model, and sampled a subset with balanced class distribution from each dataset in order to reduce data size. 

We trained new student model with pseudo labels on external dataset. New student model was supposed to have a different feature extractor from teacher model. We finetuned student model on original dataset, and observed better performance than teacher model (see [this discussion](https://www.kaggle.com/c/ranzcr-clip-catheter-line-classification/discussion/215910) by @ammarali32 ).

We did also test conventional single stage pseudo labelling. While we observed slight uplift in performance but we gave it up because it converged quite slow.