# 3rd Place Public - We Should Have Trusted CV - 118th Private

- **Author:** Chris Deotte
- **Date:** 2020-12-01T05:38:49.480Z
- **Topic ID:** 200614
- **URL:** https://www.kaggle.com/competitions/lish-moa/discussion/200614
---

# Please Congratulate my Teammates - Thank You
In every competition, i'm the one saying "trust your CV" and often I post a reliable validation scheme such as my double stratified [here][1] for MOA comp.

In this competition, I analyzed the public test for 2 weeks and was convinced that the test dataset was significantly different than the training dataset. Thus I encouraged my teammates to "**not** trust our CV" and instead, I post processed all of our teams' submissions. **Big Mistake!**

Please help me congratulate my teammates. 

* Intwzt @intwzt
* Mizanur @mizanurr 
* Phi @ajinomoto132 
* Reza @vaghefi

They built 12 incredible models of 12 different types which beat all the public notebooks of that type. They worked day and night and a simple average (without weights) of their models would have achieved 11th place gold. I applied post process to all our submissions and decreased our position to 118th. 

I apologize for my post process. Below I describe their models and I describe my post process. Our final Kaggle notebook with (detrimental) post process can be seen [here][2] 

# TabNet - LB 1830 (private 1622)
@josemori @hiramcho
https://www.kaggle.com/josemori/moa-tabnet?scriptVersionId=44549085. 
https://www.kaggle.com/hiramcho/moa-tabnet-with-pca-rank-gauss?scriptVersionId=45407015
These public notebooks achieve LB 1848. We improved these notebooks to achieve LB 1830 and excellent CV. Our TabNet code is [here][6]

# DAE (denoising autoencoder) - LB 1830 (private 1628)
@felipebihaiek
https://www.kaggle.com/felipebihaiek/prediction-with-swap-auto-encoder-features-0-01865?scriptVersionId=46316906
This public notebook achieves LB 1865. We improved it to LB 1830 and CV 1560 (double stratified with control). Our DAE code is [here][4]

# EffNet (deepinsight images) - LB 1840 (private 1618)
@markpeng
https://www.kaggle.com/markpeng/deepinsight-efficientnet-b3-noisystudent
This public notebook achieves LB 1861. We improved it to achieve 1840 and CV 1495 (single stratified with control). Our EffNet code is [here][5]

### NVIDIA [RAPIDS][3] UMAP
For diversity some EffNet DeepInsight models use images made from [RAPIDS][3] UMAP instead of TSNE using `import cuml` and `cuml.UMAP()`. These models score the best private LB score of all single models!

# MX10 (transfer learning) - LB 1842 (private 1628)
@tolgadincer
https://www.kaggle.com/tolgadincer/moa-tensorfow-mx10
This public notebook achieves 1862. We improved it to achieve 1842 and excellent CV. Our MX10 code is [here][7]

# PyTorch NN - LB 1833 (private 1619)
@thehemen @kushal1506 @riadalmadani
https://www.kaggle.com/thehemen/pytorch-transfer-learning-with-k-folds-by-drug-ids?scriptVersionId=46944058
This public notebook achieves LB 1835. We improved it to achieve LB 1833 and CV 1560 (double stratified with control)

# Diversity
Here is a correlation plot of our 12 models showing their diversity. Each model has about 30 folds (for 360 models total). We upload trained fold models, and our Kaggle notebook infers all 360 models in 50 minutes commit and 100 minutes submit! Our submission notebook is [here][2]

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2F1dfeee89deeecc810f995b8e8e8f3214%2Fcorr.png?generation=1606795896928096&alt=media)

# Our Best CV scores Private LB 1603 and 11th Place Gold!
If we use our best CV and do not post process our final submission, we achieve private LB 1603 and public LB 1816. (Post process improves public LB by 0.00011 and degrades private LB by 0.00008)
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2Fba6a39001ebfd95ca087a7aeaec028ad%2FLB.png?generation=1606792461633187&alt=media)

# Post Process Explained
If you plot the predictions and log loss of each target separately, you will discover that models cannot recognize certain targets. For these difficult targets models simply predict the mean value from the train dataset for all test rows. See the two examples below. The x axis is row index. The y axis is prediction probability.

### Model Does Not Recognize Adrenergic_Receptor_Antagonist
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2Fc11158914af3b8c4a1a91a3745930728%2Fno.png?generation=1606791968334845&alt=media)

### Model Does Recognize CDK_Inhibitor
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2F7df2dc2d1ba64fa4b2137d26e950a94e%2Fyes.png?generation=1606792014668054&alt=media)

# What is Test Mean?
If the test dataset has a different distribution than train, then a target that is rare in train may occur often in test. And a target that occurs often in train may occur rare in test. If we have no idea about the test dataset mean and our model does not recognize a target, it is better to predict a mean closer to the average of all target means. Therefore we post processed our predictions by multiplying the unrecognized "often" target predictions by 0.75 and we multiply the unrecognized "rare" target predictions by 4. (actual multipliers vary based on train mean and statistical expectation and can be seen in the notebook [here][2]).

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F1723677%2Fb7014baf8fa77703d2a6955f33be2dd9%2Fpot.png?generation=1606792283964252&alt=media)

# Post Process Improves Public LB 0.00011
The above post process improves public LB by 0.00011. It is not tuned to public test dataset specifically. If our models are predicting any dataset that has a distribution different than train dataset, then our post process will improve log loss. Unfortunately, private dataset is similar to train and our post process hurts our private LB by 0.00008 (The distribution of test dataset is explained [here][8])

# Thank you Kaggle
Thank you everyone for posting so many interesting notebooks and discussions. I learned so many new ways from the community and my teammates to build models for tabular data such as TabNet, DeepInsight EffNet, Transfer Learning, Residual MLPs. I learned new feature engineering techniques using Autoencoding, PCA, ICA, Factor Analysis, FeatureAgglomeration, KernelPCA, Quantile Transformer, and many others! This has been a great competition!   
  
We posted our final submission notebook [here][2]. Our TabNet code that scores LB 1830 [here][6]. Our DAE that scores LB 1830 [here][4]. Our EffNet code that scores LB 1840 with 4 seeds [here][5]. And our MX10 that scores LB 1842 [here][7]

[1]: https://www.kaggle.com/c/lish-moa/discussion/195195
[2]: https://www.kaggle.com/cdeotte/3rd-place-public-lb-1805/
[3]: https://rapids.ai/start.html
[4]: https://www.kaggle.com/c/lish-moa/discussion/200680
[5]: https://www.kaggle.com/ajinomoto132/efficientnet-swish-augmentation-training
[6]: https://www.kaggle.com/intwzt/inference-tabnet-1830
[7]: https://www.kaggle.com/intwzt/updated-inference-final-mx10-transfer
[8]: https://www.kaggle.com/c/lish-moa/discussion/200832