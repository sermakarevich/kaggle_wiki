# [1st Place] Detailed Solution

- **Author:** start
- **Date:** 2021-06-04T13:49:39.020Z
- **Topic ID:** 243927
- **URL:** https://www.kaggle.com/competitions/birdclef-2021/discussion/243927

**GitHub links found:**
- https://github.com/namakemono/kaggle-birdclef-2021

---

# tl;dr
My teammate @kami634 has already posted a quick version of our solution. Our solution pipeline is composed of three stages and you can overview the stages info here.
https://www.kaggle.com/c/birdclef-2021/discussion/243304
Also, this is an image of our pipeline. (only inference part, so some of the steps including the first stage are omitted.)

![img_name](https://drive.google.com/uc?id=1teMrPuBoKeCEf5fFpxoNpzD4fi1IgyxX)

The complete code used in this competition has been uploaded to the following github. All of the ipynb files there have been confirmed to work properly in the current kaggle notebook environment (2021/6/4).
https://github.com/namakemono/kaggle-birdclef-2021

<br>

# Detailed Solution

The first thing we did when we joined this competition was to find out the percentage of nocalls in train_soundscapes and test_soundscapes. In train_soundscapes, it is easy to find out, and in test_soundscapes (Public LB), it can be found by submitting all lines as nocall. The results were 0.637 for train_soundscapes and 0.54 for Public LB. Similarly, in the 2020 competition, we submitted all lines as nocall as late submission, and the results were 0.577 for Public LB and 0.544 for Private LB. In all cases, the majority of the targets were nocalls, and we speculated that the difference between birdcalls by bird species and the difference between birds singing and nocall might be qualitatively different. That’s why we considered nocall detection and bird identification as separate tasks. This was the origin of the binary nocall detector from melspectrograms(1). Initially, we came up with the flow to use the nocall detector to eliminate nocalls for sure, and then predict some birds with nocall labels disabled for the rest, but this did not work. The next idea was to modify the weak labels when building a multilabel classifier, in other words, multiplying the call probabilities obtained from the nocall detector by the labels of train_short_audio. This worked well.

<br>

Next, we built a multilabel classifier (backbone was resnest) for the melspectrogram as the second stage, but there were following four problems at this stage.

<br>

A. The labels of train_short_audio were weak, so it was not clear whether primary or secondary labeled birds were sounding in each frame.
B. It was possible that the labels itself were wrong.
C. The output was 397-dimensional probability vectors, and the measure of whether some bird was singing or not was unclear.
D. Information before and after the current frame might be meaningful.

<br>

To deal with these problems, we created another table competition by ourselves, using the results of the nocall detector, train_metadata, and time series information before and after the current frame. The procedure for creating this table competition data was as follows:

<br>

Ⅰ. Extract the top N candidates in each frame as rows from the results of the multilabel classifier.
Ⅱ. Among the N candidates, assigned label 1 to the common set with primary or secondary label, and 0 to the others. However, if the output of the nocall detector indicated that the possibilites of birds singing were low, all the candidates were set to 0. This would be the target variable.
Ⅲ. For each candidate, the meta data (time and location information) of the frame and the probabilities that the candidate bird was singing before and after the frame (output of multilabel classifier) were assigned. In addition, more features were added by feature engineering (2), and the table was completed. Then It was analyzed by lightGBM.

<br>

The above steps were expected to have the following effects on the issues A to D mentioned above.

<br>

A. Even if the given data has only a weak label, it is possible to reassign the label for each frame.
B. The noisy labels can be somewhat cancelled.
C. The output of the nocall detector can be taken into account.
D. Information before and after the current frame can be incorporated.

<br>

In addition, by incorporating metadata into the table, it was not necessary to create multiple melspectrogram multilabel classifiers for each region or season, which saved time and computational resources. In fact, in our first-place submission, we used only 15 minutes out of the 3-hour time limit. The fact that we were able to compete based on colab pro might be due to the fact that we succeeded in making this audio competition come down to the table competition.

<br>

The output of our table competition was one probability value per candidate (5 candidates x number of frames in total). The next task was to find an appropriate threshold value for these. In this case, we used train_soundscapes as a reference and searched for the value that maximizes the F1 score by the ternary search. In this process, we hypothesized that the threshold would be different depending on the percentage of nocalls in train_soundscapes, and experimented by reducing the percentage of nocalls, but the conclusion was that the threshold did not change much.

<br>

Finally, we would like to propose a technique we call “nocall injection.” In the current algorithm, rows predicted as “nocall” does not intersected with rows in which some birds were predicted, and vice versa. However, due to the nature of the F1 score, if you predict only one out of the two correct answers, you get 2/3 o[](url)f the score, and if you miss the only one label in some row, you get 0. Both are the same in that only one label is wrong, but the size of the penalty is different. Therefore, in order to make sure that nocalls are caught, we added “nocall” to test frames with a high possibility of being nocalls (That would be determined from the output of lightgbm), even if they had been already labeled as some birds. We called this nocall injection. As a result, the nocall and the bird appeared in the same row, and that row could not get the full F1 score, but the benefit of capturing the nocall outweighed it, so the score increased.

<br>

Sorry for writing such a long thread but that's our 3-week activities. It was our first time to compete in a sound recognition competition and we didn't know anything about it at first, but @kneroma, @hidehisaarai1213, @cpmpml and many others helped us a lot with their comments and code. I would like to take this opportunity to thank them again.

<br>

<hr>

# Note

(1) The nocall detector took the external data (freefield1010) as input because the data from train_soundscapes was not enough. The accuracy was also improved by using data augmentation for images.

<br>

(2) The features we created were as follows.
  "year": The year when the audio was recorded.
  "month": The month in which the audio was recorded.
  "sum_prob": The sum of the probability values of the 397 dimensions for the frame.
  "mean_prob": Mean of the 397 dimensional probability values for the frame.
  "max_prob": Maximum 397-dimensional probability values for the frame.
  "prev_prob" ~ "prev6_prob": Probability values for the candidate birds in the previous n frames.
  "prob": Probability value for the candidate bird in the target frame.
  "next_prob" ~ "next6_prob": Probability values of the candidate bird in the next n frames.
  "rank": The probability that the bird of interest has the highest probability value out of 397 in the frame.
  "latitude":
  "longitude":
  "bird_id": Which of the 397 birds is the target.
  "seconds": The number of seconds in the frame.
  "num_appear": The number of files where the bird is the primary label in train_short_audio
  "site_num_appear": how many times the bird in train_short_audio appeared in the region
  "site_appear_ratio": site_num_appear/num_appear
  "prob_diff": Difference between prob and average of prob values for 3 frames 