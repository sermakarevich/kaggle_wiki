# Image-level object detection approach with Yolo [LB 0.54]

- **Author:** Liam Nguyen
- **Date:** 2024-09-10T07:23:37.787Z
- **Topic ID:** 533240
- **URL:** https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/533240
---

Most of the public notebooks have approached this competition by building classification models on sequences of images and making study-level predictions directly. 

I'd like to propose a bottom up approach by building object detection models for each modality to predict bounding boxes for level and condition at the same time. For example, a neural_foraminal_narrowing model learns to predict 5 levels * 2 positions (left/right) * 3 conditions = 30 labels. Then, a simple aggregation method (taking the maximum within each "condition_level" ) is used to combine the results from images to obtain study-level predictions. 

Evaluation and Submission notebook: https://www.kaggle.com/code/namgalielei/lsdc-yolo-approach/notebook

Training notebooks:
SCS: https://www.kaggle.com/code/namgalielei/lsdc-train-yolo-scs/notebook
NFN: https://www.kaggle.com/code/namgalielei/lsdc-train-yolo-nfn
SS: https://www.kaggle.com/code/namgalielei/lsdc-train-yolo-ss 
