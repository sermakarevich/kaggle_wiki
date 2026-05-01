# [10th place solution] YOLOv5 + VFNet + FasterRCNN

- **Author:** Kiet Chu
- **Date:** 2021-03-31T03:00:08.340Z
- **Topic ID:** 229629
- **URL:** https://www.kaggle.com/competitions/vinbigdata-chest-xray-abnormalities-detection/discussion/229629

**GitHub links found:**
- https://github.com/ZFTurbo/Weighted-Boxes-Fusion
- https://github.com/kc3222/Kaggle

---

Hello! Congratulations to all the winners. I am very excited to be in top 10 as this was my first competition on Kaggle. Thanks to @awsaf49 @corochann @dschettler8845 @sreevishnudamodaran @quillio and @gauravsingh1 for their amazing public notebooks. Thanks to Vingroup Big Data Institute and Kaggle for organizing this competition.

**TLDR**
- I used weighted boxes fusion (WBF) by @zfturbo to preprocess the input.
- I used an ensemble of 5 Yolov5 models, 1 FasterRCNN model and 6 VFNet models.
- I used WBF to ensemble the outputs.
- Source code: https://github.com/kc3222/Kaggle/tree/main/VinBigDataChestXRayAbnormalitiesDetection

**Models**
- 5 Yolov5 models trained on 768x768 images (5 folds) based on:
https://www.kaggle.com/awsaf49/vinbigdata-cxr-ad-yolov5-14-class-train
- 1 FasterRCNN model trained based on:
https://www.kaggle.com/corochann/vinbigdata-detectron2-train
- 6 VFNetmodels trained (5 folds + 1 random split) based on:
https://www.kaggle.com/gauravsingh1/mmdet-pytorch-framework-training-fasterrcnn-base
- I tried to train some classification models but none of them provides a better score than the classification by @awsaf49 so I decided to stick with their classification.

**Preprocess**
- I applied WBF with iou=0.5 to the base bounding boxes.

**Training Methods**
- For yolov5, I trained the base models with hyp.scratch.yaml for 50 epochs and finetune them with hyp.finetune.yaml for another 50 epochs (both of these hyperparameter settings are default in yolov5).
- For Faster RCNN, I trained the model based on the mentioned public notebook.
- For VFNet, I trained each model for 15 epochs with horizontal flip, random brightness contrast and slight rotation augmentations.

**Postprocess Strategy**
- The ensemble technique I used is WBF with skip_box_threshold=0.3. The threshold is chosen based on the best public scores.
- The weight of each model is the mAP50 score on respective validation set of each model.
- Based on the input bounding boxes, 5 classes (Aortic enlargement, Atelectasis, Cardiomegaly, Consolidation and Pneumothorax) have less than 1.5 bounding boxes per image on average and other classes have about 2 bounding boxes per image on average. Therefore, I decided to ensemble bounding boxes of the mentioned classes with iou = 0.4 (to reduce the number of boxes) and bounding boxes of other classes with iou = 0.5.
- The classification predictions are used on all VFNet models, Faster RCNN model and two Yolov5 models. Three yolov5 models are unfiltered as some classifications are wrong and yolov5 models produce relative small amount of bounding boxes even if the image is normal.

**Side note**
- All submissions that I used to get my public scores are an ensemble of 5 Yolov5 models, 1 FasterRCNN model and 1 VFNet model. Most of them also get high private scores (0.3-0.304). I didn't choose any of them because I thought that they would generalize worse than an ensemble of more models. I think that finding the balance between the number of models and the number of bounding boxes would result in a better score.