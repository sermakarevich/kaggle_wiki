# 2nd place solution

- **Author:** Dmytro Poplavskiy
- **Date:** 2018-11-03T14:30:24.087Z
- **Topic ID:** 70427
- **URL:** https://www.kaggle.com/competitions/rsna-pneumonia-detection-challenge/discussion/70427

**GitHub links found:**
- https://github.com/yhenon/pytorch-retinanet

---

My solution is based on the modified retinanet based model. Single model, ensembled outputs of 4 folds.

I decided to use retinanet as it's much simpler comparing to Faster-RCNN like models or SSD while having comparable results, this allows much easier experiments and debugging/tuning of model. 

Credits to pytorch-retinanet implementation my solution is based on: https://github.com/yhenon/pytorch-retinanet

I scaled the original images to 512x512 resolution, with 256 resolution I have seen results degradation and using the full resolution was not as practical with heavier base models.

Modifications I have done to the original pytorch-retinanet implementation:

* tested different base models, se-resnext101 worked the best, se-resnext50 slightly worse

* added an extra output for smaller anchors (level 2 pyramid layer) to handle smaller boxes

* added  another classification output predicting the class of the whole image ('No Lung Opacity / Not Normal', 'Normal', 'Lung Opacity'). I have not used the output but even making the model to predict other related function improved the result.

* I found the original pytorch-retinanet implementation ignored images with no boxes, I changed it to calculate loss on them as well.

* As classification outputs overfits much faster comparing to anchors position/size regression outputs, I added dropout to anchor and the whole image class outputs. In addition to extra regularisation, it helped to achieve the optimal classification and regression results around the same epoch.

Augmentation used:
Mild rotations (up to 6 deg), shift, scale, shear and h_flip, for some images random level of blur and noise and gamma changes. I limited the amount of brightness/gamma augmentations as it was hard for me to verify if it does not invalidate labels. To reduce impact of rotation to bounding box sizes, instead of rotating the corners I rotated two points at each edge, at 1/3 and 2/3 edge length from corner, 8 points in total and calculated the new bounding box as min/max of rotated points.

![Rotation box augmentation][1]

I used 4 folds, stratified split by class.

For submission, I ensembled models trained on each fold and a few checkpoints around CV loss minimum. I have averaged model outputs before applying any thresholds and NMS stages.

As everyone else noticed, one of challenges of this competition was different distribution of train and test datasets, most likely due to different labeling methodology. Multiple radiologists have labeled each image with intersection used for similar labels. I'd expect this would lead to more boxes predicted, but of smaller size especially in complex cases.
I tried to roughly simulate this process, using outputs from different folds. Instead of using the mean output of anchor sizes, I used value at 20 percentile and reduced it even more proportionally to difference between 80 and 20 percentile between models.

I have not used any other metadata from images, I felt the orientation field borderlines with being the leak.

I trained model for around 12 epochs, around 1 hour per epoch on 1080ti GPU.

What I'd like to try:
I was not able to work on this competition for the last two week before stage 2 starts and I missed the post about NIH dataset allowed to use. It's a bigger dataset but with lower quality of labels, would be very interesting to check if training the model to predict both datasets in interleaved way would improve the result, or at least use it to pretrain the base model.


I'd like to thank organisers for this competitions, it was a pleasure to participate and hopefully the solutions would make an impact.

