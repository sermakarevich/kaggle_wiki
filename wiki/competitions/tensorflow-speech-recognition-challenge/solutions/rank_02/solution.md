# 2nd Place Solution

- **Author:** Thomas O'Malley
- **Date:** 2018-01-17T22:45:03.473Z
- **Topic ID:** 47715
- **URL:** https://www.kaggle.com/competitions/tensorflow-speech-recognition-challenge/discussion/47715
---

Hi, an honor to compete with you all! I really learned a lot from doing this competition and from everyone here, and congrats to Heng CherKeng, Ryan Sun, and See!

I thought I'd share my methodology, with a focus on parts I haven't seen discussed here yet.

I was able to get a 90.9% private LB on a single model, but wasn't able to fully benefit from ensembling (I'm not very experienced in that, but learned a lot in a short time from the forums here). My ensembling technique was to vary a few parameters from the main model and average the square roots of the models' probabilities.

Model Architecture:

I used 120 log-mel filterbanks for my best model. Given this, I thought it was important to create a model that treated time and frequency differently. Specifically, I didn't do any downsampling in the time domain until the very end. With time as the first dimension and frequency as the second, my model architecture was:

1) Conv2d(64, [7,3] ) 

I thought of this as a "denoising" and basic feature extraction step

2) MaxPool( [1,3] )

Getting back down to the standard 40 frequency features

3) Conv2d(128, [1,7] ) 

Look for local patterns across frequency bands

4) MaxPool( [1,4] ) 

Allow for speaker variation, similar to what worked here: https://link.springer.com/content/pdf/10.1186%2Fs13636-015-0068-3.pdf

5) Conv2d(256 [1,10], padding="VALID") 

This allows it to treat each remaining freq band very differently, and compress the frequency dimension entirely. I think of this as detecting phoneme-level features

6) Conv2d(512,[7,1])

I think of this as looking for connected components of a short keyword at different points in time

7) GlobalMaxPool in time

Collect all the components

8) Dropout + Fully Connected 256

Because why not, and seemed to work well

Data Augmentation/Standardization:

In addition to time stretching (which gave a boost of +1% LB), there were two techniques I applied that I haven't seen mentioned yet here that I think really helped.

1) Standardize Peak (Windowed) Volume

Basically, I took every clip, split it into 20 to 50 chunks, and then standardized the volume of the clips so that every clip had the same max chunk volume. Why this approach? Well, standardizing by average volume would be fine, but since some keywords were longer than others, very short . keywords would have a low average volume even though the part of the WAV containing the actual word could be quite loud.

When I implemented this, my LB score went from 82% to 84%

My theory is that by doing this, the convnet didn't have to deal with as many issues in terms of different scales for the same feature, since the volumes of the WAVs spanned orders or magnitude. Obviously using Log Mels helped with this too.

2) Vocal Tract Length Perturbation

I used VTLP as described in this paper https://pdfs.semanticscholar.org/3de0/616eb3cd4554fdf9fd65c9c82f2605a17413.pdf

This perturbation could be applied when creating the weight matrix to convert a spectrogram into log mels, so it was a very fast augmentation method

This increased my LB score +1%, and I saw the greatest benefit using the same VTLP factor within a batch, along the line of reasoning described here:

https://arxiv.org/abs/1707.00722

 




