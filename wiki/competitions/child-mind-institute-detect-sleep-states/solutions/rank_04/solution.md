# 4th Place Solution (penguin46 part)

- **Author:** penguin46
- **Date:** 2023-12-06T00:22:21.407Z
- **Topic ID:** 459597
- **URL:** https://www.kaggle.com/competitions/child-mind-institute-detect-sleep-states/discussion/459597

**GitHub links found:**
- https://github.com/penguin-prg/child-mind-institute-detect-sleep-states
- https://github.com/penguin-prg/cmi-tubo-base

---

First, I would like to thank the competition hosts for organizing such a very interesting competition and the kaggle team for facilitating it so smoothly. Also, congratulations to all the top winners.

And of course, a big thank you to my teammate @nikhilmishradev for competeing with me for the last 3 weeks. Without him, we could not have achieved this great result.

In this post I will mainly explain the model I developed. Check out @nikhilmishradev 's post for the main stream ([link](https://www.kaggle.com/competitions/child-mind-institute-detect-sleep-states/discussion/459637)).

My solution is an ensemble of 4 NN models and 2 GBDT models. In all models, target is a gaussian with variance 36 steps. I explain in detail below.

## NN Models

The input is a series of 19200 steps patched every 12 steps. In other words, they have 1600 (=19200//12) length and the shape is (bs, 1600, 12*num_features). Predictions are made by minute. This patching is important for training models on long series in a short time without overfitting. During training and inference, input series is shifted by 1/8 length of input. That is, each position is predicted approximately 8 times and averaged at the end. The input is transformed by transformer, wavenet or 1dcnn and finally GRU is applied. Single model CV of theese models are 0.805~0.814. Finally, I seed averaged predictions with 1~2 seeds.

The input features are as follows:

- standardized_anglez and enmo
- perfectly matched counts in 24-hour cycles
    - This is useful for identifying deficiencies because the GGIR replaces deficiencies with the average of the same time on other days.
    
    ```python
    n_days = int(len(df) // DAY_STEPS) + 1
    df["same_count"] = 0
    for day in range(-n_days, n_days + 1):
        if day == 0:
            continue
        df["_anglez_diff"] = df["anglez"].diff(DAY_STEPS * day)
        df["_anglez_diff"] = df["_anglez_diff"].fillna(1)
        df["same_count"] += (df["_anglez_diff"] == 0).astype(int)
    df["same_count"] = (df["same_count"].clip(0, 5) - 2.5) / 2.5
    ```
    
- large anglez.diff() or not (i.e. `anglez.diff() > 5`)
- is_longest_sleep_episode and is_sleep_block from @tatamikenn ‘s notebook.
    - https://www.kaggle.com/code/tatamikenn/sleep-hdcza-a-pure-heuristic-approach-lb-0-447
- lag features of the above features

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3962786%2F5bcbf85dc70115602ffe62032b00192c%2Fimage.png?generation=1706561255845081&alt=media)

## GBDT Models

GBDT also makes a prediction every minute. The features created were mainly those used in above NNs, but it was especially important to add rich lag features. I trained XGBoost and LightGBM. Their CV are 0.7941 and 0.7934, respectively. The richer features improved these CVs to 0.7998 and 0.7978, but were not employed because the final CV did not change after ensemble.

## tubo Models

It is based on @tubotubo ‘s excellent repo. I added described features and sliding window. CV is 0.789.

## Post Processing

This part is important. While the task of this competition is essentially ranking, we can submit a large number of low confidence forecasts with no risk. My post-process is similar to NMS, but allows for predictions of non-peaks as well. Specifically, the process is as follows:

1. leave only the 12n+6 (n>=0) steps to eliminate the steps that are too close.

2. repeat the following steps until there are more than 1000 predictions for each series. Also initialize the reduce_rate array with [1, 1, ..., 1].

3. Select the triplet of (step, event, score) with the highest confidence (=score / reduce_rate) and add it to submission.

4. add `((RANGE - |r|) / RANGE) ** EXP * COEFF(|r| < RANGE)` to reduce_rate. (RANGE, EXP and COEFF are hyper params to be tuned.)

This process was further refined by Nikhil so his post processing was used in the final team submissions.

## Ensemble

Finally, averaged preds with NN:GBDT:tubo = 5:2:3 weights is the output of my part. The final CV of my part is 0.825, public LB is 0.784 and privete LB is 0.840 with my post-process.

## Not Worked

- longer series
- BigBird-like sparse attention.
- re-ranking by ranker
    - regresses on the number of matches with target directly, not on soft label targets.
    - I thought that close predictions could cooperatively modify their confidence, but the metric did not change.
- data augmentation
    - copy&paste, time flip, etc…
- hand labeling on unlabeled training data.
- focal loss
- pseudo labeling during submission

etc…

Thank you for reading.

-----

Edit:
I published my training repositories.
- https://github.com/penguin-prg/child-mind-institute-detect-sleep-states
- https://github.com/penguin-prg/cmi-tubo-base