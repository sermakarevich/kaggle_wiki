# 3rd place solution [0.182 Private LB]

- **Author:** yukke42
- **Date:** 2019-11-14T08:46:06.817Z
- **Topic ID:** 117269
- **URL:** https://www.kaggle.com/competitions/3d-object-detection-for-autonomous-vehicles/discussion/117269

**GitHub links found:**
- https://github.com/lyft/nuscenes-devkit
- https://github.com/traveller59/second.pytorch
- https://github.com/ZFTurbo/Weighted-Boxes-Fusion

---

Thanks to organizers and Kaggle for this competition!

Congratulations to all winners!



Here is my solution:

### Dataset &amp; Pre-processing

- No external data and only point-cloud of this competition
- Animals and emergency vehicle classes were not used.
- The objects which have less than 5 points were ignored.
- The detection area was 100m x 75m for vehicle's classes (car, other_vehicle, truck and bus) and 100m x 50 for small object's classes (pedestrian, bicycle and motorcycle).
- Dataset was splitted bt StratifiedKFold using the number of objects for each class in a scenes.



### Model

My network was the combination of VoxelNet [1] and PointPillars [2], and the implementation was based on [traveller59's second.pytorch](https://github.com/traveller59/second.pytorch). The network utilized only FC and Conv2d, no Sparse Convolution or Deformable Convolution.

Base model's pipeline:

1. Point-cloud was splitted into voxels [0.25m x 0.25m x 0.75m]
2. The same network of PointPillars' Pillar Feature Net was applied to each voxel and output channel size = 16 worked best for me.
3. Voxel-representation features (C x D x H x W) were reshaped into pseudo-image features (C * D x H x W).
4. Almost the same network of RPN in VoxelNet was used for vehicle's classes and this was based on [this configuration file](https://github.com/traveller59/second.pytorch/blob/master/second/configs/nuscenes/all.pp.mhead.config). The first DeConv2d was replaced to Conv2d and other parameters were adjusted.  
   For other small object's classes, three Conv2d were applied to the cropped feature map from the reshaped feature map. The cropped featuere map corresponding to the detection area.
5. The prediction outputs were localization, classification and direction.



Optional models:

1. Pre-activation ResNet was used in RPN and this idea was from [3]
2.  RPN for small object's classes was changed. Conv2d x 1 (1st output) and Conv2d x 3 (2nd output) were applied to the cropped feature map then these outputs were concatenated. This was based on the original RPN in VoxelNet.



### Post-processing

- NMS was used to suppress the overlaps for each model.
- Three models were ensembled using Soft NMS. 
- No score threshold.



### Data Augmentation

- global translation (x, y, z)
- global scaling
- rotation around z-axis
- mixup-augmentation  
  Ground-truths were cropped and pasted to other samples (More explanation is in [4]). This augmentation raised the scores a lot for all classes. 



### No Improvement for me

- I extended Weighted-boxes-fusion ([ZFTurbo's solution on the Open Image competition last year](https://www.kaggle.com/c/google-ai-open-images-object-detection-track/discussion/64633#latest-590283) [5]) to apply 3D Bonding  Boxes to ensemble different models, but the score was lower than Soft NMS. It was better than NMS.
- I tried to use a semantic map image (original, filtered) to filter the predictions, but both positive and false predictions were dropped.
- Point-cloud-coloring using raw images or feature maps extracted from 2D detection model did not work as additional feature for Point-cloud in my architectures.



### Reference

1. VoxelNet: End-to-End Learning for Point Cloud Based 3D Object Detection [[arvix](https://arxiv.org/abs/1711.06396)]

2. PointPillars: Fast Encoders for Object Detection from Point Clouds [[arvix](https://arxiv.org/abs/1812.05784)]

3. End-to-End Multi-View Fusion for 3D Object Detection in LiDAR Point Clouds [[arvix](https://arxiv.org/abs/1910.06528)]

4. Fast Point R-CNN [[arvix](https://arxiv.org/abs/1908.02990)]

5. Weighted Boxes Fusion: ensembling boxes for object detection models [[arxiv](https://arxiv.org/abs/1910.13302)] [[github](https://github.com/ZFTurbo/Weighted-Boxes-Fusion)]
