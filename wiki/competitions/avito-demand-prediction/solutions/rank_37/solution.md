# 37th place solution

- **Author:** Dmytro Danevskyi
- **Date:** 2018-06-28T06:59:50.877Z
- **Topic ID:** 59899
- **URL:** https://www.kaggle.com/competitions/avito-demand-prediction/discussion/59899
---

First of all, congratulations to all the winners, especially solo gold winners! 

I would also like to thank my team members @cutlass90 and @yaroshevskiy for your invaluable contribution to our solution!

Now I will briefly describe our approach. We didn't use sophisticated feature engineering nor complicated neural network based models. Our main model is a fairly simple lgbm with a handful of hand-engineered features and some metafeatures coming from the other models.

Hand-engineered features:

 - Price aggregations: mean, median, var, min/max over the groups of categorical features (approximately 100 features in total). After joining these aggregations to the main dataframe we divided all these features on the price of the item to get some sort of relative price compared to the average price on the market (responsible for approx. 0.0004 improvement).
 - Number of unique users in each city, region + category_name
 - Text features: length, word count, number of uppercase/special symbols/punctuation vs length, number of stopwords vs word count
 - n/a features: separate boolean columns for price/image missing (gave 0.0001 improvement)
 - Average days active per category/city/param_1 calculated from periods data

Metafeatures:

- RNNs (BiGRU + pool/attention) over title/description with trainable embeddings
- Same networks with pretrained fasttext embeddings (Wikipedia). It seems that training own fasttext model on active data could be a good idea, we didn't do it though.
- Sparse feedforward NN on top of Tfidf features + categorical/numerical features (responsible for approx. 0.0008 improvement). The model is very simple: sparse matrix multiplication on tfidf matrix -&gt; concatenate with categorical embeddings + numerical features -&gt; 2-3 dense layers with PReLU and Dropout -&gt; sigmoid (we observed cross-entropy works slightly better than RMSE as an objective)
- Finetuned resnet34 with ImageNet weights. We used predicts from two checkpoints (2nd and 3rd epoch). The former was a bit underfitted and the latter was a bit overfitted. Together they formed two good metafeatures responsible for approx. 0.001 improvement.
- Simple feedforward neural network on top of the hidden state of a denoising autoencoder. The autoencoder was trained on train/test active data in the similar fashion described in [this][1] fantastic thread. We didn't have enough time to optimize the parameters of the autoencoder, but finally we got around 0.0002 improvement from it.
- CNN for images + RNN for texts model. It wasn't properly optimized but gave a nice improvement of 0.0002.

We also trained a bunch of other models that didn't work well such as FM-like neural network and Transformer-like model (from Attention Is All You Need paper).

We trained a simple neural network on active data to estimate price and number of active days (gave approx. 0.0003 improvement).

The final model is a simple blend of several trained boosted trees on slightly different feature sets.

Once again, thank all the competitors for your work and fruitful discussions! We hope to learn a lot exploring the winning solutions. See you next time!



  [1]: https://www.kaggle.com/c/porto-seguro-safe-driver-prediction/discussion/44629