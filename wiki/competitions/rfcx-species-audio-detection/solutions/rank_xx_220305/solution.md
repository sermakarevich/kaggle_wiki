# Wave App for Soundscape Annotation & Best Single Model (0.956)

- **Author:** beluga
- **Date:** 2021-02-18T00:08:03.973Z
- **Topic ID:** 220305
- **URL:** https://www.kaggle.com/competitions/rfcx-species-audio-detection/discussion/220305

**GitHub links found:**
- https://github.com/gaborfodor/wave-soundscape-annotation

---

![logo](https://github.com/gaborfodor/wave-soundscape-annotation/blob/main/static/icon.png?raw=true)
We share all our details in a[ separate thread](https://www.kaggle.com/c/rfcx-species-audio-detection/discussion/220443) here I just wanted to quickly summarize our key weapon to collect more training labels. 
## Motivation
Just listening a few recordings there was a lot of activity, usually multiple species vocalizing at the same time.
Yet we were not provided a single positive label for the vast majority of the training recordings and we only had roughly one known label for about a thousand recordings.   
In the Cornell Birdcall Identification competition selecting random audio chunks worked surprisingly well since the original training files mostly contained a single dominant bird with frequent calls.
The labels were clearly not enough for proper local validation and I don't like to rely on LB feedback, especially when we have only 400 rows for the public leaderboard.

I started the competition by reviewing the provided true and negative samples for each class.
Some of them had a very strong and clear pattern almost like the digits in the MNIST dataset.
Even simple CNNs should be able to learn that yet most of the pack struggled to get above 0.9 on the leaderboard.
IMHO having only 50 positive samples is way too low, especially if you have a multiclass multi-label problem.

I was looking for a new Wave app idea anyways so I decided to create an app for soundscape annotation. I was not sure how much advantage would it give so I wanted to share it only after the end of the competition. This way I can share all the collected labels and inference code with our pretrained weights.   

## Wave

[H2O Wave](https://www.h2o.ai/products/h2o-wave/) is a new open-source Python development framework that makes it fast and easy develop real-time interactive AI apps with sophisticated visualizations.
 
It has all the features I like (python, plotly, matplotlib, markdown, simple UI components) with little overhead. Tbh there are other tools out there that would probably do the job too (flask, shiny, dash, etc.) and I used all of them before I have more experience with Wave as I work at H2O.ai. I have also built a Wave app based on the Cornell competition earlier so I could reuse a few components.

## Training setup
 
We experimented (thanks to Peter) with quite a few different training setups.  
Eventually what worked the best was probably the most straightforward, multiclass multi-label training with BCELoss. It was much faster than using 24 binary classifiers and - what is much more important at kaggle - it had better performance. We used fixed 3 second chunks Mel spectrograms for 0-14 kHz to cover all species.

One disadvantage was that it required much more annotation.
BCELoss would penalize the most frequent probably unannotated classes and those classes matter a lot in LWLRAP.   

We started an iterative semi-supervised approach collecting new positive labels from the most confident OOF predictions then retrained our models to collect more samples... 

For the annotations creating bounding boxes could be interesting but it would be quite slow painful. Since we only had to submit clipwise predictions it would be probably overkill too.
It was easier to review each class separately and make quick binary decisions whether add or delete the new candidates.
In the beginning I just used hacky scripts to save a bunch of candidate figures in separate directories then deleted the noise manually.
Later I used the app to go through chunks again by checking the false labels with high predictions and true labels with low predictions. This way I also had logs of true/false/not sure examples for later experiments.  

In our final collection we had 23K positive labels for 11K chunks collected from 2913 training recordings.
Just training a few CNN14s on this dataset would reach 0.95 with a few hours training time.
  
## The Hitchhiker's Guide to the Rainforest
For some of the classes the patterns were not that clear (e.g. 9, 17) we also had issues with 3 and 12 for quite a while. These ~~birds~~ frogs like to ~~sing~~ croak together a lot and they have quite similar patterns.

Last Sunday we saw that others found the actual species published (https://www.sciencedirect.com/science/article/pii/S1574954120300637).
I checked quickly our predictions and tried to fix a few thousand labels but our score did not really improve. Finding this article in advance would have saved a lot of efforts though...


## The App
https://github.com/gaborfodor/wave-soundscape-annotation
Simple binary annotation decisions took 1-3s after we learned all the species. (The gif is not realtime :)
![annotate](https://github.com/gaborfodor/wave-soundscape-annotation/blob/main/data/annotate.gif?raw=true)

Beside fixing training labels the app can also classify new recordings.
![](https://github.com/gaborfodor/wave-soundscape-annotation/blob/main/data/recognize.png?raw=true)