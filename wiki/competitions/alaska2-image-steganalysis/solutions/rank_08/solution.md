# [8th Place] Brief solution.

- **Author:** Wonho Song
- **Date:** 2020-07-21T01:30:38.700Z
- **Topic ID:** 168519
- **URL:** https://www.kaggle.com/competitions/alaska2-image-steganalysis/discussion/168519
---

# Before posting
Before posting, Thanks for hosting this great competition. And also, Thanks to our great teammates: @titericz, @youhanlee, @wonhyukahn, @bhjang.

Sorry for this brief solution, but details will be updated soon.

# Pipeline
Our pipelines are below:
&gt; EDA -&gt; CV strategy -&gt; Data -&gt; Augmentations -&gt; Models -&gt; Ensemble

# 1. EDA
&gt; will be updated soon

# 2. CV strategy
&gt; - Stratified KFold based on quality factor and stego information insertion amount

Information insertion amount could be calculated below:
&gt; a = difference between cover and stego to DCT coefficients per channel
b = number of non-zero DCT coefficients per channel
information insertion amount = a / b

Then, After binning the information into 10, it was divided into k folds for each quality factor. At early stage we used 5 folds, but later 10 folds.

Because it took so long to train model, we didn't train all folds. One of the k folds was selected and used as hold-out.

# 3. Data
&gt; - Image: From RGB to ReconstructedRGB
- Label: From binary to multi-label

For image, we use reconstructed RGB instead of RGB. When jpeg image is loaded using cv2, the small value is rounded and truncated. Since Stego information is a very fine information, it was important to preserve these values. Thus, We create an image without rounding and truncation using jpegio library.

For label, as mentioned earlier in discussions, multi-label classification was used rather than binary label. we used 10 targets (Cover, 3 quality factors * 3 stego algorithms).

# 4. Augmentations
&gt; - Flip, Rotate90, Cutout, GridShuffle, GridDropout

I tried a lot for augmentation experiments.
First most importantly, we remove augmentations that changes the original pixel value. Thus, we use **Flip, Rotate90, Cutout, GridShuffle, and GridDropout**. 

The best result was GridShuffle. This augmentation came from thinking about the answer to the next question: How can our model focus on fine stego information, not the shape of the object in image? 
To answer these question, We tried shuffle pixels then shuffle 8x8 tiles. In JPEG image, 8x8 tiles are important because DCT information is included in 8x8 tiles. Stego information is inserted at the DCT level, and since the DCT information is continuous within 8x8 tiles, We decided to mix these 8x8 tiles. 
If the unit size of tile is set to 8x8, a total of 64*64 tiles are generated. Mixing all these tiles breaks the **texture information** along with the shape information, which hinders the model from being trained. Thus, we chose a suitable sized tile that is not too small and trained the model.
The GridDropout is similar.

code is below:

* GridShuffle(Albumentations)
&gt; grid_shuffle = OneOf([
        RandomGridShuffle((2, 2), p=1.0),
        RandomGridShuffle((2, 4), p=1.0),
        RandomGridShuffle((2, 8), p=1.0),
        RandomGridShuffle((2, 16), p=1.0),
        RandomGridShuffle((2, 32), p=1.0),
        RandomGridShuffle((4, 4), p=1.0),
        RandomGridShuffle((4, 8), p=1.0),
        RandomGridShuffle((4, 16), p=1.0),
        RandomGridShuffle((4, 32), p=1.0),
        RandomGridShuffle((8, 8), p=1.0),
        RandomGridShuffle((8, 16), p=1.0),
        RandomGridShuffle((8, 32), p=1.0),
        RandomGridShuffle((16, 16), p=1.0),
        RandomGridShuffle((16, 32), p=1.0),
        RandomGridShuffle((32, 32), p=1.0),
    ], p=0.7)


# 5. Models
&gt; - Framework: Pytorch
- Backbone: Efficientnet b0, b0(double resolution), b3, b4, b7, resnext
- Scheduler: ReduceOnplateau
- Loss: CrossEntropy Loss
- Optimizer: AdamP, AdamW
- Epochs: 100+
- Use TTA 8x

# 6. ETC
&gt; - Freeze backbone and finetune fc layer
- Use all data as training
- Flipped Stego Images

# 7. Scores
* Best Single Model in public leaderboard - Public LB: 945, Private LB: 925
* Best Single Model in private leaderboard - Public LB: 940, Private LB: 928
* Ensemble - Public LB: 944, Private LB: 929