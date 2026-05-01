# Our approach [4th place]

- **Author:** Pavel Ostyakov
- **Date:** 2018-01-17T16:10:05.720Z
- **Topic ID:** 47674
- **URL:** https://www.kaggle.com/competitions/tensorflow-speech-recognition-challenge/discussion/47674

**GitHub links found:**
- https://github.com/heyt0ny/TensorFlow-Speech-Recognition-Challenge-Solution

---

First of all, thanks to all participants and congratulations to the winners!

I’ll describe my approach and our final solution. My colleagues will provide more details about their techniques and tricks as well.

I started to participate in this competition three weeks ago. It was enough for training many different models and building an ensemble.

I splitted train dataset on 10 folds by speaker_id and generated 6000 silence files using background noise files provided by organizers. Next 1,5 weeks I was training different neural networks.

Almost all of my models have VGG-like and ResNet-like architecture. I just used different number of layers and different number of filters on convolutional layers. Also, I used different types of .wav preprocessing:

 - FFT
 - MFCC
 - Mel spectogram
 - Chroma fft
 - Tempogram
 - Raw 16000-dimensional vector

My CNNs were trained using disbalanced dataset. It was okay because I did not want to use these models as is. I also trained several RNNs to increase diversity in an ensemble. For augmentation I used:

 - Pitch shift
 - Time stretch
 - Time shift
 - Random noise

Next, for each fold I extracted predictions from each model. I did not apply softmax at the outputs to keep more information about predictions. Then, I trained xgboost on class-balanced data and got #11 place.

It was time to merge with other participants :) We merged with Aleksey, Giba, Dmytro and feels_g00d_man. The next challenge was to merge our solutions. Averaging best submissions did not work and did not improve our place at leaderboard.

We combined all L1 models and created one big csv file. It was passed to many different L2 models:

 - XGBoost
 - LGBM
 - Catboost
 - Simple neural networks
 - Random forest
 - Extra trees
 - Adaboost
 - kNN
 - etc.

I tried almost everything :) Special like to LGBM because this implementation of gradient boosting is very-very fast. XGBoost needs ~8 hours for training 10 folds on GPU and ~14 hours on CPU while LGBM needs only 15 minutes on CPU!

Next, I used weighted geometric mean of L2 models (thus, it was very simple L3 model).
To find optimal weights I built a simple neural network with custom regularizer (all weights &gt;= 0 and the sum of weights is equal to 1).


**SILENCE TRICK**

It was very interesting to work with silence because we didn’t have train examples for this class. I found a very simple way for increasing LB score. Let’s look at the test predictions and their probabilities and sort them by confidence (maximal probability). Next, let’s select top K samples with the lowest confidence (I used K=10000) and compute power_level = np.max(librosa.feature.melspectrogram). Then, let’s interpret all selected samples with power_level &lt; L (I used L=1) as silence. This simple trick allows to increase LB score on ~0.005

After some time, we have replaced this trick with a separate silence/no-silence model trained using semi-supervised approach. It slightly increased our score (+0.001 on private LB).


**UNKNOWN TRICK**

Since test set contains unknown unknowns we needed to find a way to work with such samples. feels_g00d_man found a very interesting method to do it. His approach described below.

**OVERALL**

The test dataset was very strange and we could not find a way how to validate our models. CV score did not correlate with public LB. Usually, increasing CV score was leading to decreasing LB score and it was annoying. Also, the hardest problem was how to select 3 final submissions. We expected a big shake-up and I was pleasantly surprised when I saw private LB. For final submissions we selected the best submit based on public LB, mode blend of 16 different submissions and one submit with a large number of unknowns in predictions. Our best public submit is our best private as well. 

Thanks to the organizers, it was a very interesting competition for me because I have never worked with speech data and because of challenge with silence and unknown words :)

I also want to thank all my teammates, it was very cool to work with such great data scientists!

See you in other competitions :)

**feels_g00d_man's comment**

&gt; 
I teamed up with guys right before the merger deadline. So my initial solution was to train around 10 models on all 31 classes using only spectrograms on 5 folds with TTA and stack them with L2 xgboost. After teaming up I was focusing on training L1 models in our big ensemble. Also I trained separate model for unknown unknowns by generating "double words" and we replaced unknown unknowns from this model in our final ensembles (that gave 0.24 boost on private LB).
I pushed source code, described approach and "double words" on https://github.com/heyt0ny/TensorFlow-Speech-Recognition-Challenge-Solution

![Double words][1]

  [1]: https://i.imgur.com/yeh7Sh7.png