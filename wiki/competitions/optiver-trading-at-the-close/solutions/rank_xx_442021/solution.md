# Volatility Matters. What worked and what didn't work on the last Optiver Competition.

- **Author:** Marília Prata
- **Date:** 2023-09-21T02:37:34.517Z
- **Topic ID:** 442021
- **URL:** https://www.kaggle.com/competitions/optiver-trading-at-the-close/discussion/442021
---

#Volatility Matters

Global Market Volatility Hurts Everyone. Trade Law Can Help. 

By Jeffrey Kucik on March 23, 2023

"Economists have recognized trade volatility’s dangers for decades. Unexpected trade shocks—to imports or exports—can harm all levels of the market. For countries, volatility drives up government budget deficits, amplifies business cycles, and deters inward investment. Sustained volatility can be so toxic that it reduces long-term growth."

"All those “macro” effects matter for workers. Firms in traded industries rely on predictability to make business decisions. Yet, market shocks complicate economic planning."

"Some market shocks are impossible to prevent. However, political unrest and war also contribute to instability. Seemingly isolated domestic conflicts can generate instability that radiates outward through the marketplace to business partners around the world."

"The most common cause of trade volatility is policy volatility. For example, when countries introduce new protectionist barriers, they disrupt trade relations in ways that may generate more volatility, not less."

"Volatility will never disappear entirely from the marketplace, and countries need domestic policy solutions to address free trade’s uneven impact on local communities. But, while social safety nets at home might help extinguish the fires volatility lights, effective trade rules can prevent the match from ever being struck."

https://www.wilsoncenter.org/article/global-market-volatility-hurts-everyone-trade-law-can-help

#The "Magic" according to Resistance0108

Make aggregated features within time_id & stock_id groups more wisely

Capture relation between stocks

Use NN instead of LGB (CNN, LSTM etc. "But I'm sceptic to use LSTM because I think 10 min data is not sufficient to predict next 10 min volatility.")

https://www.kaggle.com/competitions/optiver-realized-volatility-prediction/discussion/256356

#What didn't work on the last Optiver Competition:

By Yirun Zhang 

On Feature Engineering:

Advanced Realized Volatility and Quarticity features; KMeans + PCA features; Microstructural features for HFT such as Volume synchronized probability of informed trading, Hasbrouck's flow, Hasbrouck's lands, Amihuds Lamda, Kyle’s Lamda, Becker Parkinson volatility, Corwin Shultz spread, etc. Median, Median Absolute Deviation, Entropy, skewness, kurtosis of original features Ranking features in each time id.;;Exponential decay RV;; RV feature calculated by optimising the number of seconds in the bucket (or percentage of length) considered for calculating the RV value for each stock;

On Modelling:

Stacking; Tabular Transformer Autoencoder + NN/Ridge Regression; AE-MLP, ResDTNet, NODE, GrowNet, and lots of fancy NN model architectures; RNN, CNN, Transformer models on time-span aggregated features or raw book features (special case); Training separate model for each stock id.SVM, KNN, XGB, HGB (Sklearn); Post-processing by shifting mean and std of prediction; Removing outlier time_ids by isolation forest trained on the feature importance of each time id. Adding Dropout or Gaussian noise after the input layer of NN.

By Leo(calibrator):

Feature Engineering: Feature selection: Filtering methods; sklearn's VarianceThreshold; sklearn's mutual_info_regression; sklearn's f_regression; BorutaShap (too computational expensive) Catboost builtin method; Wrapper methods (CV improved a little, LB worsened); Forward/backward sequential selection by mlxtend; Embedding methods: (these worked when including too many noise features, but they didn't lead to the best result);LASSO MLP with L1 regularization on the first dense layer;

Modelling or Training:

Traditional econometrics models: HAR-RV and HAR-RV-J, etc.; Data augmentation: At each epoch, randomly select a subset of stock_ids/time_ids for aggregation.; Each stock has its own emsembling weights.; Semi-supervised learning; Directly add prediction to test set, then retrain; 300-sec model.

https://www.kaggle.com/competitions/optiver-realized-volatility-prediction/discussion/275466