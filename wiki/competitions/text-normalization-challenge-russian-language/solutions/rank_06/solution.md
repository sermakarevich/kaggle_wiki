# 6th Place Solution: Differentiable Neural Computers

- **Author:** SubhojeetPramanik
- **Date:** 2017-11-21T13:01:52.457Z
- **Topic ID:** 43926
- **URL:** https://www.kaggle.com/competitions/text-normalization-challenge-russian-language/discussion/43926
---

This was my first Kaggle attempt so I wanted to share my solution and get some suggestions. 
The approach that my team used was to train to seq2seq model using a memory augmented neural network.  

The model had two layers:

1. The XGBoost Layer : The only job of this layer was to: given a word and 2 context words to the left and right, classify whether the word needs to be changed or not. If the word is classified as changed it is passed to the second layer.

2. The Seq2seq Layer: The Seq2seq layer used a memory augmented neural network as its core architecture. The model takes as input a sequence of characters, same as in the seq2seq approach of (https://arxiv.org/ftp/arxiv/papers/1611/1611.00068.pdf) and outputs the normalized words one by one.

The model used Tensorflow and was trained for 4 epochs on Tesla K80 Google Cloud GPU using the Google Free Tier. We could not complete the hyper parameter optimization for the seq2seq Layer due to unavailability of resources, which is probably the reason we dropped from 3rd position in public to 6th position in private leader-board. We had to use the exact same parameters as specified in the original research paper. 