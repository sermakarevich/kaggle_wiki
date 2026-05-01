# My single model [0.057 on LB]

- **Author:** Pavel Ostyakov
- **Date:** 2018-01-21T15:26:06.453Z
- **Topic ID:** 47964
- **URL:** https://www.kaggle.com/competitions/jigsaw-toxic-comment-classification-challenge/discussion/47964

**GitHub links found:**
- https://github.com/PavelOstyakov/toxic

---

The code and associated documentation can be found here: https://github.com/PavelOstyakov/toxic

Some useful ideas:

 - Using GRU instead of LSTM to reduce overfitting
 - 10-fold cross validation
 - Using pretrained word embeddings
 - Dropout for reducing overfitting
 - Predictions postprocessing to adapt them for test set's distribution

This script achieves 0.057 +- 0.001 on LB (depends on weights initialization)

I also encourage you to share interesting ideas that you use in this competition. It will be helpful to our community to achieve better results