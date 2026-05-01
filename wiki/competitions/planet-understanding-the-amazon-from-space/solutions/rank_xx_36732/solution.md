# summary of top-15 methods  

- **Author:** hengck23
- **Date:** 2017-07-20T23:23:55.307Z
- **Topic ID:** 36732
- **URL:** https://www.kaggle.com/competitions/planet-understanding-the-amazon-from-space/discussion/36732

**GitHub links found:**
- https://github.com/N01Z3/kaggle_amazon_from_space
- https://github.com/ternaus/kaggle_planet
- https://github.com/Mctigger/KagglePlanetPytorch

---

This thread provide a summary of top-15 methods.  Please feel free to contribute!

If the top-15 team can provide me with their csv files, i can do some analysis and present some results.

I want to know, e.g.

1.  did any of the top teams actually use tif?

2.  why some team overfits less than others?

3.  what is the 'secret sauce' in ensembling?


*rank-01*  ---------------------------------------------------------------

   team: @bestfitting

   private LB: 0.9332

   public LB: 0.9340

   Method:  
   https://www.kaggle.com/c/planet-understanding-the-amazon-from-space/discussion/36809
   
 1.  ensemble of 9 models  on jpg images (tif not used). These are selected strongest models based on CV
   
 2.  each model is ridge regression on CNNs. There is a regression prediction for each label.

 3.  multi-task training:  f2 loss + logloss
 
 4.  image preprocessing: "Single Image Haze Removal using Dark Channel Prior"

 5.  hard mining train samples 

 6.  different network sizes: 64*64, 224*224, 256*256 (SimpleNet 64 have good performance on label clear)

 
   ...

*rank-06*  ---------------------------------------------------------------

   team:

   private LB:

   public LB:

   Method: 

https://zhuanlan.zhihu.com/p/28084438

...(TO BE UPDATED)


*rank-07*  ---------------------------------------------------------------

   team: @ods.ai

   private LB: 0.93225

   public LB: 0.93409
 
   Method:   
   https://www.kaggle.com/c/planet-understanding-the-amazon-from-space/discussion/36821
   
   https://www.kaggle.com/c/planet-understanding-the-amazon-from-space/discussion/36955

 1.  Trained base CNN using DPN 98/92, ResneXt 50/101, Resnet 50.

 2.  For prediction 21 TTA! (For each model, the 3 best checkpoints were selected by loss. For each checkpoint, the original image was rotated to angles: 90, 180, 270 degrees, transposed, and also reflected vertically and horizontally. )
 
code: https://github.com/N01Z3/kaggle_amazon_from_space, https://github.com/ternaus/kaggle_planet

...

*rank-09*  ---------------------------------------------------------------

   team: @CCT

   private LB: 0.93220

   public LB:  0.93340

   Method:  
   https://www.kaggle.com/c/planet-understanding-the-amazon-from-space/discussion/36887
   
 1.  Trained base CNN using ResNets: 34, 50, 101, 152 - DenseNets: 121, 163, 169, 201 on jpg images (tif not used). Used 5-fold cross validation. 
   
 2.  Semi supervised learning with (soft-) outputs of the network as labels for adding test data to training.  Initialized the labels for the test-data with the best leaderboard submission. Used a running average of the network outputs and the initialization as label. 

 3.  XGBoosted TTA. Used 8-14 different test-time-augmentation (TTA). Trained XGBoost  for combining results of TTA

 4.  Weighted voting (based on leaderboard-f2) for model ensemble.  Old models are removed.

 code: https://github.com/Mctigger/KagglePlanetPytorch 

...

*rank-13*  ---------------------------------------------------------------

   team: @Urucu

   private LB: 0.93444 (0.9345 on local CV)

   public LB:  0.93206

   Method:  
   https://www.kaggle.com/c/planet-understanding-the-amazon-from-space/discussion/36997
   
 1.  Trained base CNN using VGG16/19, Resnet50, Densenet121, InceptionV3 and customed CNN . Used 4-fold cross validation for 25 models (i.e. total of 100 models!). Both jpg and tif were used.
   
 2.  Include one AC-GAN, trained only on weather classes. (However, the improvement of this model was not  investigated due to lack of time) 

 3.  Some models were trained in only one class. We resampled the dataset to ensure 50% of the trained samples were from the trained class. Although model is sensitive and biased, but could lead to good ensemble results.

 4.  At prediction, 8 TTA was used. XGBoost trained for 'each label on each fold' is used to ensemble the models. ** Note that they didn't fit any model to the whole dataset **. Some feature selection techniques are were used. 

 5.  Thresholds were also optimized per label per fold. A smoothing filter was applied to select best threshold and avoid local minimas.
 
 6.  For final submission,  they included label that was predicted in more than 2 of their  folds.

...










*rank-15*  ---------------------------------------------------------------

   team:

   private LB:

   public LB:

   Method: ...(TO BE UPDATED)

...


 
*Other solutions*  ---------------------------------------------------------------

@bang liu   (rank-16)
 
https://www.kaggle.com/c/planet-understanding-the-amazon-from-space/discussion/36875

@RossWightman

https://www.kaggle.com/c/planet-understanding-the-amazon-from-space/discussion/36881

![enter image description here][1] 
  [1]: https://kaggle2.blob.core.windows.net/forum-message-attachments/205217/6875/top.png