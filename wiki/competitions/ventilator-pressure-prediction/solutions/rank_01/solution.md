# Single Model Transformer - LB 0.112 - Gold Medal

- **Author:** Chris Deotte
- **Date:** 2021-11-04T02:36:00.213Z
- **Topic ID:** 285277
- **URL:** https://www.kaggle.com/competitions/ventilator-pressure-prediction/discussion/285277
---

Our team has published our Gold winning solution [here][3] (which involves many exciting models). Below is one of our strong single models.

# Attention is All You Need!

["Attention is All You Need"][2] revolutionized sequential data models.

# Single Transformer Model - CV 0.133 LB 0.112

There has **not** been many public notebooks about **transformers**, so we would like to publish a strong TensorFlow transformer notebook [here][1]. It achieves CV 0.133 and LB 0.112 (when inferring on 32 folds using 100% train data each fold). This is a gold single model!

# Transformers

This notebook uses only encoder layers. We experimented with decoder layers and feeding decoder layers OOF predictions, but using only encoder layers (without OOF) worked best.

![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Nov-2021/attention.png)

# Starter Notebook

We published a TensorFlow transformer starter notebook [here][1]

[1]: https://www.kaggle.com/cdeotte/tensorflow-transformer-0-140/
[2]: https://arxiv.org/abs/1706.03762
[3]: https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/285435