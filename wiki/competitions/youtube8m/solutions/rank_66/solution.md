# Simple solution with standard models

- **Author:** Rafael Moraes
- **Date:** 2017-06-04T04:49:30.947Z
- **Topic ID:** 34126
- **URL:** https://www.kaggle.com/competitions/youtube8m/discussion/34126

**GitHub links found:**
- https://github.com/google/youtube-8m

---

First, thank you guys and YouTube for all the interactions we had over this competition, it was exciting to learn many new topics in video classification!

I saw today that some people already shared their solutions with the community, and the models were not much based on the out-of-the-box ones that are in the [YouTube-8M GitHub][1]. So I wanted to share what I used, in order to show that these initial models are already powerful after some tuning.

My model achieved Private LB GAP of 0.81390 (66th in the competition) and it combined predictions from the MoE model, LSTM and a simple neural net with 2 layers:

 - MoE model with moe_num_mixtures=24, trained for ~10 epochs [Private
   LB GAP 0.80498]
 - MoE model with moe_num_mixtures=16, trained for ~10 epochs [Private LB GAP 0.80356]
 - LSTM model with original parameters, trained for ~0.5 epoch [Private LB GAP 0.78781]
 - Neural Network with 2 hidden layers, each with 4716 neurons using ReLU, and sigmoid output [Private LB GAP 0.78689]

The models were combined using the arithmetic mean of the 4 predictions.csv files. And here is some short analysis:

1. It's interesting to note that when using the LSTM model predictions, even when trained only for half an epoch, it boosted the GAP score of the averaged predictions by almost 0.01. I believe this is due to the use of frame-level features, which contain information that was not captured by the other models and maybe it's not present in the video-level features.

2. Using larger MoE models (larger moe_num_mixtures) always increased the GAP, both in the training and test sets, and I believe using even larger ones would prove to be helpful. I only stopped at moe_num_mixtures=24 due to computational limitations.

These models were run on the ML Engine of Google Cloud Platform, using the free trial credits (thanks, Google!).

I hope this is useful in some way to you. And see you in the next competitions!

  [1]: https://github.com/google/youtube-8m