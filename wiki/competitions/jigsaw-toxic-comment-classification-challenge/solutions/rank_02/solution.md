# 2nd place solution overview

- **Author:** neongen
- **Date:** 2018-03-21T14:11:50.850Z
- **Topic ID:** 52612
- **URL:** https://www.kaggle.com/competitions/jigsaw-toxic-comment-classification-challenge/discussion/52612

**GitHub links found:**
- https://github.com/Hironsan/awesome-embedding-models

---

First of all we would like to thank [Jigsaw][1] and Kaggle for this fascinating NLP Competition and also Congratulations to all the participants from the 1st place to the 4.551st, I am sure we all had a full learning experience! 

**Overview**:
For this competition we built an ensemble of RNN,DPCNN and GBM models in order to achieve the appropriate diversity. The most interesting part of our solution was the neural networks on which we did:

 - train on pre-trained embeddings. (FastText, Glove twitter, BPEmb, Word2Vec, LexVec) 
 - train and test-time augmentation (TTA) using translations to German, French and 
   Spanish and back to English thanks to Pavel Ostyakov’s open contribution. 
 - train on translations to the above languages and using DE, FR, ES
   BPEmb pre-trained  embeddings. 

Train and test time augmentations as well as the non-English embeddings gave as the boost to the second place. I have also to mention that for this competition we used 1 GPU and trained on 5fold CV.

**Ensemble**:
Finally we ended up with about 30 different models of which we took the average. 

Thank you and Happy Kaggling!
  [1]: https://jigsaw.google.com/