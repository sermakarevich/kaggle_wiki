# 11th Place Solution - Utilizing High resolution, Annotations, and Unlabeled data

- **Author:** YoonSoo
- **Date:** 2021-03-17T00:01:52.037Z
- **Topic ID:** 226557
- **URL:** https://www.kaggle.com/competitions/ranzcr-clip-catheter-line-classification/discussion/226557

**GitHub links found:**
- https://github.com/qubvel/segmentation_models.pytorch
- https://github.com/qubvel/segmentation_models

---

Congratulations to the winners. It was an honor to compete with brilliant minds.

I'll first summarize the history of my public scores.

1. efficientnet-b5 baseline: **0.956**
2. downconv: **0.959**
3. segmentation pretrain: **0.963**
4. other optimizations: **0.966**
5. 5fold: **0.970**
6. pseudo training (*For brevity, I'll call `pseudo-labeling->training` as `pseudo training`*): **0.972**
7. 5fold & ensemble with b4, b6: **0.972**

This is the model I used.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1796795%2Fb1fac286781793dc0ee4674cb04f3859%2F2%20(1).JPG?generation=1657688615932601&alt=media)

Now I'll go into details of the 3 main problems that I faced and the solutions for each of them.

## 1. How to utilize high resolution? - Downconv

We are given >2048x2048 resolution images, and we lose information when we downsample. So like many observed, increasing the resolution boosts the score quite much. 

I wanted to use 2048x2048 resolution, but it was too large to fit the computer. So I used one convolutonal layer to downsample the image from 2048x2048 to 1024x1024, then used regular CNN. GPU memory usage was almost identical to when using plain 1024x1024 image as input. It was inspired by @ekydna 's method at https://www.kaggle.com/c/understanding_cloud_organization/discussion/118255

To be precise, I used following pseudo code. I concatenated avgpool-ed input with downconv-ed input.

```python
def __init__():
	self.avgpool = nn.AvgPool2d(2)
    self.downconv = nn.Sequential(
        nn.Conv2d(1, 7, kernel_size=5, stride=2, padding=2, bias=False),
        nn.BatchNorm2d(7),
        nn.ReLU()
    )
def forward(x):
	x = torch.cat((self.avgpool(x), self.downconv(x)), dim=1)
    features = CNN(x)
```

## 2. How to utilize catheter position annotations? - Pre-training

We are given additional catheter position annotations for some of the image, so it was natural to find a way to leverage this information. Segmentation models came to mind first, so from the start, I processed the annotations to segmentation masks and used UNet architecture.

At first, I tried to use multi-task learning, but I couldn't make it work. I suspect that it is difficult for the model to squeeze out the classification loss, when there is also segmentation loss.

Then, I tried pre-training approach which worked. I pretrained UNet with segmentation loss only, used pretrained UNet encoder to train for the classification. You need to increase pos weight for the segmentation bceloss to make it work.

Also, I tried concatenating mask predictions to the image input, but couldn't make it work to increase CV.

## 3. How to utilize unlabeled data? - Pseudo-training

There are a lot of external datasets, like listed in  https://www.kaggle.com/c/ranzcr-clip-catheter-line-classification/discussion/220873 ,  which we could use for the competition(https://www.kaggle.com/c/ranzcr-clip-catheter-line-classification/discussion/222644#1231865). But the thing is, they are not labeled. So the question becomes how to utilize unlabeled data. I tried two approaches; pre-training and pseudo-training.

Recently, there are a lot of research on self-supervised learning to make use of large unlabeled data, especially contrastive learning in computer vision. I experimented with SWAV and SIMSIAM. I spent 2 weeks on these contrastive pretraining approach, but unfortunately it didn't boost the score.

On the other hand, pseudo-training worked. I trained 5fold model with labeled dataset, used them to predict unlabeled dataset, selected images that have max prob > 0.5, appended it to the original dataset, and trained model.


![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1796795%2F67cd710a790111a4324a39672d2de966%2F3%20(1).JPG?generation=1657688656901232&alt=media)


## Other points

### Extensive augmentations

Hard augmentation prevents the model from overfitting. I used albumentations library for augmentations.

```python
transforms = albu.Compose([
    albu.RandomResizedCrop(cfg.resolution, cfg.resolution, scale=(0.9, 1), p=1),
    albu.OneOf([
        albu.MotionBlur(blur_limit=(3, 5)),
        albu.MedianBlur(blur_limit=5),
        albu.GaussianBlur(blur_limit=(3, 5)),
        albu.GaussNoise(var_limit=(5.0, 30.0)),
    ], p=0.7),
    albu.OneOf([
        albu.OpticalDistortion(distort_limit=1.0),
        albu.GridDistortion(num_steps=5, distort_limit=1.),
        albu.ElasticTransform(alpha=3),
    ], p=0.7),
    albu.CLAHE(clip_limit=4.0, p=0.7),
    albu.IAAPiecewiseAffine(p=0.2),
    albu.IAASharpen(p=0.2),
    albu.RandomGamma(gamma_limit=(70, 130), p=0.3),
    albu.RandomBrightnessContrast(brightness_limit=0.2, contrast_limit=0.2, p=0.75),
    albu.OneOf([
        albu.ImageCompression(),
        albu.Downscale(scale_min=0.7, scale_max=0.95),
    ], p=0.2),
    albu.CoarseDropout(max_holes=8, max_height=int(cfg.resolution * 0.1),
                       max_width=int(cfg.resolution * 0.1), p=0.5),
    albu.ShiftScaleRotate(shift_limit=0.1, scale_limit=0.1, rotate_limit=15, border_mode=0, p=0.85),
    albu.Normalize(mean=0.482288, std=0.22085)
])
```

I didn't use HorizontalFlip since I thought the position of the catheter endpoint matters, and it didn't improve CV.

### Ensemble

When only training with original dataset, 5fold ensemble boosted the score quite much. However, when training with pseudo labeled dataset, 5fold ensemble didn't boost the score much. I suspect the reason is; 1. with additional data, the data 5fold models see overlaps more 2. soft pseudo labels, which has more implicit informations than hard labels, forces the models to converge to certain point thus models lose diversity.

Ensembling different model architectures also didn't help much in pseudo training stage.