# Fish detection using a fully convolutional network

- **Author:** M. Oliya
- **Date:** 2017-04-06T14:03:13.087Z
- **Topic ID:** 31232
- **URL:** https://www.kaggle.com/competitions/the-nature-conservancy-fisheries-monitoring/discussion/31232

**GitHub links found:**
- https://github.com/olix20/Kaggle-fisheries-competition

---

Hi guys, 

Simple bounding box regression didn't give descent results so I used this vgg-based fully convnet to localize the fish. It helped improving my score by 0.1

Notebook: [https://github.com/olix20/Kaggle-fisheries-competition/blob/master/fish_detector_bbox.ipynb][1]

Steps: 

- Create a data set of fish and no-fish
- Load all bounding boxes and create a mask for every image
- Create a fully convolutional network (ie. VGG - dense layers + a few conv layers); traget values for the network are 22x40 masks
- Predict masks for test set
- Find the brightest contours on the mask, and take the biggest
- Crop a square around the center of the biggest contour


Inspired by this work: [http://rocknrollnerd.github.io/ml/2015/11/26/right-whales.html][2]


The next step is probably augmentatin although i find it a bit challenging to do it together with masks (specially for test augmentation). Pls let me know your comments. 


Thanks to Naive shuai for bounding boxes and to Jeremy Howard for his incredibly useful lectures on fasti.ai.


  [1]: https://github.com/olix20/Kaggle-fisheries-competition/blob/master/fish_detector_bbox.ipynb
  [2]: http://%20http://rocknrollnerd.github.io/ml/2015/11/26/right-whales.html