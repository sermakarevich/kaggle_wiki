# 3rd Place Solution Overview

- **Author:** Bojan Tunguz
- **Date:** 2018-03-22T22:09:25.037Z
- **Topic ID:** 52762
- **URL:** https://www.kaggle.com/competitions/jigsaw-toxic-comment-classification-challenge/discussion/52762
---

Here is a very brief general overview of our model(s). We don’t go too deep into the technical details for several reasons: the most technically interesting model(s) have already been covered in [Alex’s post][1], most others are pretty straightforward variations on the themes seen in the kernels, and we’ll probably write a longer “official” Kaggle post soon, where we will likely go into some more detail about our model(s). 


**Bojan’s Submodel:**

I have done my usual “kitchen sink” approach to this competition - tried out several different feature engineering approaches, algorithms, embeddings, etc. Most of these were very similar to the stuff that has been posted in the kernels - simple word preprocessing, word and character tokenization, use of LogisticRegression, GRUs, LSTMs, etc. Offline I tried to push that talkingdata’s LR script even more than in my Kaggle kernel. With just stacking, different choices of n-gram and total feature length, metafeature interaction terms, and several stacking layers (I think I managed to get to the 4th layer), I was able to get close to 0.9810 on public LB. I blended this with with several GRU and LSTM neural nets, and managed to get a score of 0.9870 on public LB/ 0.9865 on private. My models include:

- 1-6 char and 1-4 word different tf-idf vectorizations with Logistic Regression
- 100-300 word length and 100-300 vector size embeddings using glove and fasttext 
- 64-200 length GRU, LSTM and GRU + CNN network architectures
- One of my models included two additional language translations, but, alas, I did not pursue this too far.


**Andre’s Submodel:**

Andre used essentially three different models: A two-bidirectional-GRU-layer neural net, a two-bidirectional-LSTM-layer neural net, and an XGBoost model that was trained on about 100 “analytical” features - various features that were constructed using the statistics of the words and characters in the text. Andre also used his own set of preprocessing/language normalization rules. Each model was averaged over many seeds, and the final blend of these three models scored 0.9870 at the public LB.

When Andre and I joined forces, we were hoping for a small boost from our blended model. To our surprise, blending our models got us to 0.9876 on the public leaderboard. That was one of my first hints that blending different approaches and solutions can be very effective in this competition. That blend still managed to get 0.9874 on private leaderboard. 


**Ryan and Alex Submodel** 

Ryan and Alex did a very extensive amount of feature engineering, text normalizations, and embeddings, which resulted in that awesome single 0.9872 model that [Alex talked about in his post][2]. Ryan also talked a bit more about what they were doing with various models in [his post][3]. Their models were the main backbone of our final model. With stacking several of their models they managed to get to 0.9878 on public LB. Their main three models were:

- Bidirectional two level model with LSTM as the first layer and GRU as the second layer with concatenated facebook fasttest and glove twitter vectors
- Char model with the same architecture as the word model (different hyperparameters though)
- Attention model. This model used weighted attention layer from DeepMoji project. It calculates weighted attention on input word sequence and also calculated it on input sequence after a few convolutions.

Other models that they used:

- Tfidf model
- Model based on their own trained fasttext vectors on wikipedia comment corpus.
- Vowpal Wabbit model

After merging, we worked on several different stacked and blended models, using between 20 and 35 submodels for stacking, and up to 20 total different L1 and L2 models for blending. We used 10-fold CV scheme for stacking and blending. Unfortunately, none of our stacking or blending solutions were able to break through the elusive 0.9880 barrier, but were getting frustratingly close to it. 


**The Final Model**

The final model was a blend of our various solutions. We combined the following three components:

- A blend of our best scoring stacking and locally blending solutions, all of which scored about 0.9879 on public leaderboard, and in 0.99270-0.99308 on local CV. This component was 60% of our final solution.
- Bojan’s best individual blend. About 20% of the final blend.
- Andre’s best individual blend. About 20% of the final blend.

We then set 1240 non-English comments to 0. This improved our blend slightly. The final blend scored 0.9881 on public leaderboard and 0.9880 on private. It was very rewarding to see that this blend was very reasonable and it hardly changed after the shakeup. I guess my blending skills are not that bad after all. :)

So what about “Adversarial Autoencoder”? Why did you guys call yourself that?

Good question. We wanted to rename the team “Generative Adversarial Denoising Autoencoder”, but that name was too long and wouldn’t fit in its entirety on Kaggle’s leaderboard. 

So did you actually end up using the said Generative Adversarial Denoising Autoencoder?

No. We just thought it was a cool name. And would throw people off. It was a joke. There are a lot of really pretentious people in Machine Learning, and a simple name like “Blend of Blends of Blends” seems to be too beneath their lofty intellectual mindset. 

“Generative Adversarial Denoising Autoencoder” is also a great term to toss around in a job interview. If someone asks you, for instance, how would you deal with imbalanced dataset, just say “I’d use a Generative Adversarial Denoising Autoencoder”. Missing data? Generative Adversarial Denoising Autoencoder. Dimensionality reduction? Yup, you’ve guessed it - Generative Adversarial Denoising Autoencoder! Try it! It really works!


  [1]: https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge/discussion/52644
  [2]: https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge/discussion/52644
  [3]: https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge/discussion/52692