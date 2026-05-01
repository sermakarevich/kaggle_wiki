# [Kent AI Lab | Ding Han | Renan] 5th place solution (code available)

- **Author:** Liao
- **Date:** 2018-10-20T00:44:09.247Z
- **Topic ID:** 69051
- **URL:** https://www.kaggle.com/competitions/tgs-salt-identification-challenge/discussion/69051

**GitHub links found:**
- https://github.com/liaopeiyuan/ml-arsenal-public

---

**Update:**
----------------------
Code is now available at [https://github.com/liaopeiyuan/ml-arsenal-public][1]

**A Few Words Ahead:**
----------------------

There are three people I would like to thank: [Heng][2] for his amazing start code and threads, [bestfitting][3] for his detailed winner solution for past competitions, and [Vicens Gaitan][4] for his amazing salt jigsaw kernel. You guys should be given a prize for such amazing contributions.

**TL; DR:**
----------
Don't trust CV, trust stability; classification+segmentation; scSE+Unet+hypercolumn; lovasz+cosine annealing+snapshots

**Data Features:**
----------
We realized that this *is not a naive segmentation problem.* Why? Cause for a typical segmentation problem, say, scene parsing, it is rare to have "all background" annotations. But here, we have 39% empty masks. So all tricks that may apply to semantic segmentation **cannot be used directly.** Unlike a lot of top kagglers who used Heng's Deeply Supervised Network, we've decided to go simple: Treat this as a classification + segmentation problem. We did try to implement Deep Supervision, but it didn't help much. Of course later, after we've assembled the mosaic back together, we noticed the boundary details.

**Classification:**
We first tried to train a binary classifier that predicts whether an image contains salt boundaries. And the way to test our classifier's performance is using the method suggested by Heng: for every empty mask, submit "1 2"; otherwise submit " ". If the classifier is perfect, the LB should be 0. 

We tried a wide range of classifier architectures, from ResNets to Densenets, but none of them works better than using the segmentation, trained on all images, used only for binary classification. For our final two judging submissions, we uses the following two binary predictions:

Majority voted Resnet34-Unet with scSE and hypercolumn (will be explained later)+SE-ResNeXt50 w. OC Module+ ResNeXt w.o. OC Module (LB 0.869, binary classification LB 0.010)

Majority voted (inside fold) SE-ResNeXt50 w. OC Module+ ResNeXt w.o. OC Module (LB 0.865, binary classification LB 0.012)

**Segmentation:**
----------
Our model is pretty much like the models used by top kagglers, aka spatial+channel wise excitations, hypercolumn concatentaions and lovasz softmax loss, except for a few noticeable differences:

 1. we used elu+1 instead of relu for lovasz loss; validation loss was as high as 1.xx when training loss was 0.3x, but turned out to be fine
 2. we altered the features used in the hypercolumn:

        f = torch.cat((
            F.upsample(e1,scale_factor= 2, mode='bilinear',align_corners=False),
            d1,
            F.upsample(d2,scale_factor= 2, mode='bilinear',align_corners=False),
            F.upsample(d3,scale_factor= 4, mode='bilinear',align_corners=False),
            F.upsample(d4,scale_factor= 8, mode='bilinear',align_corners=False),
            F.upsample(d5,scale_factor=16, mode='bilinear',align_corners=False),
        ),1)

 3. we have slightly different scSE implementations
 4. we implemented Object Context Module and added it to the SE-ResNeXt50

Since we were getting good results on shallower networks, we didn't bother to go deeper. Seems like we are the only team still using ResNet34. The model size for 34 is around 130 MB, and for OCnet it's a little bit over 250 MB. Now looking back, we should've tried SEnet154 and Se-RexNext101, etc.


**Training:**
---------
Thanks to peter, we implemented the cosine annealing lr with tuned hyper parameters, updated per batch instead of per epoch:

    scheduler = lambda x: (0.01/2)*(np.cos(PI*(np.mod(x-1,300*1000/30)/(300*1000/30)))+1)

We also took advantage of the snapshot ensemble method, which gave us more models with the same amount of time. The most important detail, however, would be that after training on 128 for 6 cycles, we fine-tuned on 256*256 for another 7 cycles. OCnet training is more tricky, and in total, we had 200 models, including 10 folds and different snapshots.

**Model selection:**
----------------
Since we had too many models, we were afraid that some might cause overfitting. Thus, we did something similar to bestfitting's approach in Planets competition: we created simulated public/private dataset from the training set in random 34:66 split, test our models on different splits and calculated the simulated shakeup. After simple feature engineering of different characteristics of the simulated shakeups, we selected the most stable 100 from the 200 models.

**Post-processing:**
----------------
We weren't fancy on model ensemble, so we simply did an arithmetic mean on sigmoids (geometric mean didn't change much). For the threshold, we again used bestfitting's approach from Planets competition: the best threshold is the one that makes the train and test distribution the same. We used KL divergence and a bin number of 20. If we were too close this would've stabilized our results, but according to the private LBs, this approach didn't help much.

**Jigsaw (didn't help):**
----------------
We designed around 30 rules that gave a 0.010 public LB boost. The idea is like a meta-convolutional kernel. For each element in the kernel, we implemented a function that returns a binary value give certain characteristics of the patch. The kernel (not necessarily square) then is applied to each image, and if anything hits, the code proceeds to do mask generation/elimination/alternation.


**Split of work:**
------------------

Kent AI Lab: we are a New-England based, student-operated organization that focuses on multidisciplinary AI research, competitive data science, and high-performance computing. [@somnisight][5], [@jiajunmao][6], [@bofanxu][7] and I are founders of the lab. This is the third time we are working together, and Tenniel, Aaron and I are excited to gain the Competition Master Status as high-schoolers. Though during the competition, the progress is regularly discussed between us, I'm performing most of the experiments. I'm responsible for post-processing, shakeup simulation, and the design of Resnet34-Unet.

Renan is responsible for the DeepLabV3+ model, deep supervision, binary classifier and majority voting.

Ding Han is responsible for the design of SE-ResNext50 with Object Context Module as well as threshold optimization.


  [1]: https://github.com/liaopeiyuan/ml-arsenal-public
  [2]: https://www.kaggle.com/hengck23
  [3]: https://www.kaggle.com/bestfitting
  [4]: https://www.kaggle.com/vicensgaitan
  [5]: https://www.kaggle.com/somnisight
  [6]: https://www.kaggle.com/jiajunmao
  [7]: https://www.kaggle.com/bofanxu