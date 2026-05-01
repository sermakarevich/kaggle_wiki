# 32nd place solution

- **Author:** yu4u
- **Date:** 2022-10-28T00:13:21.560Z
- **Topic ID:** 362593
- **URL:** https://www.kaggle.com/competitions/rsna-2022-cervical-spine-fracture-detection/discussion/362593
---

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F745525%2Fcf946877ffa2055047fade8fb8a8808f%2Frsna2022.png?generation=1666915657071769&alt=media)

Congrats to all prize and medal winners!
I enjoyed this competition because there are a great variety of options for solving this task. I could not try all of them of course, but for example:

- classifier vs. object detection approach
- 3D model vs. 2.5D model
- simultaneously detect vertebrae and fracture vs. first detect vertebrae and then classify them (or detect bboxes)
- train segmentation mask to extract cervical vertebrae vs. use raw voxel (slices)
- calculate overall probability from C1-C7 probabilities vs. train a dedicated model for overall fracture prediction

My brief summary of solution is:

- pipeline
  - use segmentation model to extract cervical vertebrae
  - crop C1-C7 regions as voxels
  - predict fracture probability for each cervical vertebra (C1-C7) with classification model
  - use the sum of C1-C7 fracture probabilities as a overall fracture probability (with clipping)
- segmentation model
  - MONAI 3D UNet
  - surprisingly works well with a small amount of training data
- classification model
  - 2.5D CNN (EfficientNetV2-L) + Transformer encoder
  - use different positional embedding for each cervical vertebra (C1-C7)

Does not work for me

- 3D CNN classifier
  - I prefer 3D CNN approach to 2.5D approach ;(
  - same as UW-Madison GI Tract Image Segmentation competition (3D CNN works but 2.5D was better)
- simultaneously predict C1-C7 probabilities with attention (without segmentation)
- dedicated overall model


I look forward to seeing the other teams' solutions!
