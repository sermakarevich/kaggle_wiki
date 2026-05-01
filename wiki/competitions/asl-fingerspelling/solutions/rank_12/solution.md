# 12th solution- augmentation and more epochs

- **Author:** greySnow
- **Date:** 2023-08-25T00:59:34.493Z
- **Topic ID:** 434363
- **URL:** https://www.kaggle.com/competitions/asl-fingerspelling/discussion/434363

**GitHub links found:**
- https://github.com/vadimkantorov/ctc

---

I will clean and probably publish my colab notebook in a few days, but here is the gist of things:
At first, I took the 1st solution from the [previous competition](https://www.kaggle.com/competitions/asl-signs/discussion/406684), which includes a lot of augmentations. I made a few changes and some adjustments, partly based on ideas from [Rohith's notebook](https://www.kaggle.com/code/irohith/aslfr-ctc-based-on-prev-comp-1st-place) (mainly to use CTC loss and the size of the model). I trained on samples that had (No nan hands frames number)> 2*phrase_len with ~300 epochs. This model got a 0.779 public LB score.
Then, I made my model much larger (~15M parameters) and trained for ~500 epochs. This change got me to 0.79 LB.
Finally, I added to the training set all the remaining samples (besides my 3000 samples validation set) on one condition: that my 0.779 LB model prediction on them has normalized Levenshtein distance > 0.2. Then I trained for 1500 epochs, haha. Well, past ~1000 epochs, there was no improvement already. My submission was the ~1200 epoch or so with 0.794 LB.
I want to thank @irohith and @hoyso48; their notebooks were a big part of my success. Thank you!