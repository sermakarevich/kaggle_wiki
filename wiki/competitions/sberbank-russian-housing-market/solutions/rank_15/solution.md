# 15th place solution

- **Author:** DanilaSavenkov
- **Date:** 2017-07-03T20:09:30.293Z
- **Topic ID:** 35700
- **URL:** https://www.kaggle.com/competitions/sberbank-russian-housing-market/discussion/35700

**GitHub links found:**
- https://github.com/Danila89/sberbank_kaggle

---

My final submit was an average of three models. Two of them I've made myself (weights 0.58 and 0.16) and the third is my version of one of the public kernels (weight 0.26): https://www.kaggle.com/aharless/latest-iteration-in-this-silly-game/code. 
You can access to all notebooks here: https://github.com/Danila89/sberbank_kaggle. I will describe ideas I found and utilized in my solution.

1. I made separate models for Investment and OwnerOccupier. The Owner model was fitted on the product_type=='OwnerOccupier' train subset and was used to predict product_type=='OwnerOccupier' test subset. The Investment model was fitted on the entire train dataset and was used to predict product_type=='Investment' test subset. Now it seems that may be I should have fitted Investment model on product_type=='Investment' train subset (see https://www.kaggle.com/c/sberbank-russian-housing-market/discussion/35539), but it had given lower Public score and I gave up with this. The separate approach is used in model_1_price_per_meter.ipynb and in model_2_price.ipynb and gives 74% of the final submission.
2. I fitted price per square meter (price_doc/full_sq) with my first model (model_1_price_per_meter.ipynb, weight=0.58). Price per meter is a better target because it is a common measure of the flat's quality, average price per meter is common measure of the sub_area expensiveness, if averaged within a city or a country it could be a macroeconomic factor as well, etc. Finally it is much more correlated with our features (see https://www.kaggle.com/daniel89/may-be-price-doc-full-sq-is-a-better-target). In this dataset we had some issues with full_sq feature both in train and in test. We had a lot of zero or unlikely small full_sq. It was very important to filter that before calculating price per meter, I've struggled with this for some time.
3. I found that predictions of models based on price and ones based on price per meter are different enough and are good for averaging. My second model (model_2_price.ipynb, weight=0.16) is almost the same as the first model, but fits price_doc. The third model is predicting price_doc as well.
4. I have had a huge trouble with cross-validation. Bravo for those who managed to overcome this (see https://www.kaggle.com/c/sberbank-russian-housing-market/discussion/35684), I did not. Instead I decided to average across many-many estimators that were in many cases overfitted. In the first model I'm averaging 400 xgboosts, in the second – 100. The typical standard deviation for the price prediction for a particular apartment by these 400 xgboosts was roughly 3e5 which I feel is very high. It seems that it is like Random Forest approach where you do not tune the trees, but average across many of them. Here xgboosts were the trees ;)
5. I didn't have any success in solving the 'time-series' part of the problem. My models do not use macro at all (except the model_3 which is from public kernels). Instead I use the thing almost everybody used – the quarter scaling coefficients (I took them here https://www.kaggle.com/aharless/exercising-the-exorcism).
6. My models use cleaned data, the cleaning was made by this script: https://www.kaggle.com/keremt/very-extensive-cleaning-by-sberbank-discussions.

Thank you colleagues for sharing ideas, collaboration and interesting competition.
Any comments, questions and suggestions appreciated.
