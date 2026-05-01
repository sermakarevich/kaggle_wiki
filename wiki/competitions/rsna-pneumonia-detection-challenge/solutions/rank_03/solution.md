# 3rd place solution

- **Author:** Phillip Cheng
- **Date:** 2018-11-06T04:29:04.103Z
- **Topic ID:** 70632
- **URL:** https://www.kaggle.com/competitions/rsna-pneumonia-detection-challenge/discussion/70632

**GitHub links found:**
- https://github.com/fizyr/keras-retinanet
- https://github.com/pmcheng/rsna-pneumonia

---

Hello!  This is an overview of my solution to the pneumonia detection challenge.  I'm an abdominal radiologist at the Keck School of Medicine of USC in Los Angeles, CA, USA.  Although I have played with convolutional neural networks for medical image classification, this is my first experience with object detection.  It is also my first experience with machine learning competitions.      

## Summary ##

My models used [keras-retinanet](https://github.com/fizyr/keras-retinanet) by Hans Gaiser and collaborators, based on the [focal loss paper by Lin et al](https://arxiv.org/abs/1708.02002).  This is a single-stage convolutional neural network detection architecture, which was appealing to me for training simplicity.  I optimized two RetinaNet models using Keras, with resnet-50 and resnet-101 backbones that were pretrained on ImageNet images.   I used non-maximum suppression to eliminate any overlapping bounding boxes from each network.  I then took weighted averages of overlapping bounding boxes from both trained neural networks.  I also applied a global fixed percentage size reduction to all final bounding boxes, which appeared to significantly improve Stage 1 test scores.

Code is posted on [Github](https://github.com/pmcheng/rsna-pneumonia).  Note that the two model .h5 files used in my solution are under the Releases tab of the repository, because these files are too large to be included within the repo.

## Feature selection (or lack thereof) ##

I did not perform manual image feature selection or engineering.  I briefly played with using the DICOM view projection (AP vs PA), specifically assigning different score thresholds based on the view, but this did not improve my results.  

I did not make use of the “No Lung Opacity / Not Normal” labels in the training set.
  
I did not use any external training data for this competition.

## Training ##
I decided early on that high image resolution was not necessary for pneumonia bounding box prediction.  I used the training images at a 224 x 224 resolution, which made training much more efficient on my hardware.  I used sklearn’s [stratified K fold function](http://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedKFold.html) to divide the 25684 training images into a large training set (24399 images, 95%) and a small validation set (1285 images, 5%) .  I had originally used a much larger validation set but later found that I had significantly better training results when I shifted more images into training.  Images were augmented with rotation, translation, scaling, and horizontal flipping (shearing and vertical flipping were turned off).  I also added random constants to the images, an idea I found from a [post by @ZFTurbo](https://www.kaggle.com/c/google-ai-open-images-object-detection-track/discussion/64633) regarding RetinaNet in a previous competition.   


The default training parameters were modified to match the focal loss paper (i.e., SGD with learning rate = 0.01, momentum =0.9, decay = 0.0001, nesterov = True), due to anecdotal reports about more generalizable models produced by SGD with momentum compared to Adam.  I used resnet-50 and resnet-101 backbones for the final models.  I did experiment with resnet-152, but the training took longer and the results were slightly worse.

I trained for 25 epochs with 2500 steps per epoch and batch size of 8, saving the model snapshot after each epoch.  After each epoch I calculated bounding boxes on the validation set; I changed the score threshold in the filter_detections layer from keras-retinanet to 0.01 (from 0.05) so that I could evaluate lower score thresholds.  At each epoch I calculated the score threshold providing the maximum Youden index on the validation set (sensitivity + specificity – 1).  More specifically, I calculated sensitivity and specificity with respect to images, not bounding boxes, with the idea that from a scoring standpoint, it was important for the system to classify whether an image as a whole was positive or negative for pneumonia.  I also calculated the RSNA metric as implemented in [Yicheng Chen's excellent kernel](https://www.kaggle.com/chenyc15/mean-average-precision-metric).  I found that snapshots that performed best on the leaderboard were ones with the highest Youden index, with the score threshold lowered to give a sensitivity close to 90%.  I suspect that the benefit of lowered score thresholds was due to higher prevalence of pneumonia in the test set relative to the training set. 

I aggressively used non-maximum suppression to eliminate any overlapping bounding boxes from each network’s output for a given image.  My idea was that physician annotators would most likely specify nonoverlapping ground truth bounding boxes.  Even though Tensorflow has an NMS function, I found it more useful and instructive to modify [code posted by Adrian Rosebrock on his blog](https://www.pyimagesearch.com/2015/02/16/faster-non-maximum-suppression-python).

I then took weighted averages of overlapping bounding boxes from both trained neural networks, using the scores for the boxes from each network as the weights; I experimented with box unions and intersections, which did not work nearly as well.  For bounding boxes that did not overlap between the two neural networks, I used a separate higher threshold value to decide whether the solitary box should be retained.  I also applied a global fixed percentage size reduction to all final bounding boxes, which significantly improved Stage 1 test scores.

I did not train with Stage 1 test data for Stage 2, because I didn’t know this was an option (I did not upload automated training code).  However, even if I had been aware of this option, I doubt that I would have retrained in Stage 2.  I had used the Stage 1 test set scores extensively for validation, and was already worried about overfitting the Stage 1 test set. 
 
## Interesting findings ##
I think my single most important observation was that the bounding boxes from my models were systematically too large.  I found that by reducing all bounding boxes by a fixed percentage (17% in each dimension), I improved my Stage 1 leaderboard score substantially.  I had actually first observed this when I had a larger validation set and I manually reviewed the predicted bounding boxes superimposed on the internal validation set images, and saw that they were generally too large.  Shrinking the bounding boxes improved both my internal validation set score and my Stage 1 leaderboard score.  This led me to believe that perhaps the L1 loss used by RetinaNet may not be optimal for the mean average precision metric used in this competition. Alternatively, the image rotations for augmentation may have led to a slight increase in bounding box size for training, though I think this effect is small, as I limited the maximum possible rotation to about 0.05 radians.

Interestingly, however, when I switched to the smaller validation set, shrinking the bounding boxes actually reduced my internal validation set score, but still improved my Stage 1 leaderboard score.  It was then that I carefully read [Dr. Anouk Stein’s post](https://www.kaggle.com/c/rsna-pneumonia-detection-challenge/discussion/64723) describing the annotation method for test set cases; these cases were multiread and “the intersection was used if there was at least a 50% overlap by one of the boxes”.  This would suggest that bounding boxes of the test set images could quite easily be systematically smaller in the test set compared to the training set.  On the assumption that Stage 2 test set bounding boxes would have statistical properties similar to the Stage 1 test set bounding boxes, I decided to treat the Stage 1 leaderboard scores as more accurate validation set scores than my own internal validation set scores.
  
At the end the only parameters I was tuning were the score thresholds for each model, the score threshold for solitary unmatched bounding boxes, and the bounding box shrinkage factor.

Combining two RetinaNet models in an ensemble gave a mild boost to my Stage 1 leaderboard score.  My best trained resnet-101 model by itself (with the usual postprocessing steps including non-maximum suppression and bounding box shrinkage) gave a Stage 1 leaderboard score of 0.232.   The ensemble had a Stage 1 leaderboard score of 0.238.  I think the ensemble improved specificity by eliminating most bounding boxes proposed by only 1 of the 2 networks, and this may have helped in Stage 2.  

My stage 2 test set score (0.239) was practically identical to my Stage 1 test set score (0.238).


## Concluding thoughts ##

The competition was an exciting and educational experience.  I thank the RSNA/STR organizers for all their hard work organizing and annotating the data sets for competition; large medical image data sets of sufficient size and quality for this purpose are rare.  Thanks also to Kaggle and its staff for their support of this competition.  

Given the close spacing between the scores of many of the top teams (and the virtual tie between 3rd and 4th place), I'm sure a different final test set would have produced different rankings, though Ian/Alex and Dmytro clearly set themselves apart at the top.  I was surprised and lucky to finish so high in the rankings.  I know that I have a lot to learn about object detection based on the varied and interesting forum posts; my solution is fairly minimalist by comparison.  My congratulations and respect to all the participants!    