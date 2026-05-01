# 1st place solution

- **Author:** DungNB
- **Date:** 2021-08-10T00:47:01.287Z
- **Topic ID:** 263658
- **URL:** https://www.kaggle.com/competitions/siim-covid19-detection/discussion/263658

**GitHub links found:**
- https://github.com/tzutalin/labelImg
- https://github.com/dungnb1333/SIIM-COVID19-Detection

---

First of all, I would like to thank Kaggle, SIIM, FISABIO, RSNA for this great competition, as well has everyone here who has shared great discussions and notebooks. Congrats to all the winners!

**Solution summary:**
https://drive.google.com/file/d/1TaFsZKXfJVwVhognM3lNIxU7FpVCUltt/view?usp=sharing

**Cross-validation**: split trainset to 5 folds by patientid

**Multi-task classification + segmentation**
- Pretrain encoder with chexpert + chest14 dataset
- Train classification(normal/pneumonia) + segmentation(opacity boxes to mask) with rsna pneumonia dataset 
- Train classification(4 classes: negative, typical, indeterminate, atypical) + segmentation(boxes to mask) with siim covid dataset, load weight from rsna pneumonia checkpoint
- Predict siim-covid testset, train model with siim covid trainset + pseudo testset, load weight from previous checkpoint
- Augmentation: RandomResizedCrop, ShiftScaleRotate, HorizontalFlip, VerticalFlip, Blur, CLAHE, IAASharpen, IAAEmboss, RandomBrightnessContrast, Cutout
- Exponential moving average with decay 0.997 [increase LB by +0.001~0.002]
- Loss: aux loss = 0.6weighted bce + 0.4dice, weight of weighted bce: 0.2negative + 0.2typical + 0.3indeterminate + 0.3atypical to focus on 2 weak classes (indeterminate and atypical).
  [increases both CV and LB ~0.002]
- Optimizer: Adam with init_learning_rate 0.0001
- Scheduler: CosineAnnealingLR
- Test time augmentation: 8TTA (original image, center-crop 80%)->resize->(None, horizontal flip, vertical flip, horizontal+vertical flip), 8TTA increase both CV and public LB by +0.003~0.004. In final submission, I use lung detector model instead of center-crop 80%
- Final submission includes 4 models with diversity of encoders, decoders, input size: 
SeResnet152-Unet 512, EfficientnetB5-DeeplabV3+ 512, EfficientnetB6-Linknet 448, EfficientnetB7-Unet++ 512
Weighted ensembling: 0.3[eb5/deeplabv3] + 0.2[eb6/linknet] + 0.2[eb7/unet++] + 0.3[sr152/unet]

**Lung Detector-YoloV5**
I annotated the train data(6334 images) using https://github.com/tzutalin/labelImg tool and built a lung localizer with the bboxes. I noticed that increasing input image size improves the modeling performance and lung detector helps the model to reduce background noise.
Single fold lung detector increase LB by +0.003 compared with simple center-crop 80%

**Detection**
Ensemble of 4 models (Yolov5X6 input size 768 + EfficientDet D7 input size 768 + FasterRNN FPN resnet101 input size 1024 + FasterRNN FPN resnet200 input size 768) using weighted boxes fusion (IoU 0.6)
- Pretrain backbone of FasterRCNN FPN with chexpert + chest14
- Train models with rsna pneumonia boxes
- Train models with siim covid trainset, load weight from rsna checkpoint
- Predict siim covid testset + external dataset (padchest, pneumothorax + vin)
  Keep images that meet the conditions: negative prediction < 0.3 and maximum of (typical, indeterminate, atypical) predicion > 0.7.Then choose 2 boxes with the highest confidence as pseudo labels for each image.
- Train model with rsna pneumonia label + external pseudo label (siim covid testset + padchest, pneumothorax + vin)
- Train model with siim covid trainset, load weight from checkpoint of pseudo labeling stage
- Augmentation: Scale, RandomResizedCrop, Rotate(maximum 10 degrees), HorizontalFlip, VerticalFlip, Blur, CLAHE, IAASharpen, IAAEmboss, RandomBrightnessContrast, Cutout, Mosaic, Mixup
- Loss: FocalLoss
- Test time augmentation: 2TTA for EfficientDet (original + hflip), 3TTA for Yolov5(original, scale 0.83 + hflip, scale 0.67), 3TTA for FasterRCNN (original, hflip, vflip)

**Performance of models**
classification mAP@0.5 4 classes: negative, typical, indeterminate, atypical
|                     | SeR152-Unet | EB5-Deeplab | EB6-Linknet | EB7-Unet++  | Ensemble    |
| :----------- | :------------- | :------------- | :------------ | :------------ | :------------ |
| w/o / 8TTA | 0.575/0.584   | 0.583/0.592   | 0.580/0.587 | 0.589/0.595  | 0.595/0.598 |

detection opacity class 
|                           | YoloV5X6 768 | EffdetD7 768 | F-RCNN R200 768 | F-RCNN R101 1024 |
| :--------------- | :------------- | :------------- | :------------------- | :------------------- |
| mAP@0.5 TTA  | 0.580               | 0.594             | 0.592                       | 0.596                        |

Public LB/Private LB: 0.658/0.635

**What did not work**
- Multi-task classification + detection 
- Stack multi classification models using cnn or lgbm
- Mixup + cutmix for classification models 
- Bimcv + ricord dataset: most of the images in bimcv and ricord duplicate with siim covid trainset and testset. To avoid data-leak when training, I didn't use them.
- Increase the input size of classification model to 1024, the score of both CV and public LB is almost unchanged from 512

The complete code used in this competition has been uploaded to the following github: 
https://github.com/dungnb1333/SIIM-COVID19-Detection

Inference notebook: https://www.kaggle.com/nguyenbadung/siim-covid19-2021?scriptVersionId=69474844

DEMO Notebook to visualize the output of models:
https://github.com/dungnb1333/SIIM-COVID19-Detection/blob/main/src/demo_notebook/demo.ipynb
