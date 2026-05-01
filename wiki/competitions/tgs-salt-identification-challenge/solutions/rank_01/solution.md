# 1st Place Solution with Code

- **Author:** Yauhen Babakhin
- **Date:** 2018-10-22T11:57:10.593Z
- **Topic ID:** 69291
- **URL:** https://www.kaggle.com/competitions/tgs-salt-identification-challenge/discussion/69291

**GitHub links found:**
- https://github.com/liuchuanloong/kaggle-TGS-salt-identification
- https://github.com/arc144/Kaggle-TGS-Salt-Identification
- https://github.com/ybabakhin/kaggle_salt_bes_phalanx
- https://github.com/albu/albumentations
- https://github.com/qubvel/segmentation_models

---

### UPD V2: Paper with our solution approach is published at German Conference on Pattern Recognition (GCPR), 2019:
https://arxiv.org/abs/1904.04445

### UPD: We've made our code available on github:
https://github.com/ybabakhin/kaggle_salt_bes_phalanx

First of all, I'd like to congratulate and thank my teammate [phalanx][3] for his great contribution and effort!
Also, thanks to organizers for this competition and to [Heng][4] and [Peter][5] for their insightful forum posts.

It is my first problem in image segmentation, just 3 months ago I knew nothing about segmentation. So, this 1st place is a tremendous bonus for all the knowledge and experience we've gained. I guess, it's a good example for novices: if you work hard, you could achieve high results even with little background.

## Local Validation
We created 5 common folds stratified by depth. Score on local validation had pretty solid correlation with the LB.

## 1st Stage Training
Each of us developed single model based on training data:

---

### My model

*Input:* 101 -&gt; resize to 192 -&gt; pad to 224

*Encoder:* ResNeXt50 pretrained on ImageNet

*Decoder:* conv3x3 + BN, Upsampling, scSE

*Training overview:*

Optimizer: RMSprop. Batch size: 24

 1. Loss: BCE+Dice. Reduce LR on plateau starting from 0.0001
 3. Loss: Lovasz. Reduce LR on plateau starting from 0.00005 
 4. Loss: Lovasz. 4 snapshots with cosine annealing LR, 80 epochs each, LR starting from 0.0001

---

### [phalanx][3] model

It was ResNet34 (architecture is similar to resnet\_34\_pad\_128 described below) with input: 101 -&gt; resize to 202 -&gt; pad to 256

---

 - 5-fold ResNeXt50 had 0.864 Public LB (0.878 Private LB)
 - 5-fold ResNet34 had 0.863 (0.880 Private)
 - Their ensemble scored 0.867 (0.885 Private)

## 2nd Stage Training

Based on the ensemble from the 1st stage, we created a set of confident pseudolabels. The confidence was measured as percentage of confident pixel predictions (probability &lt; 0.2 or probability &gt; 0.8).

Then, again, we had 2 models:

 1. My ResNeXt50 was pretrained on confident pseudolabels; and 5 folds were trained on top of them. 0.871 (0.890 Private)
 2. [phalanx][3] added 1580 pseudolabels to each of 5 folds and trained the model from scratch. 0.861 (0.883 Private)
 3. Their ensemble scored 0.870 (0.891 Private)

## 3rd Stage Training

We took all the pseudolabels from the 2nd stage ensemble, and [phalanx][3] trained 2 models:

--- 

### resnet\_34\_pad\_128

*Input:* 101 -&gt; pad to 128

*Encoder:* ResNet34 + scSE (conv7x7 -&gt; conv3x3 and remove first max pooling)

*Center Block:* [Feature Pyramid Attention][1] (remove 7x7)

*Decoder:* conv3x3, transposed convolution, scSE + hyper columns

*Loss:* Lovasz

--- 

### resnet\_34\_resize\_128

*Input:* 101 -&gt; resize to 128

*Encoder:* ResNet34 + scSE (remove first max pooling)

*Center Block:* conv3x3, [Global Convolutional Network][2]

*Decoder:* [Global Attention Upsample][1] (implemented like senet -&gt; like scSE, conv3x3 -&gt; GCN) + deep supervision

*Loss:* BCE for classification and Lovasz for segmentation

--- 

*Training overview:*

Optimizer: SGD. Batch size: 32.

 1. Pretrain on pseudolabels for 150 epochs (50 epochs per cycle with cosine annealing, LR 0.01 -&gt; 0.001)
 2. Finetune on train data. 5 folds, 4 snapshots with cosine annealing LR, 50 epochs each, LR 0.01 -&gt; 0.001

--- 

 - resnet\_34\_pad\_128 had 0.874 (0.895 Private)
 - resnet\_34\_resize\_128 had 0.872 (0.892 Private)

## Final Model

Final model is a blend of ResNeXt50 from the 2nd stage and resnet\_34\_pad\_128 from the 3rd stage with horizontal flip TTA: 0.876 Public LB (0.896 Private LB).

## Augmentations

We were using pretty similar list of augmentations. My augmentations were based on the great [albumentations][6] library:

 - HorizontalFlip(p=0.5)
 - RandomBrightness(p=0.2, limit=0.2)
 - RandomContrast(p=0.1, limit=0.2)
 - ShiftScaleRotate(shift\_limit=0.1625, scale\_limit=0.6, rotate\_limit=0, p=0.7)

## Postprocessing
We developed postrpocessing based on jigsaw mosaics. Here is an idea:

1. Find all vertical and half-vertical (bottom half of the image is vertical) images in train data
2. All test images below them in mosaics get the same mask
3. Only one test image above them get the same mask, and only if its depth in mosaic &gt;= 3

Unfortunately, it gave huge boost on Public LB and no boost on Private:

0.876 -&gt; 0.884 on Public LB and 0.896 -&gt; 0.896 on Private LB

## GPU resources
 - I had only a single 1080
 - [phalanx][3] had a single 1080Ti and got another one only during the last week of competition

## Frameworks

 - I was using Keras. Special thanks to [qubvel][7] for his great [repo][8] with segmentation zoo in Keras
 - [phalanx][3] was using PyTorch

[1]: https://arxiv.org/abs/1805.10180
[2]: https://arxiv.org/abs/1703.02719
[3]: https://www.kaggle.com/phalanx
[4]: https://www.kaggle.com/hengck23
[5]: https://www.kaggle.com/pestipeti
[6]: https://github.com/albu/albumentations
[7]: https://www.kaggle.com/pavel92
[8]: https://github.com/qubvel/segmentation_models
  