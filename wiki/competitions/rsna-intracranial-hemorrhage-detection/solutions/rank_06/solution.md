# 6th place solution End to End Sequence to Sequence with sliding window.

- **Author:** DavidGbodiOdaibo
- **Date:** 2019-11-14T14:18:34.893Z
- **Topic ID:** 117301
- **URL:** https://www.kaggle.com/competitions/rsna-intracranial-hemorrhage-detection/discussion/117301
---

Congrats to all participants and the winners, and myself, I must say, for becoming a Kaggle GRANDMASTER!  Catching that elusive fifth Gold medal that I have been chasing for some time now.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F369212%2Ff3b3bd56f8e374c317bc1fadc08a0a72%2FRSNA.png?generation=1573741035979705&amp;alt=media)

Down to business. We utilized an end to end sequence to sequence model. A sliding window approach was used to select a fixed window of “n” slices from the ct volume. The FIG above shows the architecture. The architecture made things nice and simple, training was end to end, no data shuffling and gymnastics. Prediction on the slices was done by the LSTM at each time step. This conveniently also enabled some nice test time augmentation (TTA) with the sliding window approach.