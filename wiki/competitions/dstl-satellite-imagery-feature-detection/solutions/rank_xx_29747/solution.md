# 0.50165 Public LB solution

- **Author:** n01z3
- **Date:** 2017-03-07T23:13:22.270Z
- **Topic ID:** 29747
- **URL:** https://www.kaggle.com/competitions/dstl-satellite-imagery-feature-detection/discussion/29747
---

General: Neural Network - Unet, Adam Optimizer.

Modifications to the original script:

 1. Conv -> Conv + BN + ReLU
 2. Hard Negative on Epoch. At each epoch, samples are randomly generated. After training on the epoch, the train samples are predicted. Among all samples, N samples of each class are selected, where the class is present and where jaccard score is the lowest. These samples are added in the next epoch. Total about 2700 samples per epoch, a third from Hard Negative
 3. Augmentation: vertical and horizontal flips and rotation at an arbitrary angle for large classes. Turns to + -20 degrees for small classes.

----------

Pipeline 0:

 - n01z3 kernel with bug fixes
 - Result: **9 class (large vehicle): 0.02713**
   (316 epoch)

Pipeline 1:

 - Image: 12 channels RGB + P + M, 1280 x 1280
 - Network input: 128x128
 - Prediction: 7 first classes, water merged
 - Training: on the whole train without a small piece for validation
 - Validation: On a small piece of something about 30% of the frame.
 - Results: **1 class (bldg): 0.06403** (geom average ages: 489,450,245,196); **3 class (road): 0.08238** (489 epoch)

Pipeline 2

 - Image: 4 channels RGB + P, 3360 x 3360
 - Network input: 160x160
 - Prediction: 7 first classes, water merged
 - Training: on the whole train
 - Validation: on pulled out representative fixed pieces. Also, each
   epoch predicted pieces of the test to assess the quality of the mask.
 - Morphology: closing with a size of about 10, dividing regions by area
   for each image ID 
 - Results: **6 class (crops): 0.08149**; 
**7 class (fast water): 0.09688** (gmean epoch: 386,
   349) **8 class (slow water): 0.05322** (subtraction from predictions of
   fast water, gmean epoch: 489, 450, 245)

Pipeline 3

 - A network with three inputs, each channel is contacted to features as
   the size of the main brunch decreases (pic below)
 - Images: RGB + P (3584 x 3584), M (896 x 896), A (224 x 224), no preprocess
 - Input network: 224 x 224, 56 x 56, 14 x 14, all with BN
 - Prediction: 8 first classes
 - Training: 20 ID from the train
 - Validation: for 5 ID from the train ['6010_1_2', '6100_2_2',
   '6110_1_2', '6140_1_2', '6170_2_4']
 - Results: **2 class (struс): 0.01493** (518 epoch); **4 class (track): 0.03271** (457 epoch); **5 class (tree): 0.04977** (321 epoch);

----------

**Final solo score: 0.50165** on Public LB
All other results were obtained by combining the predictions with ZFTurbo.


UPD: checkout cool video with learning process https://www.youtube.com/watch?v=OfGsiPyx94I

![enter image description here][1]


  [1]: https://pp.userapi.com/c637624/v637624432/38803/XfDV-YwIRt0.jpg