# 7th place solution w/ code [Catalyst, Albumentations]

- **Author:** Eugene Khvedchenya
- **Date:** 2019-09-08T19:10:08.777Z
- **Topic ID:** 108058
- **URL:** https://www.kaggle.com/competitions/aptos2019-blindness-detection/discussion/108058

**GitHub links found:**
- https://github.com/BloodAxe/pytorch-toolbelt
- https://github.com/BloodAxe/Kaggle-2019-Blindness-Detection
- https://github.com/albu/albumentations
- https://github.com/catalyst-team/catalyst

---

I joined this competition on a purpose to secure a solo gold medal, which is required to obtain a GM badge. Solving Kaggle challenges alone is hard, and I'm grateful for all who writes post-morten solutions. It's cool to learn other's approaches and realize we all came to more or less similar solutions. Here's my 5 cents on this competition:

Code is available here: https://github.com/BloodAxe/Kaggle-2019-Blindness-Detection

**TLDR**
0. SeResNext50, SeResNext101, InceptionV4
1. Pre-train models on data from 2015, validate on this competition's data and Idrid (test)
2. Train on this competition's data, Idrid (train) and Messidor
3. Pseudo-label test dataset, Messidor 2, previous competition's data
4. Fine-tune models
5. Predict with horizontal flip TTA

## Preprocessing

I've tried different preprorcessing methods, including Ben's and some in-house ones based on Clahe, dropping red channel and sperical image unwarping. *All of them failed to outperform using images as-is*. My explanation to this is the fact, that models we all used here are way more complex (in a number of parameters) and have much bigger capacity and generalization power, so preprocessing has vanishing impact.

My preprocessing pipeline therefore was very simple:

- Crop image to get rid of black regions outside of eye's boundary
- Pad image if needed to square size
- Resize to 512x512 pixels (All models were trained in this resolution)

## Models

I had an impression, that simple average pooling will not be enough to detect decease cases like "Have hemorrhages in all 4 quadrants". So I experimented with more advanced designs of heads:

- Global weighted average pooling
- Concatenation of average and max pooling
- Coord-Conv + FPN and max-pooling from each FPN layer
- Coord-Conv + LSTM pooling 

Most heads performed equally or worse than global average pooling (GAP), so I used GAP in my final models ensemble.

## Task formulation

Started as classification problem, then switched to classical regression problem and later end up with ordinal-like problem. Unlike some authors suggested to use encoded target vectors, my approach was a bit different - my final linear layer predicted tensor of 4 elements with sigmoid activation followed by summation. By formulating problem like this I was able to use MSE loss and still have predictions bounded at [0;4]. To me, this problem formulation worked best.

## Loss functions

For classification, I experimented with soft-CE (label smoothing) (which was better that plain CE), focal + kappa (which was better than soft-CE)
For regression I started with MSE, then switched to WingLoss.
For ordinal regression I used Huber loss (aka smooth L1 loss) but at the end used Cauchy loss.

## Training

To increase batch size I used mixed-precision training in fp16 using Apex and 3x1080Ti. 

To prevent over-fitting my models and my augmentation pipeline was quite heavy one. Thanks to [Albumentations](https://github.com/albu/albumentations) package, it was extremely easy to combine and use them in my training loop:

```
    return A.Compose([
        A.OneOf([
            A.ShiftScaleRotate(shift_limit=0.05, scale_limit=0.1,
                               rotate_limit=15,
                               border_mode=cv2.BORDER_CONSTANT, value=0),
            A.OpticalDistortion(distort_limit=0.11, shift_limit=0.15,
                                border_mode=cv2.BORDER_CONSTANT,
                                value=0),
            A.NoOp()
        ]),
        ZeroTopAndBottom(p=0.3),
        A.RandomSizedCrop(min_max_height=(int(image_size[0] * 0.75), image_size[0]),
                          height=image_size[0],
                          width=image_size[1], p=0.3),
        A.OneOf([
            A.RandomBrightnessContrast(brightness_limit=0.5,
                                       contrast_limit=0.4),
            IndependentRandomBrightnessContrast(brightness_limit=0.25,
                                                contrast_limit=0.24),
            A.RandomGamma(gamma_limit=(50, 150)),
            A.NoOp()
        ]),
        A.OneOf([
            FancyPCA(alpha_std=4),
            A.RGBShift(r_shift_limit=20, b_shift_limit=15, g_shift_limit=15),
            A.HueSaturationValue(hue_shift_limit=5,
                                 sat_shift_limit=5),
            A.NoOp()
        ]),
        A.OneOf([
            ChannelIndependentCLAHE(p=0.5),
            A.CLAHE(),
            A.NoOp()
        ]),
        A.HorizontalFlip(p=0.5),
        A.VerticalFlip(p=0.5)
    ])
```

For the training, I've used to PyTorch framework and [Catalyst](https://github.com/catalyst-team/catalyst) DL framework. With just a bit of extra code for adding Kappa metrics.
It may looks like a promotion of these libraries and, in fact, is it, since I contribute to both ;) No, really. I strongly recommend you to try it out. There are many alternatives to fast.ai )

## What didn't work

- I had really high hopes for Unsupervised Data Augmentation (https://arxiv.org/abs/1904.12848). I even extended their approach for regression problem. For me it didn't work in terms for LB score. However it may be a good contribution to Catalyst.
- Decease augmentation. I tried to artificially generate aneurysms, cotton wools and hemorrhages and change diagnosis for augmented image. This didn't work at all. Probably my fakes were too obvious.
- Mixup / MixMatch. Not worked at all
- EfficientNet. Wasted couple of days on training it from scratch, but without success.
- Heavy models (Senet154, Resnext152, Densenet201). Even with 50% dropout, L2 regularization 1e-3 these monsters were over-fitting badly.
- Stacking. None of KNN, LogisticRegression, Trees didn't work for me at all. Simple averaging of regression scores worked best.

## What did work

- Pre-training on 2015 data
- Heavy augmentations
- Pseudo-labeling AND fine-tuning of head ONLY.
- RAdam. This becomes by default optimized.

## Summary

Final ensemble was average of predictions of 4 models: SeResNext50, SeResNext101, InceptionV4 + InceptionV4 (finetune on pseudolabeled data) 
After revealing private LB, I realized I had submission with optimized thresholds scored at Top 4. Am I disappointed? No. At the time of choosing final submissions I did not consider it as being too risky.

Am I satisfied with a results? Yes.
Can I do better? Yes.

So see you in the next competitions.



