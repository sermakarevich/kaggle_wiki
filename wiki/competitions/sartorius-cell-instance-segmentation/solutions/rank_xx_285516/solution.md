# [placeholder] my approach and results

- **Author:** hengck23
- **Date:** 2021-11-05T03:08:16.960Z
- **Topic ID:** 285516
- **URL:** https://www.kaggle.com/competitions/sartorius-cell-instance-segmentation/discussion/285516

**GitHub links found:**
- https://github.com/YukangWang/TextField
- https://github.com/MouseLand/cellpose
- https://github.com/ruotianluo/adaptis.pytorch
- https://github.com/kornia/kornia
- https://github.com/JunMa11/SegWithDistMap
- https://github.com/sartorius-research/LIVECell
- https://github.com/constantinpape/torch-em
- https://github.com/juglab/EmbedSeg
- https://github.com/yijingru/ObjGuided-Instance-Segmentation

---

this post will document my approach and results for the competition submission.
i will update as I work along.

summary of approach:
step 1:
- use unet,etc method to translate input image to pixel per label segmentation (e.g. background, cell, cell boundary, cell center)

step 2:
- input per label segmentation (and maybe also original image) into instance segmentation model like mask-rcnn.

i suspect with the additional pixel label, anchor-free/box-free instance segmentation model may also work

to get high lb score, it is important that
- the center detection rate mask be high in step.1
- if we can do without the use of original image in step.2, we can have effective transfer learning. I am also thinking of using GAN to generate more train samples
- it may be possible to combine step.1 and step2 in single end-to-end model
- to find the upper limit of the approach or as a proof of concept, one can feed in ground truth of step1 into mask rcnn/anchor free model, etc  and train that model first.
- a simple way to do self-supervised learning:
  - from an image, create an augmented version, e.g. flip or scale or rotate
  - the pixel label from unet in step.1 should be consistent. hence you can use consistency loss or contrastive loss