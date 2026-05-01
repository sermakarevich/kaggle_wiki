# 2nd Place Solution Summary (Private: 0.202 / Public: 0.205)

- **Author:** Kyle Lee
- **Date:** 2019-12-24T04:26:04.363Z
- **Topic ID:** 123004
- **URL:** https://www.kaggle.com/competitions/3d-object-detection-for-autonomous-vehicles/discussion/123004

**GitHub links found:**
- https://github.com/traveller59/second.pytorch
- https://github.com/zhixinwang/frustum-convnet
- https://github.com/lyft/nuscenes-devkit

---

Before I describe&nbsp;my solution (which I will only summarize verbally), I'd like to thank the organizers and hosts for this interesting, well-organized competition which came with a rich, multi-data dataset that provided multiple solution avenues.&nbsp; And of course, I'd also like to thank the competitors for contributing to this competition and congratulations to all the winners and medal holders too.

Also, apologies for not having written this sooner since I got caught up with multiple commitments after the competition - but better late than never.&nbsp; &nbsp;Particularly, my solution takes a slightly different approach wherein I actually did end up using 2D images effectively (compared to the other approaches which use only LIDAR), so it may be of interest.  

# Methods
These are my primary methods:

**Method 1.**&nbsp; As with most of high scoring solutions which have been shared one method I used is based on Voxelnet with PointPillars (https://github.com/traveller59/second.pytorch).&nbsp; I started with this since it seemed to have the most fastest path to getting a first cut solution - NuScenes format, multi-class, similar classes, etc..&nbsp; In particular I re-used the multi-head version of the config (all.mhead.pp.config), and simply remapped existing NuScenes classes to Lyft classes (with the exception of some new classes which I just did a closest match, e.g. other_vehicle to trailer).&nbsp; Here I found that the following parameters made the most difference

- `point_cloud_range` - [-100, -100, -5, 100, 100, 3]
- `voxel_size` - in the final implementation I used an ensemble of models ranging from 0.1x0.1 to 0.25x0.25, with the best performing single model at 0.2x0.2.&nbsp;&nbsp;
- `feature_map` - this has to be changed to match `voxel_size` above
- `max_number_of_voxels` - I found that this was best set to as large as possible, e.g. &gt; 200k (depending on the amount of GPU memory available).

Other than flip augmentations I did not find any additional advantage in additional augmentations, nor did I spend any time varying architecture parameters.&nbsp; I left the single model NMS parameters at the default and did not tune the thresholds, even though the downstream ensemble used rotated soft-NMS.

In terms of external data, I did start my first model by training on the NuScenes dataset from scratch, which helped to (1) validate that the repository results were acceptable on NuScenes scoring (on average yes, but per class scores varied somewhat from what was reported) (2) accelerate subsequent training cycles as a pretrained model for Lyft dataset.&nbsp; &nbsp;Post-competition analysis showed that using the NuScenes dataset as an initial pretrained model might not have been necessary, but it was still helpful for me to validate the integrity of the repository.

My best model had a private/public of 0.170/0.173 using a voxel size of 0.2x0.2.&nbsp; Including test time augmentation for this model.&nbsp; &nbsp;With test time augmentation (described below) this contributed to a private/public of 0.185/0.188.&nbsp;&nbsp;

For the final ensemble I used a combination of 8 models of varying voxel sizes (and a few of them either used full data rather than train/val and one of them at some additional augs e.g. scaling).&nbsp; This LIDAR only ensemble gave a private/public of 0.188/0.191, which is not that much better from the best model TTA.

**Method 2.**&nbsp; Additionally, I used a 2D-&gt;3D approach that leveraged Frustum ConvNet (https://github.com/zhixinwang/frustum-convnet) by using 2D boxes/proposals from conventional object detectors.&nbsp; Since this repository worked on KITTI format, this required a few corrections on the KITTI converter:

1. The rotation had to be pi instead of pi/2 (this was corrected by the Kaggle community)
2. Ego pose differences between LIDAR and cameras had to be taken into account (see PR:&nbsp;https://github.com/lyft/nuscenes-devkit/pull/75)

For the object detectors I used Detectron 2 and Tensorflow Object Detection API and trained the labels after converting from KITTI to COCO format.&nbsp; Pretrained models used from these object detectors include&nbsp;Faster-RCNN with X101-FPN for Detectron 2 and Faster-RCNN with Inception ResNet V2 (Atrous) for TF object detection API. 

I also wrote a de-converter from KITTI back to the Lyft submission format, and ignore overlapping boxes across camera views since they would be rectified by the ensemble process (which is rotated soft-NMS) described later.

For the Frustum-ConvNet training process, I maintained 3 classes as per the original repository (instead of expanding this to all classes in a single training cycle, to minimize risk of modifications).&nbsp; I then mapped bicycle and motorcycle classes to 'Cyclist', pedestrian and animal classes to 'Pedestrian', and all other vehicle classes to 'Car', but modified their average sizes whenever the class was used.&nbsp; This required training each class mostly independently.

Surprisingly, this approach by itself gave around private/public of 0.169/0.171 (ensemble of the 2 models from the frameworks x 2 checkpoints), which was pretty respectable - more importantly, combining this with approach (using SECOND) gave a final private/public of 0.202/0.205, which was would not have been achievable just using LIDAR alone since my LIDAR ensemble had already saturated.&nbsp;&nbsp;

Further investigation showed that the best model for Frustum-ConvNet when compared to the SECOND approach has an improvement on pedestrian and bicycle classes, as shown below.&nbsp; Additionally, my guess is that this approach was able to detect some missed false negatives from the LIDAR approach for most of the classes which even though the overall score was lower.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F495818%2F6bb7a3583aee98d1efe199da3c8fb2e6%2F3d_vs_2d.png?generation=1577161276113708&amp;alt=media)

# Ensembles

1. I used test time augmentation for the SECOND/LIDAR approach, which effectively is just orig, x flip, y flip, and x-y flip - preprocessing the point cloud by these flips, and then postprocessing the detected object boxes by the inverse.&nbsp; I did not apply TTA for the Frustum-ConvNet approach.

2. I employed the same rotated soft-NMS for all ensembles, which include combining TTA predictions&nbsp;+ merging all LIDAR models and all Frustum-ConvNet models.&nbsp; In other words this acted as somewhat of a "late fusion" approach to both 3D and 2D-&gt;3D (via Frustum-ConvNet) models.&nbsp; A little bit of validation checking showed that using Gaussian function at a sigma of 0.85 gave the best validation score, so I stuck to this throughout the competition.&nbsp; I did not have success with 3D (i.e. including height intersection) but only IOU considering the rotated bounding boxes of the objects (it scored worse), and only considered soft-NMS within the same class.

# What Didn't Work

I would be very interested if anyone enabled the following to work properly.&nbsp; It is also food for thought:

1. Using high resolution maps to improve LIDAR/SECOND training - I had the idea of augmenting the point clouds with non road vs road points, but wasn't confident of this approach.&nbsp; I also tried weighing predicted objects directly using the map information to down-weigh non-road objects for certain classes, but I only got extremely marginal improvement.

2. Using samples which were adjacent in time - I tried weighing predictions across pre and post adjacent frame samples for both non-road and road objects, and boost the predictions of objects which were seen across multiple adjacent frames.&nbsp; This did not help.&nbsp; Perhaps a tracking approach would have improved scores here.

3. Animals - the 2D (Frustum-ConvNet) approach actually detected some animals (dogs) correctly, but the IOU evaluation was too sensitive for this to work well, so my score was 0 for both local and LB.

4. PointRCNN - a last minute attempt to use this did not work well and I only got about slightly better than half the score for the car class (if I remember ~0.15 instead of 0.3+ for cars).