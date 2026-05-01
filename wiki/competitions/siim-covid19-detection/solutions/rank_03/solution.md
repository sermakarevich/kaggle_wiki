# 3rd place solution

- **Author:** YujiAriyasu
- **Date:** 2021-08-10T00:29:21.500Z
- **Topic ID:** 263654
- **URL:** https://www.kaggle.com/competitions/siim-covid19-detection/discussion/263654

**GitHub links found:**
- https://github.com/qubvel/segmentation_models.pytorch
- https://github.com/rwightman/efficientdet-pytorch
- https://github.com/open-mmlab/mmdetection
- https://github.com/SwinTransformer/Swin-Transformer-Object-Detection
- https://github.com/yujiariyasu/siim_covid19_detection

---

First of all, I would like to thank you for organizing this very interesting competition.
Also, I can't thank IanPan enough. After we teamed up, our score improved very quickly, as if by magic. I have learned a lot from him through this competition.

The following is my part.

---

### study level:
・Swin Transformer 
In my environment, Swin Transformer was the best. cait was not bad, but aux loss did not work well with cait, so I chose Swin Transformer.
I left the resolution at 384. I tried 768, but it was slightly worse. I also did some cropping, so 384 seemed to be sufficient.

##### 1st stage:
・Pre training was done with chexpert data.
This is Ian's idea. The data is quite different from ImageNet. we can get a good initial set of weights by pre training.
In addition, further pre-training with the RSNA 2018 competition data before training with chexpert resulted in a slight improvement in CV over using chexpert only.
I used crop, which I will write about later, and did not use aux loss.

##### 2nd stage:
・5classes
I included 'none' in the class.
・Cropping with detection and segmentation
By using the predictions of the detection for cropping, I was able to apply the wisdom of the detection model to the classification model, and I also used the lung Segmentator trained by VinBigData datasets. I crop the image only in the area where the detection box (conf > 0.3) or segmentation mask exists.
If the box is used as-is, for example, a pleural effusion may result in an image that is difficult to distinguish, The box has been padded with 100 pixels.
・mixup
Mixup brought about a small improvement. In the end, for my part, I used two different models, one with Mixup and one without.
At the stage of not using aux loss, resize mix was the best, but in the end, mixup was better.
・aux loss
I used binary_cross_entropy_with_logits.
In one of the two models, I set the negative image loss to zero.
・No pseudo label
I tried everything, but the results were slightly worse.
・The average of the 5fold model for the four classes of mAP was 0.397.

### image level
・YOLOV5
I used l6&l.
##### opacity:
・Pre training was done with RSNA 2018 data.
The same reason as for study level.
・mixup: 0.5
There was a slight improvement.
・Use none predictions
For each image, I found the following improved the score the most
dection_conf = dection_conf * (1-image none prediction)**0.4

##### none:
I used predictions of classification models and detection models like this.
none_pred = cl_none_pred*0.7 + (1 - image_conf_max)*0.3

---

The following is a message from Ian.

---
I would like to thank Yuji for agreeing to team with me. I reached out later in the competition when he was already doing really well without me. I learned a lot from him, and this competition reminded me how fun and enlightening it is to team up on Kaggle. 

### Classification

For classification, I trained a 5-class classifier: 4 study labels + none at image-level (vs. opacity). We only trained on 1 image/study. Since the vast majority of studies only had a single unique image, this was not really an issue. 

First, I pretrained the classifier on the 3 classes from the RSNA 2018 Pneumonia Detection Challenge. Then, I fine-tuned from these weights on this competition's data. This significantly increased performance. 

I trained a hybrid classification-segmentation model. One architecture used EfficientNet-B6 and DeepLabV3+ while the other used Swin Transformer and FPN. These were trained using the awesome Segmentation Models PyTorch library (https://github.com/qubvel/segmentation_models.pytorch). 

The models were trained using AdamW optimizer, 512x512 images, and data augmentation with contrast/brightness adjustment, random noise, and scale/shift/rotate using albumentations. 

I used BCE loss for both classification (even though you could use cross-entropy, I found BCE worked better for the metric) and segmentation, weighted 1:1. The segmentation part of the model only had 1 class for opacity. The segmentation label was generated using the bounding box labels. I turned the bounding box into an ellipse and used that as the training label. 

I also used mixup, which showed significant improvements. 5-fold ensemble of the EfficientNet-B6/DeepLabV3+ and Swin/FPN models (10 models total) gave 0.408 LB for study-label classification. 

### Detection 

I trained detection models using the awesome EfficientDet library (https://github.com/rwightman/efficientdet-pytorch) and MMDetection (https://github.com/open-mmlab/mmdetection). 

I also pretrained these models on the RSNA 2018 dataset (images with opacity only) using the bounding box labels. This significantly increased performance for detection as well. I trained 5-fold EfficientDet-D7X on 512x512 images (positives only). I also trained 5-fold EfficientDet-D6 on 640x640 images (positives only). 

To add diversity to the ensemble, I trained models in MMDetection as well. I used Swin Transformer with RepPoints, borrowing the code from https://github.com/SwinTransformer/Swin-Transformer-Object-Detection to use Swin Transformer as a backbone for object detection. These models were trained using multi-scale training (512x512 to 768x768) and during inference 3x multi-scale TTA was used. 

I contributed 15 detection models (EffDet-D7X, EffDet-D6, Swin-RepPoints) for the ensemble. 

### What Didn't Work For Me
- Training classifier with detection as auxiliary loss instead of augmentation
- Mixup during detection
- Training a multiclass detector (using study labels, instead of just training on single-class opacity)
- In my experiments, pseudolabeling did not improve CV
- Training a multiclass segmentation model and using that to help refine study-label predictions
- Incorporating bounding box predictions into input for classification models

---

The following is the part of the ensemble.

### study level 
In the end, we used a simple averaging.
I tried Nelder-Mead, ridge regression using predictions from detection models, etc., but all of them did not work because they had overfiit.
By averaging the predictions of my two models with those of Ian's two models, we made significant improvements in both CV/LB. Since we both developed our models using each other's pipelines, there was a lot of diversity in the models, and by mixing our predictions at the end, the final predictions were more robust.
Our final study level LB was about 0.413.

### image level
I mixed my yolov5 with Ian's effdet and mmdet Swin Transformer models in wbf. I saw a big improvement. I used the same weights for all the models as I did not see any improvement with different weights. Also, iou threshold 0.6 was the best.

###code
train: https://github.com/yujiariyasu/siim_covid19_detection
inference: https://www.kaggle.com/yujiariyasu/fork-of-siim-covid-19-full-pipeline-v2
 
I would like to thank all the participants for their hard work in this competition!