# 28th Solution - KeyNetAffNetHardNet + AdaLAM

- **Author:** Fang
- **Date:** 2023-06-13T19:39:54.237Z
- **Topic ID:** 417001
- **URL:** https://www.kaggle.com/competitions/image-matching-challenge-2023/discussion/417001
---

**Overview:** 
 
We utilized a combination of KeyNet detector, AffNet, and HardNet descriptor for feature detection and matching in our approach.

The matching process consisted of two stages:

1. In the first stage, we employed AdaLAM to identify initial candidate matches. We found that AdaLAM performs exceptionally well in finding candidate matches compared to the smnn matcher.

2. Acknowledging that Structure-from-Motion (SfM) tends to favor long feature tracks spanning multiple images, we conducted a second round of local feature matching around each pair of candidate matches identified in Stage 1. Specifically, we searched for k=10 nearest neighbors around each candidate match pair and utilized AdaLAM to further expand the number of matches between the two images. This approach has enhanced the connections of feature tracks among overlapping images. Previously, we observed that although we could find suitable matches in image stereo pairs, these features could not be linked as image tracks, resulting in inferior SfM performance.

**Other Tricks:** 

1. Enable OriNet
2. Increase number of detected features to 8192
3. Resize the longer edge of image to 1600

**Not Work:** 

1. Grouping detected features in 2x2 pixel grids, which provided the best connection across all images and allowed us to establish tracks over multiple images even with minimal overlap. Unfortunately, the overall score was low. (not sure if we could improve the performance by relocating the grouped feature matches)
2. Clustering image features using DBSCAN and conducting matching within the bounding box defined around each cluster. Although this approach offered some improvements, the impact was limited.
3. Concatenating HardNet descriptors generated on images with different scales (Not fully tested)