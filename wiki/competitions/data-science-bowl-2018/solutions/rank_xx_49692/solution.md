# mask-rcnn in pytorch from scratch [LB 0.463]!

- **Author:** hengck23
- **Date:** 2018-02-14T11:01:11.927Z
- **Topic ID:** 49692
- **URL:** https://www.kaggle.com/competitions/data-science-bowl-2018/discussion/49692

**GitHub links found:**
- https://github.com/matterport/Mask_RCNN
- https://github.com/soeaver/Pytorch_Mask_RCNN
- https://github.com/longcw/RoIAlign.pytorch
- https://github.com/numpy/numpy

---

This thread serve as a reference for those who are writing mask-rcnn from stratch.

It is part of the work from : https://www.kaggle.com/c/data-science-bowl-2018/discussion/47686. (actually, it is [version.0b] Feb-20)

Please feel free to contribute (e.g. bug report/fix, experimental results, documentation, parameter tunning, etc)

I will update with more documentation when i am free later. LB 0.463 as for now, without pre or post processing.

Currently, this is the results you can get:

from left to right: 

  - image
  - high scoring proposals from rpn before mns
  - same high scoring proposals from rpn  after mns
  - high scoring detection from rcnn  after mns
  - instance  segmentation from  detection above
  - contour of instance  segmentation from  above


 ![enter image description here][1]

---
code download: 
https://drive.google.com/drive/folders/1EtBdlPK3BVahHBZtB103QQxNUdWaJ6di

latest version: 

  -  folder 20180306, see readme.pdf

  -  submission code and sample image/csv results are provided.

  -  sample model and training log (train parameters and loss at each iteration)

  [1]: https://kaggle2.blob.core.windows.net/forum-message-attachments/282662/8563/example_results.png