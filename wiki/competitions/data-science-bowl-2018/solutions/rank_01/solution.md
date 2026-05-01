# [ods.ai] topcoders, 1st place solution

- **Author:** Selim Seferbekov
- **Date:** 2018-04-17T08:33:46.713Z
- **Topic ID:** 54741
- **URL:** https://www.kaggle.com/competitions/data-science-bowl-2018/discussion/54741

**GitHub links found:**
- https://github.com/selimsef/dsb2018_topcoders

---

**Main contributions**
------------------

 - targets - we predict touching borders along with the masks to solve
   the problem as instance segmentation
 - loss function - that combines crossentropy and soft dice loss in such
   a way that pixel imbalance doesn't affect the results
 - very deep encoder-decoder architectures that also achieve
   state-of-the-art results in other binary segmentation problems
   (SpaceNet, Inria and others)
 - tricky postprocessing that combines watershed, morphological features
   and second-level model with Gradient Boosted Trees
 - task specific data augmentations

 
Combined these tricks allowed to achieve 1st place on public LB even with a single model.


**U-Net vs Mask-RCNN?**
-----------------------

We had experience in segmentation challenges before (Carvana, Urban 3D, Spacenet, Konica Minolta) where we actually competed against each other and therefore the choice was clear - **UNet on steroids**. 


**Target masks**
-----------------

First we tried the simplest approach and added watershed line for binary masks(i.e. modified GT masks to always have gaps between nuclei). 
This approach gave us around ~500 on Public LB. Clearly this is not enough to win. 

Then we added second channel with contours, where width of contours depended on the nucleus size. 
These masks + simple watershed postprocessing  gave us ~525, not a breakthrough but a hint to the right direction.

Looking at the mistakes it was clear that networks easily predict contours in non ambiguous places and fail miserably in places where we actually need contours to separate the nuclei. Hence we decided to predict only the borders between the cells.  This easily gave us 550+ on the LB with a single network results + watershed postprocessing. 

Still if we have a full mask in one channel and a border in another, sometimes the seeds for watershed are not good enough. A better approach is to change nuclei masks and make pixels empty on the borders. This also allows to use softmax as the target activation instead of sigmoid. This better separates nuclei but actually decreases MaP because of high thresholds for IoU. We solved this issue with additional networks trained on full masks and combined the results in the postprocessing step.

**Final approach for targets:**

 - 2 channels masks for networks with sigmoid activation i.e. (mask - border, border)  or 3  channels masks for networks with softmax activation i.e. (mask - border, border , 1 - mask - border)

 - 2 channels full masks i.e. (mask, border)

For c43e356beedae15fec60ae3f8b06ea8e9036081951deb7e44f481b15b3acfc37 it looks like this
![Prediction][1]

Final result after post processing:
![Final result][2]



**Augmentations**
-----------------

As there were just some hundreds of training images, we needed to come up with specific augmentations to prevent our models from overfitting and make them more or less generalizable.
We used a lot of heavy augmentations (maybe too heavy)

 - Clahe, Sharpen, Emboss
 - Gaussian Noise
 - Color to Gray
 - Inverting - we should not have used it, some images were not
   predicted correctly on stage2  because of this augmentation
 - Remapping grayscale images to random color images
 - Blur, Median Blur, Motion Blur
 - contrast and brightness
 - random scale, rotates and flips
 - Heavy geometric transformations: Elastic Transform, Perspective
   Transform, Piecewise Affine  transforms, pincushion distortion
 - Random HSV
 - Channel  shuffle - I guess this one was very important due to the
   nature of the data
 - Nucleus copying on images. That created a lot of overlapping nuclei.
   It seemed to  help networks to learn better borders for overlapping
   nuclei.

**Network architectures**
-------------------------

We used UNet like encoder-decoder architectures with encoders pretrained on ImageNet.

Surprisingly, simple encoders like VGG16 did not work in this competition at all. They failed on the hard cases when the tissue looked like nucleus but it was not, especially on color images like  59b35151d4a7a5ffdd7ab7f171b142db8cfe40beeee67277fac6adca4d042c4

After these experiments we decided that ***we have to go deeper***!!!
As a result - top performing encoders in this competition were : DPN-92, Resnet-152, InceptionResnetV2, Resnet101. 

**2nd Level model / Postprocessing**
------------------------------------

LightGBM models trained on predicted nucleus candidates. Each base candidate selected with lowest threshold for separation and tried to be separated with few higher thresholds and erosion. Used few basic morphological features about candidate like solidity, circularity, convexity, area, neighbors median area, count, etc.. Target for prediction - iou with ground truth (0 if iou &lt; 0.5). 

Then best separation threshold selected for each candidate according to predicted iou. Candidates with small predicted iou just removed (iou &lt; 0.3 and iou &lt; 0.2 for 2 submissions - it was hard to find this threshold using OOF prediction, because there is small overfit to image types even with such hard augmentation).

**Additional data:**
--------------------

We added some images from janowczyk, nucleisegmentationbenchmark, isbi2009, BBBC020, TNBC datasets. Some of them decreased our score on Public LB, making less confident predictions on color images. Unfortunately we did not have time to find the culprits and left it as is. 

**Ensembling**
--------------

We used a simple approach for ensembling where we just averaged our masks before postprocessing

**Training**
------------

 - Random Crops: 256x256

 - Batch Size: 16

 - optimizer: Adam

 - learning rate: initial 1e-4 with decay (we had different LR policies,  but mostly small LR no more than 1e-4)

 - preprocessing: same as on ImageNet depending on network

**Loss function**
-----------------

 For networks with sigmoid activation and 2 channel masks we used   combination of  binary_crossentropy with soft_dice per channel.  For networks with softmax activation and 3 channel masks we used combination of categorical_crossentropy with soft_dice per channel (soft dice was applied only to mask and border channels).

**Test Time Augmentations (TTA)**
-----------------------------

Standard Flips/Rotations(0,90,180,270). 

  [1]: https://www.dropbox.com/s/4igam47pqg0i82q/c43e356beedae15fec60ae3f8b06ea8e9036081951deb7e44f481b15b3acfc37_predict.png?dl=1
  [2]: https://www.dropbox.com/s/isbils3jtelj297/c43e356beedae15fec60ae3f8b06ea8e9036081951deb7e44f481b15b3acfc37.png?dl=1

**GitHub repo**
-----------------------------
 https://github.com/selimsef/dsb2018_topcoders/