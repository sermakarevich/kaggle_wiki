# Summary of My Experiments

- **Author:** Yirun Zhang
- **Date:** 2020-12-18T14:36:10.277Z
- **Topic ID:** 205112
- **URL:** https://www.kaggle.com/competitions/jane-street-market-prediction/discussion/205112
---

In this competition, I have done a few experiments and published several notebooks. Since the competition has already started for one month, it is a good time to make a summary of my contributions here. Hope this would help a little bit for those newly joined competitors.

1. [Jane Street: FFill XGBoost PurgedTimeSeriesCV][1]: In this notebook, I've trained an XGBoost model. I have tried the forward-filling method for filling in the NaN values (i.e., the first NaN values are filled with zeros and the later NaN values are filled with the latest valid values) instead of using an outlier value such as -999 or mean values. This would keep the continuity of time-series. I also used the purged time-series group KFold cross-validation (CV) method for hyperparameter optimisation. The final model is trained on the entire train set. In the latest version, I have tried seed blending.

2. [Jane Street: Neural Network Starter][2]: A neural network starter notebook is proposed here. Since the public LB score of this notebook is too high, I have temporarily stopped updating it. The detailed explanations of the model are already posted in [Neural Network Training Tips Sharing][3]. 

**Caution:** The GroupCV method used in the notebook is dangerous since it may incur time leakage. Please use Purged Time Series CV for better CV-LB correlation.

3. [Jane Street: Deep Reinforcement Learning Approach][4]: I've also tried to implement a deep Q-network based reinforcement learning method, but the initial result looks poor. Reinforcement Learning (RL) algorithms are usually used when the ground-truth labels are hard to generate. Instead, it uses rewards to train models. I think this property would be helpful in real market applications since we may not always be able to get the optimal trading signal by ourselves. But in this competition, we can get the optimal actions easily and train supervised model, so RL is not that necessary.

4. [Jane Street: 🔥Transformer🔥 Baseline [INFERENCE]][5]: I have proposed an end-to-end training and inference pipeline for sequential models in this notebook and made the Transformer model as an example. The main idea is to consider previous samples along with the current samples to predict the current action. Generally, we can also use the Recurrent Neural Networks (RNNs) for modelling.

5. [Jane Street: Super Fast Utility Score Function][6] and [Optimise Speed of Filling-NaN Function][7] are two speed-optimisation notebooks. The related discussion topics are posted in [Utility Score Functions Comparison][8] and [Fillna Methods Comparison][9]. A fast utility score function is useful if you want to optimise the decision threshold based on out-of-fold (OOF) or validation predictions whilst a fast Fillna method can significantly accelerate the inference speed and make your models meet the inference time constraint.

**To Be Continued…**

[1]: https://www.kaggle.com/gogo827jz/jane-street-ffill-xgboost-purgedtimeseriescv
[2]: https://www.kaggle.com/gogo827jz/jane-street-neural-network-starter
[3]: https://www.kaggle.com/c/jane-street-market-prediction/discussion/202081
[4]: https://www.kaggle.com/gogo827jz/jane-street-deep-reinforcement-learning-approach
[5]: https://www.kaggle.com/gogo827jz/jane-street-transformer-baseline-inference
[6]: https://www.kaggle.com/gogo827jz/jane-street-super-fast-utility-score-function
[7]: https://www.kaggle.com/gogo827jz/optimise-speed-of-filling-nan-function
[8]: https://www.kaggle.com/c/jane-street-market-prediction/discussion/201257
[9]: https://www.kaggle.com/c/jane-street-market-prediction/discussion/201302