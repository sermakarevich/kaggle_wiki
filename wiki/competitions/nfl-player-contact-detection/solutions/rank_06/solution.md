# 6th Place Solution (Qishen & Bo)

- **Author:** Qishen Ha
- **Date:** 2023-03-02T13:05:04.163Z
- **Topic ID:** 391723
- **URL:** https://www.kaggle.com/competitions/nfl-player-contact-detection/discussion/391723
---

Thanks to the organizers and congrats to all the winners and my wonderful teammates @boliu0 @tanakar @ryotayoshinobu 

It is an interesting competition with very rich data types, we can train the model on video, or on table data, or a combination of both.

So I believe it's very likely that each team uses a different approach. That's the biggest thing I'm looking forward to about this competition - because I'll be able to learn a lot of different approachs.

This was also confirmed after we merge the team. When we teamed up with another team ( @tanakar @ryotayoshinobu ) we found that they and I surprisingly used a completely different training pipeline. After spending some time we found that our two pipelines even can hardly borrow ideas from each other. So in the end our choice was to optimize the pipelines individually and finally do a simple average ensemble.

@tanakar @ryotayoshinobu part have already been post here: https://www.kaggle.com/competitions/nfl-player-contact-detection/discussion/391620

Next I'm going to describe our part of solution.

# Summary

We designed a 2-stage pipeline. 

* Stage 1: Single player sequence 2.5D CNN w/ LSTM classification model.
* Stage 2: Player pairs classification model (2.5D CNN and GBDT).

# Stage 1: Single player CNN w/ LSTM

For a single player in one play, crop his boxes from all frames for both 2 views, using helmet bb extend height and width to 5x


![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F448347%2F39f624f6ffab585d65adb434ddb604df%2FScreen%20Shot%202023-03-02%20at%2010.04.04%20PM.png?generation=1677762260999335&alt=media)


This is an example where the top 6 imgs are Endzone and the bottom 6 imgs are Sideline, of the same player.

From left to right, each img is one step (6 frames exactly, we don't do 59.94hz...).

For a single crop, it crop through 5 frames so it's 2.5D CNN

For training 2.5 CNN w/ LSTM, we use seq_len=128.

Which means if a video is more than 128 steps, the rest are dropped. (around 0.2% pos samples  in training data are dropped here.)

The CNN w/ LSTM model take 2 view sequences as input at the same time.

We concat 2 view pairs features after backbone, then feed into LSTM.

The output of this model is:

* `prob_p` : whether the player contact with anyone
* `prob_g` : whether the player on the ground 
 

After stage 1 models (5folds) training done, we predict OOF for all training data. Here we get contact with ground prediction which directly used for submission.

And contact with people prediction for stage 2.

# Stage 2: Player pairs classification

We selected the samples with `prob_p > 0.145`, and matched the pairs of players whose distance between players was less than `1.6` as stage2 training data.

For a single pair, we crop through 9 frames like this ↓

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F448347%2F8d760c85635cac713e19729e5852495b%2FScreen%20Shot%202023-03-02%20at%2010.10.38%20PM.png?generation=1677762664204997&alt=media)

Take two helmet bboxes and find the center point of them, expand height and width then crop out.

We also draw the two bboxes of the player pair on the picture, so that the model knows which player pair is needed when there are many people in the images.

In this way we are able to train 2.5D CNN to obtain the contact prediction between player pairs extracted from stage 1.

As for GBDT, we simple extract some features from `tracking.csv`, nothing special there.

The final CV score of our part is `0.796`

After ensemble with @tanakar @ryotayoshinobu we got CV `0.804`




# Acknowledge

I trained many models in this competition using Z by HP Z8G4 Workstation with dual A6000 GPU as usual, it's stable and never had a problem with the training process. Thanks to Z by HP for sponsoring!

