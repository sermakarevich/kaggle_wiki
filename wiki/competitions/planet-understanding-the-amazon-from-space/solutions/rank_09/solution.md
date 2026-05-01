# 9th place solution

- **Author:** Tim Joseph
- **Date:** 2017-07-23T19:41:55.440Z
- **Topic ID:** 36887
- **URL:** https://www.kaggle.com/competitions/planet-understanding-the-amazon-from-space/discussion/36887

**GitHub links found:**
- https://github.com/Mctigger/KagglePlanetPytorch

---

Code here: https://github.com/Mctigger/KagglePlanetPytorch
This code is not meant to reproduce the 9th place submissions, but to give you a basic idea of our approach.

# CCT: 9th place solution
This was my first serious Kaggle competition and it has been an amazing experience. I went from merely understanding basic convolutional networks to understanding them a little better (in a practical way at least).

## 1. First attempts
In the beginning I tried custom convolutional neural networks. I got inspiration from VGG-like networks and just tried different architectures to get a hang of architectures and their performance. Since I started with "only" a GTX1060 my archiectures where limited to small to medium sized models. When I saw Heng CherKengs repository I tried custom implementations of DenseNets and ResNets in Keras, which has been a great learning experience, but did not yield results better than 0.927 on the public leaderboard.

## 2. Getting serious
Heng CherKeng convinced me to use Pytorch instead of Keras and I instantly learned to love it. Also a big advantage is the availability of many pretrained models, which have been key to improving my score. Although I was lacking any structure approach to this competition at this time I ranked quite good on the leaderboard. For my score of ~0.9315 I used an ensemble of the following models:
  - ResNets: 34, 50, 101, 152
  - DenseNets: 121, 163, 169, 201

I used SGD with momentum and weight-decay. The learning-rate scheduling was manually determined on based on the local validation loss and the leaderboard f2-score. I used data-augmentation for training which included arbirtrary rotations, flipping, translation and zooming. I also tried blurring and distortion which did not change much. Also I did not see a difference between 90° rotations and arbitrary rotations.
To continue training models, which had been pretrained on Imagenet, I just removed the last layer and replaced it by a simple fully connected layer with sigmoids. I did not use combinations like sigmoids + softmax (for weather) since I expected misslabeling of the data in the test set and also for f2-score I would rather risk some false positives than false negatives. I used block-wise learning rates: 
  - For DenseNets I used a constant learning rate for all layers, but trained the classifier alone for a few epochs in the beginning.
  - For ResNets I locked all froze all weights and unfroze them every 2 epochs until the classifier, 4 convolutional blocks and the low-level filter weights were unfrozen. From the on I continued to train on all layers.

I trained exclusivly on JPG-files. The persons who labeled would have also only seen the JPG-files. To get hard labels for our submissions we used the f2-score optimiser from the kernels.
Also my 8 models were trained on the full dataset and I used many submissions to find out the best epoch of each model. This obviously mean I probably overfit the public leaderboard pretty hard at that point in time.

## 3. Teaming up
Finally approximatly one month before the competition end I teamed up with Cpruce (https://www.kaggle.com/cpruce) and Chris Chross (https://www.kaggle.com/crailtap). While Cpruce had the same leaderboard score as me and the same approach, ChrisChross used 5-fold cross validtion for his models and replaced the final fully connected layers of his ResNets by 3 fully connected layers with dropout! This led to a leaderboard score of ~0.93177 for an averaged-ensemble of 5 folds. His overall leaderboard score was ~0.9325 and by combining our models with weighted voting we got to ~0.9330.

## 4. A structured approach
### Cross-validation
Now our final approach. So far I had never cross validated my models, since I thought this would take to much time, but thankfully I got an GTX1080TI and 5-fold-cv did not seem to time consuming anymore.
First I just tried 5-fold-cv on all my existing models, averaged the results and added them to the ensemble which did not increase our score substantially. The best 5-fold-cv ensembles scored ~0.93050-0.93100.
### Semisupervised learning
Based on Sander Dielemans competition reports (http://benanne.github.io/2015/03/17/plankton.html) I tried pseudo-labeling to fight overfitting of my models. I added a part of the test-data to the training-procedure and used the (soft-) outputs of the network as labels. I initialized the labels for the test-data with our best leaderboard submission and used a running average of the network outputs and the initialization as label. This led to a minor increase on model performance for DenseNets, but ResNet-50 and ResNet-101 improved a lot.
### XGBoosted TTA
This has probably been the most important part of our final approach. We used 8-14 different transformations for test-time-augmentation (TTA). 14 had the best performance, but in the end there was not enough time to rerun these for all existing models. First we combined our TTAs by averaging, which was already quite good. When I read about model-stacking I got the idea to train a classifier to combine TTAs the most efficient way. Also since we already used 5-fold cross validation it was trivial to implement stacking. As classifier we used XGBoost even though we had never worked with it before. Now we got 0.93200 for ResNet-50 and ResNet-101 and big jumps for the worse models (for example ResNet-34 from ~0.9307 to ~0.9312.
We combined the new models with weighted voting (based on leaderboard-f2) and removed most of the old models from out ensemble. This gave us our final public leaderboard score of 0.93340 and private leaderboard score of 0.93220
#### XGBoosted Ensembling
We tried the same procedure we did for TTA for ensembling all TTAs of all models, but we got very bad results (0.900). Either an implementation error or a systematic error, we do not know yet.

We will upload our code soon!
