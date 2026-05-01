# 13rd solution summary

- **Author:** AkiraSosa
- **Date:** 2019-06-12T06:48:18.767Z
- **Topic ID:** 95429
- **URL:** https://www.kaggle.com/competitions/freesound-audio-tagging-2019/discussion/95429
---

Hi,

As I have made a slide about my solution, I would like to post it here. Thank organizer and staffs for this great competition.

Here is the brief summary.

Inference:

1. Raw audio to log mel.
1. Apply sliding window to the log mel and predict each windows by CNN.
1. Feed temporal prediction given step2 to RNN
1. Feed temporal prediction given step2 to Rakeld + ExtraTrees
1. Average step3 and step4.

Training:

1. Train CNN by using only curated data.
1. Apply sliding window to the log mel in noisy dataset and predict each windows by CNN.
1. Feed temporal prediction given step2 to RNN. Then, I got pseudo labels for noisy dataset.
1. Average pseudo labels with original noisy labels by 0.75:0.25.
1. Train CNN by using all data.
1. Train some models to follow the inference steps.

Details in Training CNN:

* Densenet 121
* Spec Aug
* Mixup
* CLR + SWA + Snapshot ensemble.

I intensively tried SSL approach such as ICT, but it did not work.
