# [1st place] Solution Overview & Code

- **Author:** Ian Pan
- **Date:** 2018-11-03T12:44:48.530Z
- **Topic ID:** 70421
- **URL:** https://www.kaggle.com/competitions/rsna-pneumonia-detection-challenge/discussion/70421

**GitHub links found:**
- https://github.com/ahrnbom/ensemble-objdet
- https://github.com/fizyr/keras-retinanet
- https://github.com/msracver/Deformable-ConvNets
- https://github.com/msracver/Relation-Networks-for-Object-Detection

---

We are very excited to have been awarded 1st place in this competition. This was our first foray into the world of object detection. I'm Ian, currently a 3rd-year medical student at Brown University, Providence, RI, USA. My teammate Alexandre is a radiologist practicing in Lanaudière, Québec, Canada. We are happy to represent the medical community in this competition. Huge congratulations to Dmytro for becoming Grandmaster. His top score during the public LB really motivated us to make successive improvements to our model. Truly an honor to be in the same ranks as him for this challenge. Congratulations to all of the other top 10 winners as well. 

# tl;dr 
- We did NOT retrain when stage 1 test labels were released
- We used a classification-detection pipeline 
- 10-fold CV ensemble for classification, combination of 5 10-fold CV ensembles for detection (50 models) 
- For detection, we used:
1. RetinaNet: https://github.com/fizyr/keras-retinanet
2. Deformable R-FCN: https://github.com/msracver/Deformable-ConvNets
3. Deformable Relation Networks: https://github.com/msracver/Relation-Networks-for-Object-Detection
- Boxes were ensembled using: https://github.com/ahrnbom/ensemble-objdet
- *We resized the lengths and widths of our final predictions by 87.5%*
- Code available here: https://www.github.com/i-pan/kaggle-rsna18
- We found that a 6-model ensemble with 1 InceptionResNetV2 for classification and 5 Deformable Relation Networks achieved 0.253 on stage 2 private LB

# Classification 
We used Keras 2.2 for classification. Our classification model was composed of the following individual models [format: modelArchitecture (numClasses) (imgSize)]. Models were trained on either 2 classes (opacity vs. not) or 3 classes (opacity vs. not normal/no opacity vs. normal). Each model was trained on a different fold.
- InceptionResNetV2 (2) (256), InceptionResNetV2 (2) (320) 
- InceptionResNetV2 (3) (256), InceptionResNetV2 (3) (320) 
- Xception (2) (384), Xception (2) (448) 
- Xception (3) (384), Xception (3) (448) 
- DenseNet169 (2) (512), DenseNet169 (3) (512)
First, we trained ImageNet pre-trained networks on the NIH ChestX-ray14 dataset using 15 classes (14 findings + abnormal vs. normal). Then we fine-tuned those weights on the pneumonia dataset. This improved results from training using ImageNet weights only by about 1% locally. We were getting about 0.88-0.90 AUC across our folds. 

Models were trained with 50% probability of being color-inverted, 50% of being flipped, and 50% of being augmented with some other augmentation (e.g. contrast enhancement, crop, rotation). We used 15x TTA per model for our final predictions and averaged the 150 predictions for our final classification score. When the stage 1 test labels were released, our classification ensemble had an AUC of 0.93. 

As many other competitors noticed, the distribution of the training (single-read) data and test (triple-read) data were quite different. We think that thoracic fellowship-trained radiologists from the STR and the increased number of readers contributed to increased sensitivity or higher clinical suspicion of opacities that led to the increase in prevalence. We tuned our threshold based on the stage 1 public LB results.

