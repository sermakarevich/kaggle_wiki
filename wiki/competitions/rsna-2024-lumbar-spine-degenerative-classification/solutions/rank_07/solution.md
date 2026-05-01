# [7th solution, my part] Single Stage Model Wins!

- **Author:** hengck23
- **Date:** 2024-10-09T00:03:36.557Z
- **Topic ID:** 539439
- **URL:** https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539439

**GitHub links found:**
- https://github.com/hengck23/solution-rsna-2024-lumbar-spine

---

### Acknowledgement
### "We extend our thanks to HP for providing the Z8 Fury-G5 Data Science Workstation, which empowered our deep learning experiments. The high computational power and large GPU memory enabled us to design our models swiftly."

----


# Section1. Objective
- Most teams will focus on the straightforward two-stage approach: crop and classify.
- However, we believe that a one-stage model can complement the results of the two-stage approach when used in an ensemble. 
- The two-stage classification method only considers the context within the crop, but grade scores across different levels are correlated, 
and leveraging the entire image context in one-stage nethod may lead to better predictions.

Since my teammate @lihaoweicvch already has very good two-stage model, my task is to design one-stage model to improve his results.

_Note: We later discovered that top teams solved the same issue by using a "multi-crop, multi-level" prediction model with transformers and LSTMs, 
instead of a "single-crop, single-level" prediction model._

# Section2. Modeling
- Two-stage model uses "crop and classify". One-stage models uses "point-masking and pool".
- Below shows the model architecture of NFN (neural foraminal narrowing).
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F113660%2F950a45f55ada1fad21422edaef930ad7%2FSelection_512.png?generation=1728959974347938&alt=media)
- Below shows the model architecture of SCS (spinal canal stenosis).
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F113660%2F6e7901f2f205ad9d868c4b0cc2408e02%2FSelection_511.png?generation=1728960029417304&alt=media)

- Main process block:
  - Predict the pixelwise level point heatmap. Use Jensen-Shannon divergence loss for learn the net parameters for this.
  - Convert heatmap target xyz coordinates using the differentiable spatial-to-numerical transform (DSNT) as described in paper [1].
  - Predict the pixelwise grade.
  - Use the heatmap to pool pixelwise grades and compute the levelwise grade.
  
[1] 'Numerical Coordinate Regression with Convolutional Neural Networks' - Aiden Nibali, Arvix 2018 


- Training:
  - We observe that we can temporarily modify the network to use the ground truth level point heatmap and focus solely on learning grade prediction. This serves as an upper bound for grade prediction performance.
  - One-stage networks are challenging to train because the optimal parameters for coordinate prediction are not necessarily the best for grade prediction.
  - This can be confirmed by observing the loss for both level and grade during training iterations, as they seem to compete with each other.
  - We believe one reason for this is labeling errors, particularly the significant confusion between L5 and S1 level labels. Additionally, the point labels themselves are not very precise.
  


# Section3. Local cross validation

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F113660%2Ffd7bcea022cbe18fba966ae183d0ee1b%2FSelection_513.png?generation=1728970086417304&alt=media)
 
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F113660%2Fef75c96ae7091ca4ec81350b134b4d8b%2FSelection_514.png?generation=1728970132039656&alt=media)

# Section4. Submission
- blending for submission is: 0.75\*2stage + 0.25\*1stage
- even with bugged implementation (and training), one-stage model improves two-stage model.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F113660%2F7d8d21bc1fac3ccb80bf2474f51fd97a%2FSelection_502.png?generation=1728780736026952&alt=media)


#Section5. Training code
https://github.com/hengck23/solution-rsna-2024-lumbar-spine

demo:
https://www.kaggle.com/code/hengck23/clean-final-submit02-scs-nfn-ensemble

