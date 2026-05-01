# [10th place] Solution Overview and Code

- **Author:** Bernardo
- **Date:** 2018-11-09T11:01:04.800Z
- **Topic ID:** 71022
- **URL:** https://www.kaggle.com/competitions/rsna-pneumonia-detection-challenge/discussion/71022

**GitHub links found:**
- https://github.com/fizyr/keras-retinanet
- https://github.com/alessonscap/rsna-challenge-2018

---

This is an overview of our team solution to the pneumonia detection challenge. Our team, DASA-FIDI-IARA, is composed of computer scientists, a computer engineer,  a radiologist informatician, and a neuroradiologist. We had much fun participating on this challenge, and we want to thank organizers and all people that worked hard to make it possible. Code and trained models are available on GitHub (link in the end).

# Summary

Our solution is based on [retinanet](https://github.com/fizyr/keras-retinanet) with resnet101 as backbone. We trained 5 folds of the training set from stage 1 and used the best single one. We experimented many ‘out-of-the-box’ ideas instead of implementing ensemble, making the stage 1 submission to be a single model. We have heavily used data augmentation, both on images and bounding boxes. After a careful analysis of width and height ratios of bounding boxes, we have tried many anchor ratios setups. Also, we played with inference hyperparameters, such as non-maximum suppression and score thresholds.

# Training 
We resized the original images to 800x800, as we got worse results for smaller sizes. We have modified the original retinanet implementation, including the following features:

1.  Adding more anchor ratios, in a total of 9, ranging from 0.25 to 4;
2.  Hyperparameter tuning: learning rate on training, non-maximum suppression and score threshold on inference;
3.  Data augmentation
   *  On images and bounding boxes: rotations, horizontal flips, translations, shearing and scaling
   *  On images: contrast and brightness increase/decrease, gaussian noise
   *  On bounding box: shifts on points (x1,y1) and (x2,y2); scaling up/down bounding boxes (this feature was not actually used in our model submission)
4.  Dropouts both for regression and classifier heads;
5.  We had information from the discussion in Kaggle that the annotation was performed in a different way for the training and test sets. So, we guessed how different it could be and trained our best model with the same training set, except by progressively reducing bounding boxes. The best model was trained with 15% reduction in height and width.

# Ideas that did not work
We tried a lot of different things that did not work so well for us:

1. Resnet52, resnet152, vgg, mobilenet, and even custom architectures as backbones;
2. Adding more anchor boxes;
3. Test Time Augmentation;
4. YOLO and Light-Head RCNN;
5. Freezing first layers of backbone;
6. Histogram equalization as pre-processing;
7. Two step approach: classifier + detector (pneumonia vs others)
8. Adding gender and view position as features.
9. Training specified networks for each gender (M/F) and each view position (AP/PA)
10. Manually re-annotate the training set (not-normal cases) to remove evident false positives/negatives.

# Final Thoughts
As mentioned, our Stage 1 submission was a single model, and we believe that ensemble could improve our score. For instance, after the final submission, we implemented an ensemble of 2 of our best models (just for curiosity), achieving 0.254 score in the Stage 1 testset. 

The most important realization was finding that the annotation of the test set was different than the training set. Specifically, we found that targeting smaller bounding boxes yielded better results. The use of additional anchor-ratios also improved our mAP significantly. Our code for training and inference, as well as the trained models, are available on GitHub. There is also a demo where you can test our model (you need to request an account to try it). All the links can be found below.

# Links
* Documentation: [https://rsna-challenge-2018.readthedocs.io/en/latest/](https://rsna-challenge-2018.readthedocs.io/en/latest/)
* Training/inference code: [https://github.com/alessonscap/rsna-challenge-2018.git](https://github.com/alessonscap/rsna-challenge-2018.git)
* Demo page: [https://iarahealth.com/pneumonia/](https://iarahealth.com/pneumonia/)

