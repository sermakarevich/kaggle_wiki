# 6th place solution: U-net-like segmentation

- **Author:** Yuichiro Hirano
- **Date:** 2018-11-06T08:47:35.810Z
- **Topic ID:** 70650
- **URL:** https://www.kaggle.com/competitions/rsna-pneumonia-detection-challenge/discussion/70650

**GitHub links found:**
- https://github.com/pfnet-research/pfneumonia

---

We are software engineers at PFN -- Preferred Networks Inc., Japan. Our solution is based on semantic segmentation, using U-net-like network architecture. One key insight of ours is that it is crucial to detect the ‘edges’ of bounding-boxes. We tried to predict top, bottom, left and right edges of bounding-boxes separately.

## U-net-like backbone
We adopted Imagenet-pretrained ResNet152 as the feature extractor. Input image is resized to 512x512, processed by the extractor to the size 16x16, then unpooled four times to get 256x256 output. For each step of unpooling, the feature vector is concatenated with the corresponding ResNet layer, then processed 3x3 convolution and ReLU twice. The shape of the final output is 64x256x256.

## ‘seg’ and ‘edge’ predictions
A 1-channel 1x1 convolution is applied to this output to get ‘seg’ layer. This layer indicates the confidence of each pixel being inside a bounding-box. Sigmoid of this layer is copied and concatenated to the 64-channel output, applied 3x3 convolution and ReLU twice, and finally applied a 1x1 convolution to produce 4-channel ‘edge’ layer. The first channel of this layer indicates the confidence of each pixel being one of the ‘topmost’ pixels of a bounding-box. The other 3 channels are for bottommost, leftmost and rightmost.

The loss for ‘seg’ layer is `1 - f1`, where f1 is the differentiable F1 score of segmentation. The loss for ‘edge’ layer is cross-entropy loss. The whole loss of the network is the sum of these two losses.
As most of pixels of ground-truth for ‘edge’ layers are negative (even for images that have bounding-boxes), such negative pixels are appropriately undersampled.

## Training details
We used x-flip, 90-degree rotation, zoom-in/out and random contrast changes (let `k` be a random int between [-10, 10], add `k` over all pixels) as data augmentation. Positive samples were three times oversampled. The batch size was 10.

We used Adam optimizer with weight decay 1e-4, and trained for 30 epochs. Lr was divided by 10 after 20 and 27 epochs finished. We freezed the weight of extractor for the first 200 iterations, then fine-tuned over the rest of training.

All trainings were done with eight Tesla P100s. It took about 6 hours to complete a training.

## Inference
At inference time, first we split each image into two pieces (right and left) by the line `x = c`, where c is the weighted average of x-coordinates of all pixels (weight = pixel values). For each piece of image, we examine every possible rectangle with at least 40 px height and width, and find one that maximizes `p = p_top * p_bottom * p_left * p_right` where `p_top` is the geometric mean of sigmoid of the first channel of ‘edge’ layer, over the topmost pixels of the rectangle being examined (same as `p_bottom`, `p_left` and `p_right`). Finally, if p &gt;= 0.3, it is considered as a prediction.

## Test-time augmentation and ensembles
At test time, we perform x-flip augmentation in which ‘seg’ layers and ‘edge’ layers are both averaged over flipped and non-flipped images.
We perform 10-fold CV and ensemble them only by averaging ‘edge’ layers, as averaging ‘seg’ layers over different models turned out to score worse. We divide 10 models evenly into 2 groups, and predict with them independently to get 2 submission files. Finally, we merge those two submissions: if two boxes overlap with an IoU more than 0.5, we adopt the intersection as the final prediction. Otherwise, we preserve the whole bbox as the prediction.

## Things that didn’t work
- Predicting the class labels of images as well as ‘seg’ and ‘edge' layers made the training unstable, and scored worse than the solution above even at the best of times.
- Using deconvolutions instead of unpoolings scored about the same or slightly worse, probably because the final layers should be simple rectangles or lines.
- Using cross-entropy loss instead of f1-loss for ’seg’ layer made the training longer to converge. F1-loss allows higher variance of confidence values, which might help ‘edge’ layer to guess. 