# Detection
Please see the tl;dr for the repos we used for detection. We used a combination of 5 10-fold CV ensembles for detection. We computed the metric provided by Yicheng Chen (https://www.kaggle.com/chenyc15/mean-average-precision-metric) for both positive images only and all images to inform our model selection. Unfortunately we did a poor job of keeping track of how well our experiments did on stage 1 public LB, and the results are no longer visible. 

## Detection Ensemble 1
Each fold was trained on a different resolution (224-512 by increments of 32). *Positive images only.* We found that lower resolutions did not lower performance locally and actually increased performance (0.005-0.008) on public LB, so we stuck with it. It also allowed us to spam models in our ensemble due to lower training/inference overhead. The first detection ensemble was a 10-fold CV ensemble of deformable R-FCN. We mainly used default parameters, except we unfroze the non-BN layers that are frozen in the default configs. These models use a ResNet101 ImageNet pre-trained backbone. We also changed the max number of detections per image to 5 but kept a threshold of 0.001. Only data augmentation used was flip. These models trained very quickly (~2 hours) depending on the image resolution. 

## Detection Ensemble 2
Basically the same as #1, except we used deformable relation networks (https://arxiv.org/abs/1711.11575). Honestly, I don't really know how these work, and I stumbled upon them late into the competition. Since it was basically the same as the deformable R-FCN repo, it was easy to train these models and they performed very well. We tried the version where you attempt to learn the NMS thresholds to use, but that performed very poorly. 

## Detection Ensemble 3
Exactly the same as #2, except we used the default config (i.e. kept the backbone layers frozen). Keeping the backbone layers frozen had a slight decrease in performance, but we threw in this ensemble to decrease model correlation with the other ensembles, and it had a slight improvement in our stage 1 public LB score. 

## Detection Ensemble 4
This is a RetinaNet ensemble, also 10-fold CV, but trained only at 384 x 384 resolution because we had issues with changing anchor sizes. I believe a recent update allows you to specify a config.ini file where these changes can be made. This was probably our favorite ensemble. We trained on *concatenated* images where each negative image was randomly concatenated with a positive image from the same fold on the left or right (so final image sizes were 384 x 768). We trained for 8000 steps/epoch, batch size 1, for 8 epochs dividing learning rate by 10 after epoch 4 and 6. Validation was performed after each epoch. We selected the model with the best mAP metric over the 8 epochs. Using the `--random-transform` argument didn't really help/hurt but seemed to make training more unstable so we didn't use it (without specifying this, only data augmentation is flip). Half of the 10-fold CV ensemble was trained using ResNet101 backbone, the other half with ResNet152. ResNet101 was clearly better than ResNet50, but ResNet152 was the same as ResNet101. 

Training on concatenated images allowed RetinaNet to better balance precision and recall. You can achieve the same results by picking the right proportion of positives/negatives as well, but this seemed more "clean" to us. Inference was performed on single images. We looked at the AUC of these models using the max box score as class prediction and it was on par with our classification networks. The mAP on positive images only went down, but the mAP on all images went up, so this trade-off was beneficial to include in our ensemble. If we wanted to use a single model, it would be this one as it does not need a classifier to achieve good performance. Interestingly, training on concatenated images did not work well for detection ensembles 1-3. This may be because they are 2-stage detectors, but we didn't have time to look at this more closely. 

## Detection Ensemble 5
Same as #4, except trained on *positive images only.* 

# Ensemble

## Detection Ensemble 1+2+3
For detection ensembles 1-3, we applied 6x TTA (original, flipped, 80%/120% for both original and flipped). For each of the 30 models, we combined the TTA predictions using (https://github.com/ahrnbom/ensemble-objdet) with IoU threshold 0.4. Box score predictions were then adjusted by multiplying by the fraction of TTAs that contained that box (i.e. if 5/6 TTAs predicted a box with average score 0.5, it was multiplied by 5/6). This code expects *center coordinates* when computing the IoU overlap between boxes in the `getCoords` function. We didn't realize this until late in the competition (we were using top left), and when we changed this to take in top left coordinates, there was a drop in performance of about 0.01 in public LB. If anyone can help us figure out why, we haven't solved this yet. 

Now we have 30 models worth of predictions, so we combined those again with IoU threshold 0.4. No weighting was used. Box score predictions were then adjusted by multiplying by the fraction of models that contained that box (i.e. if 24/30 models predicted a box with average score 0.5, it was multiplied by 0.8 and the score was adjusted to 0.4). 

To incorporate the classification network, we multiplied the ensemble-averaged box score predictions by the classification score for that image. We eliminated boxes with an adjusted score of &lt;0.225. 

## Detection Ensemble 4+5
We applied 10x TTA (resolutions 320, 352, 384, 416, 448 for both original/flipped), performing the same kind of ensembling as above, including score adjustment based on fraction of TTAs predicting that box. Top 10 (or fewer) detections per TTA were selected. However we did not combine the predictions across 20 models in both ensembles at this stage. Instead, we used a classification score threshold of 0.2 and box score threshold of 0.3 for detection ensemble 4. The multiplication method we used above did not work well for RetinaNet. Though we said detection ensemble 4 didn't necessarily need a paired classifier, it did improve the stage 1 public LB score by ~0.003 so we used it since it was readily available. For detection ensemble 5, we used a classification score threshold of 0.325 and box score threshold of 0.35. 

After applying these thresholds, we combined boxes from ensembles 4 and 5 using the same code and IoU threshold 0.4. In this case, detection ensemble 4 was given 1.2 weight versus 0.8 for ensemble 5. This was because ensemble 4 performed slightly better (~0.004) than ensemble 5. Then we adjusted the score using the same strategy as above (in this case, if a box was only present in one model, score was divided in half). 

For tuning these thresholds, we aimed for a prevalence of about 35-37% and experimented with what worked best on stage 1 public LB. We didn't have any real local validation because we realized early on that LB score would be the best indicator of model performance on the final test data. 

# Final Ensemble
We are now left with 2 ensembles. We combined them using equal weight and IoU threshold as described above, using the same adjustment strategy. Final box threshold used was 0.15.

# Post-processing 
We realized that the triple-read boxes were smaller than the single-read boxes. This makes sense because in the annotation process described here (https://www.kaggle.com/c/rsna-pneumonia-detection-challenge/discussion/64723) the *intersection* of boxes was used as opposed to the average. We tried to mimic this intersection process by taking the average of multiple intersections of boxes across models. This gave ~10-15% (!) improvement on stage 1 public LB. As an alternative to this, we simply resized the boxes by multiplying length/width by a fraction. We found 87.5% for each was a good reduction and worked a bit better than doing the intersection. It was also much easier to implement. We discovered this early on, and didn't submit anything without resizing after that. Early on in the competition we had an improvement from 0.181-&gt;0.209 with resizing. Towards the end, I wanted to see the effect of resizing again and it was an improvement of 0.218-&gt;0.252, which is huge. For our final stage 1 submission, resize improved our score from 0.222-&gt;0.260. It seemed like other people were seeing better success with higher resolution models, so we wonder if the resizing was more complementary with lower resolution models. Maybe if we didn't resize, higher resolution models would perform better.

# Statistics for final submission

    Stage 1: 
    NUM POSITIVES: 351 
    % POSITIVES: 0.351 
    NUM BOXES: 582 
    AVG # BOXES PER CASE: 1.65811965812 
    BOX SIZE [MEDIAN]: 60084.5 
    BOX SIZE [MEAN]: 66052.2405498 
    BOX SIZE [MIN]: 16065 
    BOX SIZE [MAX]: 151580
    
    Stage 2: 
    NUM POSITIVES: 1106 
    % POSITIVES: 0.368666666667 
    NUM BOXES: 1830 
    AVG # BOXES PER CASE: 1.65461121157 
    BOX SIZE [MEDIAN]: 60877.5
    BOX SIZE [MEAN]: 66454.8060109 
    BOX SIZE [MIN]: 13431 
    BOX SIZE [MAX]: 192648

# Miscellaneous thoughts
Basically we had a good model that we turned into a "great" model by resizing the output. It will be interesting to see if other top teams achieved their score by improving more upon classification versus box precision and how their scores would be affected by resize if they did not apply any post-processing to their predictions. We went overboard with ensembles and probably could have achieved the same performance with &lt;20 models, but it became so easy to train them that we just included a bunch. We could have experimented with more hyperparameters in our detection models as well. I really dislike hyperparameter tuning (never really developed a good strategy for it) and often try and compensate by ensembling different models together. 

# Things that didn't work 
- We tried training another classifier on out-of-fold bounding box predictions produced by our detection models to classify into IoU &gt;0.4 and &lt;0.4
- NMS of overlapping bounding boxes in our final submission: a number of images in our final submission for both stage 1 and stage 2 LBs had overlapping boxes (usually a smaller one contained in a larger one). Suppressing these actually reduced our score. 
- We tried various experiments that treated AP/PA images differently (e.g. different thresholds, different resizes), but in the end it was easier and better to be view-agnostic
- Getting all bounding box predictions from all TTAs and models and combining them at once. This didn't work as well as the stepwise approach we described above. This may have something to do with non-standardized prediction scores (though we tried standardizing and it didn't help much). 
- SoftNMS -- this makes sense because you would not expect overlapping objects in this challenge as opposed to others like COCO. 
- For RetinaNet: other backbones. Only the ResNet backbones worked well for us. 
- For RetinaNet: pre-training detector heads. It was a lot easier to use ImageNet pre-trained backbones and then just start training the whole network from the beginning.
- For RetinaNet: pre-training the backbone on the pneumonia dataset. No improvement. 
