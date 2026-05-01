# NN with no feature engineering (get 5.34X)

- **Author:** Nima Shahbazi
- **Date:** 2023-12-21T00:09:07.220Z
- **Topic ID:** 462639
- **URL:** https://www.kaggle.com/competitions/optiver-trading-at-the-close/discussion/462639

**GitHub links found:**
- https://github.com/nimashahbazi/optiver-trading-close

---

The competition is entering its final stages, and it's time to delve into some insights about neural network models. Due to popular demand in kaggle discussion, I'm sharing two NN models here. The first is an LSTM model and the second, a ConvNet. Interestingly, with the LSTM or Covnet, you can achieve a score of 5.3505 (even reach 5.348X) without any feature engineering.

Using either ConvNet or LSTM can yield a score of 5.3439 just by incorporating a couple of imbalance features. I've included both notebooks for your review.

These models can be further enhanced with additional features (like global stock stats) and optimization to reach a score in the range of 5.33X. They blend well with tree models and have the potential to reduce the LB score by more than 0.01.

An important aspect of the ConvNet structure is the use of residual connections, which significantly boosts the performance.

You can find these models on Kaggle. Here are the links for the LSTM and ConvNet models:

Convnet: 
https://www.kaggle.com/code/nimashahbazi/optiver-conv-just-imb-inference-cleanup

LSTM:
https://www.kaggle.com/code/nimashahbazi/optiver-no-fe-lstm-inference-cleanup

Additionally, you can explore more in the provided repository.

https://github.com/nimashahbazi/optiver-trading-close
