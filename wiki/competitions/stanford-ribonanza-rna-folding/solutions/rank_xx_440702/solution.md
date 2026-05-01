# The best single model

- **Author:** Iafoss
- **Date:** 2023-09-15T21:36:55.630Z
- **Topic ID:** 440702
- **URL:** https://www.kaggle.com/competitions/stanford-ribonanza-rna-folding/discussion/440702
---

I'm starting a traditional competition topic on the best model.

LB **0.14895**, CV 0.12516 (simple 4 fold split, single fold) <- use only train_data.csv with longer training and a slight modification of the model (transformer-based setup) and training pipeline from [my starter notebook](https://www.kaggle.com/code/iafoss/rna-starter-0-186-lb). 

While the simple CV correlates really well with public LB, keep in mind that private LB has a different sequence length distribution, and relying on simple CV/public LB may cause a strong shakeup. Also, be aware of sequence similarity in your CV split...