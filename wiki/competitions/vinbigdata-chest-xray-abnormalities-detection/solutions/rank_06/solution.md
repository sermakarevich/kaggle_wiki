# 6th place solution

- **Author:** Guanshuo Xu
- **Date:** 2021-03-31T16:13:49.123Z
- **Topic ID:** 229770
- **URL:** https://www.kaggle.com/competitions/vinbigdata-chest-xray-abnormalities-detection/discussion/229770

**GitHub links found:**
- https://github.com/ZFTurbo/Weighted-Boxes-Fusion

---

**Preprocessing**
1) I annotated part of the NIH data and trained a lung localizer for more efficient usage of gpu memory. The drawback is that diseases outside lung area is guaranteed missing.
2) I treated each image-annotation pair as independent data. So both the training and validation data were tripled.

**Modeling**
Similar to the majority, I used object detection for disease localization, and binary classifiers for predicting "no finding" as well as removing false positive bboxes on healthy images.

For detection, I trained efficientdet-d5 on positive images and validated on the full validation set including healthy images. The scores were 5 fold average CV: 0.36, public LB: 0.191, private LB: 0.219. I used WBF (https://github.com/ZFTurbo/Weighted-Boxes-Fusion) for ensembling. The image input size was 1152x1152.

For binary classifier training, I added an additional multi-label head which gave slightly better performance. The CV was about 0.994 AUC with a blend of efficientnet-b7 and resnet200d. The image input size was 640x640.

To fuse the detection and classification models, I first multiplied the confidence scores of every bbox by Prob(unhealthy)^0.2, then I added [14, Prob(healthy), 0, 0, 1, 1] to all the predictions. With the classifiers, CV improved to 0.47, public improved to 0.266, private improved to 0.297.

**What didn't work**
1) Yolov5 with default parameters performed much worse than efficientdet. Due to the time limit, I gave up yolov5 easily. I should have spent more time on it. 
2) I tried different kinds of pseudo-labeling on most of the external data but nothing worked.
