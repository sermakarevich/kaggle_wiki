# 5th Place Solution

- **Author:** InnerVoice
- **Date:** 2023-06-10T16:18:59.117Z
- **Topic ID:** 416298
- **URL:** https://www.kaggle.com/competitions/tlvmc-parkinsons-freezing-gait-prediction/discussion/416298
---

I have entered quite late in the competition and my first submission is just 5 days before the competition deadline. I feel a bit lucky as initial model architecture selection has resulted in good score. 

I started this competition as competition data is time series and it is provide possibility to model the objective in many possible ways, 1D U-Net, Transformer based model, Spectrogram based modelling,  WaveNet and many more. 
I also feel that once involved then you go through the winning solutions and learn so many things.

As I have limited time I started with model that was used previously in IonSwitching competition, Wavenet + GRU (Wavenet). The competition had similar point wise prediction requirement.
**Single 5 Fold model** with Binary Focal Loss scored 0.42 on private leaderboard, 0.48 on public leaderboard but I had not selected it as it socre lower on local CV setup.

https://www.kaggle.com/code/adityakumarsinha/wavenet-subm-focal-v1?scriptVersionId=132385797

I have used both defog and tDCS fog ( resampled at 100 Hz) data for training the models. 
For training the series is divided in multiple windows of size 2000 with overlap of 500. For single epoch I randomly chose one window for tDCS fog data and 4 windows for defog data. Interestingly when I sampled defog data with Validation column set as True the local CV score was lower so I sticked to do training with complete data.

While inference the series is divided into segment of length 20000 and then predicted. In my local CV setup and public result I found that score is higher for longer time series so based on experiment I used 20000 and 16000 segment size, it means most of the complete tDCS series is predicted at once.

Now i like to mention two interesting thing happened to me:
1. I exhausted my Kaggle GPU quota, so last 3-4 submission I have used to OpenVino for CPU based inferencing.  (Thanks for inferencing notebooks of BirdClef competition). This limitation also hindered me to try more complex models and prediction techniques (prediction on sliding window and then aggregating). 
So I request Kaggle to reserve some GPU quota only for submission purpose. 
2. I have done 1 pre training on dailiy living with target of predicting next element in the series and used the weights to do normal training. I found that even though  local cv score is lower for this model but its ensemble with improved competition metrics a lot for both local CV and public leader board but not so with private leaderboard and thus drop in my ranking on private leader board 😔

Both of my final submission scored **0.389** on the private leader board  and its an ensemble that  included the model I mentioned in point 2 and it was definitely over-fitting o on public leaderboard.


In the end thanks for the competition organizer to provide interesting dataset which will ultimately help people with Parkinson disease.

This is my first individual Gold Medal and I am still "in the money" rank, so ultimately feeling good and excited.



