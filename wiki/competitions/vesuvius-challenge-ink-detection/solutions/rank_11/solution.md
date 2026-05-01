# 11th place solution

- **Author:** tk
- **Date:** 2023-06-15T03:37:22.580Z
- **Topic ID:** 417281
- **URL:** https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417281
---

Congrats to all the winners, and thanks to hosts for interesting competition!
I’m very happy to become kaggle competition GM.

# overview
- 2.5d + 1d pool encoder
- ensemble of 6 Unet models

# model architecture

- Grouping the images by threes.
    - z_len = img_num / 3
    - images (batch_size*z_len, 3, height, width) →2dcnn encoder →reshape to (batch_size, z_len, output_channel, height, width) →avg pooling(z_axis) → decoder
- decoder: Unet

| backbone | img_num |
| ---- | ---- |
se_resnext50_32x4d | 30
eca_nfnet_l1 | 30
tf_efficientnetv2_m | 30
convnext_small_in22ft1k (best) | 30
se_resnext101_32x4d | 21
convnext_base_in22ft1k | 21

# training

training pipeline is almost same to my public notebook.

https://www.kaggle.com/code/tanakar/2-5d-segmentaion-baseline-training

- img_size = 224
- stride = 112
- epoch = 30
- fp16
- 5fold
    - ink_id=2 is divided into 3 parts
- bce + dice loss
- exclude areas with a mask value of 0
- augmentation
    - almost same to my public training notebook
    - I added A.RandomRotate90 because rotating the image during inference improved public lb


# inference

- stride = 56
- ensemble
    - simple average
- threshold = 0.5
- exclude areas with img.sum() == 0

# not worked

- 3d encoder
- segformer
- other backbone
- mixup
- more slices

# inference code

https://www.kaggle.com/code/tanakar/2-5d-segmentaion-ensemble-final-stride-4