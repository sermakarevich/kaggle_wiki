# part of 9th place (denoising auto-encoder NN)

- **Author:** Dieter
- **Date:** 2019-04-10T09:32:02.760Z
- **Topic ID:** 88740
- **URL:** https://www.kaggle.com/competitions/petfinder-adoption-prediction/discussion/88740
---

First I want to thank petfinder.my for hosting such a challenging competitions. Also thanks to my wonderful teammates @peterhurford @rdizzl3 . Our solution (which we will share in more detail in the coming days) consists mainly of 4 NNs and several XGBs. In our main summary we will also address feature engineering, cv-scheme, post processing, and more details on pretrained image NNs. Here I want to give a first glimpse how the general architecture of our NNs look like. They are all different and quite low correlated but follow the same idea: using denoising auto-encoders for automatic feature engineering as used by @mjahrer in the Porto Seguro’s Safe Driver Prediction and explained [here](https://www.kaggle.com/c/porto-seguro-safe-driver-prediction/discussion/44629#250927) Let me show an illustration of one of our NNs for illustration:

![](https://i.imgur.com/gWDC532.jpg)

The training consists of two stages. 

First train an auto-encoder on train+test to predict the numerical and categorical variables also using text + image. Then in a second stage use the encoder part of that auto encoder to encode your variable and add a classification head. To be more specific:

1. Stage: Training the auto encoder
Use tfidf for feature extraction of text data(sentiment.json  + label.json + description text), one hot encode of categorical and a pretrained image model (we used different ones) to get image features. Concatenate everything in one vector and use several fully connected layers to train the reconstruction of the numerical and categorical features. In that way the auto encode will learn the interactions between features which I think was the most important task in this competition. A nice side effect is, since the auto encoder works unsupervised, you can also leverage from test data. 

2. Stage Training the classifier
Throw away the reconstruction head of the auto encoder you end up with a NN that is able to interpret the given features and their interaction. This now can be used to perform the classification task. One thing (besides many others) that I learned from @mjahrer post was to concatenate the main part of the auto-encoder to leverage even more from its encoding. I also realized since I only trained the auto encoder to reconstruct categorical and numerical features, it might help to again feed the image features to the classification head.

I summary, the main advantage (at least for myself) comparing to other NN architectures, was that an auto encoder was easier to tune to to handle overfitting. If you for example dropout some of the input features for the auto encoder it can practically never overfit, and as a side effect it even learns to reconstruct variables from others. E.g. reconstruct type from image. As mentioned above I will tell more details n our overall summary, but I already wanted to give you a glimpse of what we did.