# 6th-place solution: Single Multi-task LSTM

- **Author:** Leon
- **Date:** 2021-11-04T02:57:07.083Z
- **Topic ID:** 285282
- **URL:** https://www.kaggle.com/competitions/ventilator-pressure-prediction/discussion/285282
---

Firstly thanks a lot to my teammates and the great kaggle community, to all people who keep sharing, we have all learned a lot during this competition. Every competitor is worthy of respect. 

At the same time, congratulations to my teammates @mahluo for becoming GM, @yzheng21 and me for becoming Masters.

Our solution consists of two main parts:
1. Simple features and LSTM models
2. Boost performance by neighbours and multi-task learning

## **Features**

We found that too many features and normalization do not bring improvement. So we used the following features without normalization:

raw_features, u_in_cumsum, u_in_log, diff1-4 of [time_step, u_in, u_in_log]

## **Model and Training**

Our model is very simple:

- nn.LSTM(input_dim, 512, batch_first=True, bidirectional=True, num_layers=4, dropout=0.1)
- Initialization (https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/276568)
- batch_size 128, large batch is faster but poor performance
- AdamW, lr 3e-4, epoch 280 with CosineAnnealingWarmRestarts (After using the two tricks mentioned below, the convergence speed is greatly accelerated, 280 is enough)

​              ![](https://i.ibb.co/HgmvrVK/om5-ZDj-pkrp0-JOFWGSWDng.png)
## **Neighbours**

This wonderful idea comes from @hengck23: https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/280356. Our method is similar to this picture, but not exactly the same.

​                 ![img](https://i.ibb.co/vLzFZ4V/Selection-999-186.png)        

#### **how to find nearest neighbours**

1. Group by R, C
2. Sort by MAE of u_in (Knn is not used and time_steps are not considered, which needs to be improved)

#### **how to** **use it for training**

1. Randomly select one from TOP5 neighbours in training set
2. Add neighbour's uin, uin_diff1-2, pressure,  pressure_diff1-2, neighbour_uin-self_uin to the features

#### **how to** **use it for testing(TTA)**

1. Select 1-5 respectively from TOP5 neighbours in training set
2. Add neighbour's uin, uin_diff1-2, pressure,  pressure_diff1-2, neighbour_uin-self_uin to the features
3. Use the 5 results for ensemble

## **Multi-task**


We found that adding multi-targets is beneficial to speed up convergence and improve performance. (As they mentioned, uin can be calculated from pressure, pressure_diff, ... . We did not think of reverse engineering, but chose to predict them directly)
We mainly used these four additional targets:

- diff of pressure
- diff2 of pressure
- pressure - neighbour's pressure
- classification label (950 classes)

In training, we give their loss the same weight, except that the classification ce loss is too large, whose weight is adjusted to 0.025. 

In inference, we only take the output of pressure, the others are not used.

## **Others**

- Good correlation between cv and lb, both public and private

20 folds at first, cv 120, lb 0.1040. 

Full data with 30+ seeds at last, lb 0.0999.

- Pseudo-label training, only had time to train 14 models, lb0.0998