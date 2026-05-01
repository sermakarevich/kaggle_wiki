# Approaching the Wording Prediction

- **Author:** Ravi Shah
- **Date:** 2023-07-13T17:05:20.927Z
- **Topic ID:** 424372
- **URL:** https://www.kaggle.com/competitions/commonlit-evaluate-student-summaries/discussion/424372
---

This competition has two targets to predict: content and wording.
In this post, I will be focusing on some ideas to help you generate better "wording" predictions.

Of course probably the most straight forward approach to making this prediction is simply taking a pre-trained transformer and fine-tuning it to this regression task using the provided data. Nonetheless, here are some other ideas of things we could try.

# Models from CommonLit Readability Challenge

Predicting the quality of a student's wording sounds like a similar task to measuring the readability of a text. In the past, CommonLit held a challenge about predicting readability. Thus, we could search through code, discussions, and datasets from that competition and try to find model weights that were effective on that competition. Then we can try to retrain the models from that point.

# External Datasets

**Word Difficulty Datasets**
There are some datasets out there that score the difficult level of words. Thus, we could use these datasets to determine the overall quality of the students' vocabulary
Here is an example of this type of dataset: https://www.kaggle.com/datasets/kkhandekar/word-difficulty

**Hard Word Datasets**
There are also several datasets that are simply lists of hard words. Thus, we could create an additional feature by simply counting the number of "hard words" in the students' summary.

**Dale-Chall**
Dale-Chall is a measurement that can be calculated using 15.79((difficult words/total words) * 100) + 0.0496(words/sent)
The Dale-Chall Word List contains approximately three thousand familiar words that are known in reading by at least 80 percent of the children in Grade 5.
A "difficult word" is considered to be a word that is not on this list: https://readabilityformulas.com/articles/dale-chall-readability-word-list.php
There are several libraries you can use to generate this feature.