# top 9 solution

- **Author:** Iafoss
- **Date:** 2020-10-07T04:26:05.643Z
- **Topic ID:** 189251
- **URL:** https://www.kaggle.com/competitions/osic-pulmonary-fibrosis-progression/discussion/189251

**GitHub links found:**
- https://github.com/JoHof/lungmask

---

Congratulations to all participants and thanks to organizers for making this competition possible. Despite it didn't go as expected, I hope many people learned something new here. Also, I would like to express my gratitude to my teammates for working together with me on this challenge. Special thanks to @jaideepvalani for not giving up on this competition and motivating our team to keep going, without him we would not go that far. Though, getting the medal I have a little bit bitter feeling. I'll take this chance and describe some of our ideas: hopefully they could help organizers to fight fibrosis. 

### CT model: Concatenate Tile Pooling
Working on PANDA competition I have proposed [Concatenate Tile Pooling](https://www.kaggle.com/c/prostate-cancer-grade-assessment/discussion/169205) method, which also appeared to be applicable quite well for CT scan data. The idea of this method is illustrated in image below. Instead of assigning labels, like FVC decay and confidence to each CT layer, which may be difficult to predict based on a single image, why not to assign it to all images together?
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1212661%2Fde95b636611aa0e65432f4dcf6756269%2Ftile.png?generation=1602038549896215&alt=media)
**why not 3D conv?**
- CT scans have different spacing, which deteriorates performance of 3D models. It can be viewed as training and performing inference with random stretch of images along one dimension.
- Many accurate and well-optimized 2D pretrained models.
- Not possible to train a good 3D model from scratch for so limited data

**Important details:**
- Since the provided data is very limited, just ~150 samples, train the model first on masked lungs only (masks are produced with [lungmask](https://github.com/JoHof/lungmask/)) with following finetuning on the original images to be able to perform inference without lungmask (So I could do inference of a single 4 fold model within just 10-20 min at kaggle). Check the image below.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1212661%2F31a1d24eb0da1882deb565777c1281f2%2Fmasks.png?generation=1602039389832792&alt=media)
- For CT models it's better to predict percent rather than FCV. Image augmentation, like zoom, as well as use only of a limited number of slides makes it difficult to compute the volume based on CT. Meanwhile, the model could more reliably say what is the percent of the entire volume is affected by fibrosis by looking just at several scans.
- Assume linear dependence of the FVC and confidence on the week and predict the slope and the initial value.
- LLL_loss (Laplace Log Likelihood) works but for convergence one needs to ensure that the output at the beginning of training is close to the gt FVC. I used the following: `FVC = V0*(0.01*a*(w-w0)/134 + b + 0.01*p0)`, `sigma = V0*softplus(c*w/134 + d)`, were a,b,c,d are model predictions, V0 is the full lung volume computed as V0 = 100*FVC/percent. So, initially the predicted FVCs for model before training are quite close to the expected FVC, and the loss converges nicely.  I have computed the loss based on all FVC measurements for a given patient (dropping the first one), so there was no need to evaluate gt slops explicitly. An alternative could be doing something similar to public kernels: model tries to predict FVC directly with using mloss, followed by model finetuning with LLL_loss (which is essentially the metric in this competition).
- [Tile cutout](https://www.kaggle.com/c/prostate-cancer-grade-assessment/discussion/169205) - random selection of CT layers during training could be viewed as a cutout in 3d image.
- When work with the data try to plot it to see what is really going on. For a number of patients I saw incorrect offsets, so the level of signal must be changed. Also I clipped signal at [-1024,600]. Finally, some images are not square, so I needed to take a crop to prevent deformation of images when rescale.   

**Additional details:**
64 layers x 256 x 256 setup
ResNeXt50 and ResNet18 backbones
Standard augmentation like rotation, zoom, horizontal flip at the pretraining stage.
Unfortunately, this beautiful approach didn't work well giving only ~6.85/6.90 at private/public LB.

### Tabular models
This is quite standard, and one can find many examples in public kernels. **The important thing: always do proper validation and exclude all kinds of leaks.** So percent must not be used as a feature unless it is set to be equal to the value at the first visit (and the first visit must be excluded from training and validation). Also, we have computed validation based on last 3 visits, similar to the competition metric. We have 2 kinds of models: based only on tabular and tabular+CT features (with some additional variations). 
Some thoughts about **percent madness** people used in public kernels: It seems that by chance public LB contains mostly cases with low slope (FVC decay rate), so anything that artificially reduces slope could boost public LB. If one is training with percent feature and then set it to the constant, it is equivalent to pivoting the prediction in such a way that reduces the slope. 

### Final submission
Our final submission is an ensemble of CT models + TAB NN based models + [Bayesian Ridge Regression](https://www.kaggle.com/jeabat/osic-bayesian-ridge-regression) based on maximizing CV. This submission got 6.8385/6.8884 at private/public LB. It is surprising for so large shake up: we have chosen our best private LB sub.