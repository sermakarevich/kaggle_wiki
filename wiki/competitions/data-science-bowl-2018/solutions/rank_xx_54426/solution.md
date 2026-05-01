# UNet without Ensemble : Public LB 0.504

- **Author:** Ildoo Kim
- **Date:** 2018-04-13T04:18:35.580Z
- **Topic ID:** 54426
- **URL:** https://www.kaggle.com/competitions/data-science-bowl-2018/discussion/54426

**GitHub links found:**
- https://github.com/ildoonet/data-science-bowl-2018
- https://github.com/tensorflow/tensorflow

---

I know that many participants have tried with Mask-RCNN or other 2 staged models, but I only used UNet-based model. Here are few things that were important to improve LB score.

(1) Using VALID Padding

In kernels and discussion, many of participants implemented UNet but they are different from the original one. 

![enter image description here][1]

As you can see here, they used VALID padding not SAME padding. Also, they matched lower and upper features after cropping lower feature. Because, 3x3 Convolutional operations and pooling operations remove precise location information but add more hierachical information, so they intentionally matched two feature losing LESS precise location information. 

(2) Weighted Cross Entropy Loss Function

Many unet implementation in this competition are using cross entropy between ground truth and output map from the network. This is okay but they need to be post-processed since outputs are just semantic information not instance-separated information. I saw Scikit's label function and other morphological operations were used.

But in the original work, they used weighted cross entropy loss to separate instances.

![enter image description here][2]

As you can see here, we can add more weights on small gaps between cells and cells. Because if we guarantee that the output from the model will separate all cells, then we don't need to use complicated methods to process the output.

I use erosion operation at the preprocessing to make sure that every cells are separated, and then use dilation operation to the final instances to adjust their sizes.

(3) Some augmentations

Due to its one-shot and end-to-end architecture, it has some drawbacks. Mainly, it needs to learn cells of variety sizes. So I added scale-augmentation to make the network predicts small and large cells. And I also used other augmentations but they are not special, probably most of participants used them. 

(4) Tuning it

After Tuning network parameters and add small extra datas, a single model without any ensemble reached LB 0.504. Using test-augmentation ensemble model(with 6 augmentation) was beyond LB 0.53.


  [1]: http://openresearch.ai/uploads/default/optimized/1X/ec0ac2e2d2df8f213b916453375ccee95a254ac3_1_616x500.png
  [2]: http://openresearch.ai/uploads/default/original/1X/c8ce2c1cb851d5b913ffac5d997eceb6581d3325.png