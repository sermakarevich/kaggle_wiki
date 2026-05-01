# (part of) 5th place solution

- **Author:** 4ui_iurz1
- **Date:** 2020-01-22T03:43:16.263Z
- **Topic ID:** 127065
- **URL:** https://www.kaggle.com/competitions/pku-autonomous-driving/discussion/127065

**GitHub links found:**
- https://github.com/4uiiurz1/kaggle-pku-autonomous-driving
- https://github.com/xingyizhou/CenterNet
- https://github.com/Cadene/pretrained-models.pytorch

---

Congrats to all the competitors!
Thanks the whole team @erniechiew @css919 for the great collaboration!

For the other part, please see https://www.kaggle.com/c/pku-autonomous-driving/discussion/127145.

code:
https://github.com/4uiiurz1/kaggle-pku-autonomous-driving

My approach is based on [CenterNet](https://github.com/xingyizhou/CenterNet).

### Heads
- heatmap[1]
- xy offset[2]
- z (depth)[1]
- pose[6]: cos(yaw), sin(yaw) cos(pitch), sin(pitch), cos(roll), sin(roll)
- wh[2]: It's not used for prediction, but PublicLB was improved by learning this as an auxiliary task.

Heatmap's loss is Focal Loss, and the others are L1Loss. The weight of wh loss is 0.05. Mask regions of mask images are ignored when calculating loss.

### Network Architecture
- [ResNet18 (pretrained ImageNet)](https://github.com/Cadene/pretrained-models.pytorch) + FPN (channels: 256-&gt;128-&gt;64)
- [DLA34 (pretrained KITTI 3DOP)](https://github.com/xingyizhou/CenterNet/blob/master/readme/MODEL_ZOO.md) + FPN (channels: 256-&gt;256-&gt;256)
- Input size: 2560 x 2048 (2560 x 1024)
- Output size: 640 x 512 (640 x 256)

Increasing the input size is very effective, mAP was improved dramatically.
I tried deeper networks (ResNet34, 50) but not worked.

### Augmentation
- HFlip (p=0.5): Flip images horizontally and `yaw *= -1, roll *= -1`.
- RandomShift (p=0.5, limit=0.1): Shift images and positions (x, y).
- RandomScale (p=0.5, limit=0.1): Scale images and positions (x, y, z).
- RandomHueSaturationValue (p=0.5, hue_limit=20)
- RandomBrightness (p=0.5, limit=0.2)
- RandomContrast (p=0.5, limit=0.2)

### Training
- Optimizer: RAdam
- LR scheduler: CosineAnnealingLR (lr=1e-3 -&gt; 1e-5)
- 50epochs
- 5-folds cv
- Batch size: 4

### Post Processing
- Remove mask regions from predictions by multiplying heatmap by masks.
- NMS (distance threshold: 0.1): I'm not sure how effective this is...
- Find duplicate images with imagehash and ensemble them. PublicLB was slighly improved.
- Score threshold: 0.3 (for val mAP: 0.1)

### Ensemble
Ensemble each fold models and two models (ResNet18, DLA34) by averaging the raw output maps.

### Score Summary
| model          | val mAP (tito's script) | PublicLB   | PrivateLB |
|----------------|:-----------------------:|:----------:|:----------|
| ResNet18 + FPN | 0.257224305900695       | 0.118      | 0.109     |
| DLA34 + FPN    | 0.2681900383192367      | 0.118      | 0.112     |
| Ensemble       | 0.27363538075234406     | 0.121      | 0.115     |

### What Didn't Work
- Pseudo labeling
- TTA (hflip)
- Weight Standardization
- Group Normalization
- Deformable Convolution V2
- Quaternion + L1Loss
- Very large input size (3360 x 2688)
- Eigen's depth prediction method used in CenterNet paper (`z = 1 / sigmoid(output) − 1`)
