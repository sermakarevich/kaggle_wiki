# 1st place solution

- **Author:** Guanshuo Xu
- **Date:** 2020-07-21T04:29:29.383Z
- **Topic ID:** 168548
- **URL:** https://www.kaggle.com/competitions/alaska2-image-steganalysis/discussion/168548
---

**Methods:**
        I combined a model trained in the spatial domain (YCbCr) and a model trained in the DCT domain with a second-level model trained using their bottleneck features.
        The spatial domain model was seresnet18 initialized with imagenet weights. To make training work I removed the stride in the first conv layer and the max-pooling layer. It's important for the model to stay at higher resolutions longer to capture the weak stego signals. Channel-attention with the se-block also gives significant improvement when comparing the results of resnet18 and seresnet18.
        To model in the DCT domain, I transformed the 8x8=64 DCT components as input "channels", so the original 3x512x512 becomes (64x3=192)x64x64. The 192 raw DCT values was one-hot encoded before entering the CNN following the idea of this paper (http://www.ws.binghamton.edu/fridrich/Research/OneHot_Revised.pdf). The CNN has six 3x3 conv layers with residual connections and se-blocks, spatial size is constant 64x64 until the last GAP layer.
        For augmentations, besides rotate90 and flips, cutmix worked pretty well. Each time a stego image was met during training, I also randomly re-assigned +1 and -1 to the DCT values in the modified positions. 
        The 2nd-level models was a regular fully-connected net.

**Results:**
        I made totally four 65000x4/10000x4 (train/validation) splits. On each split, I trained one set of the models described above. The final submission was a simple average of the probabilities.
        Except split4 spatial domain model, which was trained with mixup and 10 classes, all the other models were trained with cutmix and 12 classes.
        The validation results are shown below. For this competition, we should not use public LB for model selection.
|  |YCC|  DCT|combined|
| --- | --- |
|split3|0.9395|0.8706|0.9439|
|split4|0.9381|0.8749|0.9434|
|split6        |        0.9409          |      0.8674        |        0.9452|
|split7          |      0.9418           |      0.8719         |       0.9453|

