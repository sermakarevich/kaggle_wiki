# Public 2nd/Private 560th (Private 0.01609 Silver Solution)

- **Author:** Yirun Zhang
- **Date:** 2020-11-30T03:50:47.900Z
- **Topic ID:** 200338
- **URL:** https://www.kaggle.com/competitions/lish-moa/discussion/200338
---

Unfortunately, I haven't selected my best submissions. In the next few days, I would like to explain my best solution (Public 0.01805/Private 0.01609) which is in the silver range. The inference notebook has already been released in [Multi-Label PBestPre Inference + GrowNet + PL][1] and a quick model pipeline as follows:
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3177784%2F5a1ce5fb88f46a28e9d930dcf2b211ca%2FModels.png?generation=1606783349473124&alt=media).

**Feature Engineering:**

1. QuantileTransformer (or GaussRank)
2. PCA features for genes and cells
3. VarianceThreshold

**Models:**
1. Three MLP models with different number of layers and hyperparameters
2. 2-layer-192-unit GrowNet without dropout
3. TabNet with categorical embedding, pre-trained with 2e-2 learning rate and finetune with 1e-4 learning rate

**Optimiser Options:**
1. Label Smoothing 0.0008
2. AdamW with weight decay 1e-5
3. Reduce Learning Rate on Plateau

**Ensembling:**
I first train my models on 3-seed-5-fold Chris's cross-validation (CV) method and optimise the blending weight for each mode based on the out-of-fold (OOF). Then I re-train the models using 3-seed-7-fold Multi-Label Stratified CV from scratch and use the optimised weights for blending.

**Post Processing:**
I transfer confident samples to binary labels by Low Threshold and High Threshold. Specifically, if the predictions of all 206 labels of a sample are either lower than the Low Threshold or higher than the High Threshold, I transfer that sample.

**Pseudo Labelling:**
I use another model pipeline to generate pseudo labels. This pipeline gives a public 0.01813 score.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3177784%2F6851b01dbed7036d17f3c2e5fa753f01%2FPL.png?generation=1606791361988648&alt=media)

**Conclusion:**
I have shared and also learnt really a lot in this 3-month competition. Heng has also helped me a lot on model training and other valuable insights. I would like to express my greatest gratitude to all of you and also to Heng and myself. 

I would probably take a rest in the next few months, or maybe keep going-on on other competitions such as [Jane Street Market Prediction][2] because predicting stock sounds interesting and exciting for me.

I am graduating from PhD next year so if you have any job opportunities based in London, United Kingdom, please do not hesitate to contact me through my [LinkedIn][3]. Thank you very much.

[1]: https://www.kaggle.com/gogo827jz/multi-label-pbestpre-inference-grownet-pl?scriptVersionId=47498179
[2]: https://www.kaggle.com/c/jane-street-market-prediction
[3]: https://www.linkedin.com/in/yirun-zhang-a4828875/