# 19th place solution with code

- **Author:** Rishabh Agrahari
- **Date:** 2019-11-16T09:31:34.880Z
- **Topic ID:** 117560
- **URL:** https://www.kaggle.com/competitions/3d-object-detection-for-autonomous-vehicles/discussion/117560

**GitHub links found:**
- https://github.com/traveller59/second.pytorch
- https://github.com/pyaf/second.pytorch

---

Hey guys,

First of all, I'd like to thank the organizers for this awesome challenge. This was not a typical computer vision competition that's for sure and I spent a good amount of time just to understand the problem and the data. I went through multiple papers related to 3d object detection. I chose to go with [SECOND](https://github.com/traveller59/second.pytorch):

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F761152%2Fadcfa4df972dfe71bde7404745460bb1%2Fpic-selected-191130-2044-46.png?generation=1575126996055584&amp;alt=media)

I tweaked the SECOND's original source code to get it working for lyft dataset. Added the evaluation metric of the competition for val set evaluation. Modified the default config files according to lyft object dimensions (`anchor_ranges`, `sizes` etc).  Splitted train/val based on scenes (80:20),  [configs/nuscenes/all.pp.lowa.config](https://github.com/pyaf/second.pytorch/blob/master/second/configs/nuscenes/all.pp.lowa.config) with VoxelNet and PillarFeatureNet worked best for me. 


check out my source code: https://github.com/pyaf/second.pytorch 