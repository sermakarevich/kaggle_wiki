# #70: Based on Skin Segmentation

- **Author:** Hesham Eraqi
- **Date:** 2016-08-28T14:23:48.317Z
- **Topic ID:** 23139
- **URL:** https://www.kaggle.com/competitions/state-farm-distracted-driver-detection/discussion/23139
---

Hello everyone, my system is not within the top 10, but 70th is not very bad. Especially that I classify each image independently (No semi-supervised learning).
So, I wanted to share my system details maybe they are useful to you :-)
Any questions are welcomed.

![enter image description here][1]
**References:**
1 - Rajen Bhatt, Abhinav Dhall, 'Skin Segmentation Dataset', UCI Machine Learning Repository.
2 - X. Zhu, D. Ramanan. "Face detection, pose estimation and landmark localization in the wild" Computer Vision and Pattern Recognition (CVPR) Providence, Rhode Island, June 2012.
3 - Simonyan, Karen, and Andrew Zisserman. "Very deep convolutional networks for large-scale image recognition." arXiv preprint arXiv:1409.1556 (2014).

**Notes:**

 - Face detection for such problem is hard, the well-known Haar Cascades surely fail.
 - The example in the image above is easy, but normally driver face is seen from side.
 - I've tried lots of strategies for upper body Human Pose Estimation (Calvin) and scene/driver segmentation (this and this) but didn't achieve good results.
 - I used data augmentation. Because the training data size is not large.

  [1]: https://s14.postimg.io/ama3i7q5t/image.png