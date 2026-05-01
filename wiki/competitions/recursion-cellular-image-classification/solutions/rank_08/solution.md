# 8th place solution summary

- **Author:** Dmitry Larko
- **Date:** 2019-09-27T18:51:02.583Z
- **Topic ID:** 110434
- **URL:** https://www.kaggle.com/competitions/recursion-cellular-image-classification/discussion/110434

**GitHub links found:**
- https://github.com/albu/albumentations
- https://github.com/BloodAxe/pytorch-toolbelt
- https://github.com/PavelOstyakov/predictions_balancing

---

Congrats to all on a great competition, and especially to top3. Please do share the NeurIPS content you present. 

Shout out to Catalyst team `Reproducible and fast DL &amp; RL` 
[Catalyst](https://catalyst-team.github.io/catalyst)
Huge thanks to Albumentations:
[Albumentations](https://github.com/albu/albumentations)
And kudos to pytorch-toolbelt, for TTA on GPU:
[PyTorch-toolbelt](https://github.com/BloodAxe/pytorch-toolbelt)

### Main points are … 
#### Preprocessing
- Concat 6 channels
- Controls from train and test added as additional classes
- Treat each sirna sit separately for loading
- Normalize images by experiment/plate/channel
- Augmentations from albumentation - filp, rotate, transpose, cutout holes, shiftscale rotate
- Apply mixup/cutout by batch (big help)
- 5-fold CV
- Built 256x256 and 512x512 based models

#### Modelling
- Denesent121 was workhorse, also used EfficientNet-B1, SE-Restnet101 and Densenet169
- Cosine LR policy and sawtooth policy worked pretty well, incl. Ralamb + Lookahead.
- Apex mixed precision helped speed up training
- Pseudo labels for test
- Label smoothing of ~ 0.1
- Continue training per individual experiment group (only worked without pseudo)

#### Post processing
- No arcface - simply average train LOGITs on experiment level, and get cosine similarity of test LOGITs to nearest sirna
- TTA -  flip, rotate, transpose
- Apply Plate Leak
- Prediction balancing from Doodle @Pavel https://github.com/PavelOstyakov/predictions_balancing