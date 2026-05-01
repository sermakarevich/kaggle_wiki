# 17th place solution

- **Author:** toshi_k
- **Date:** 2018-06-03T14:24:15.127Z
- **Topic ID:** 58155
- **URL:** https://www.kaggle.com/competitions/landmark-retrieval-challenge/discussion/58155

**GitHub links found:**
- https://github.com/toshi-k/kaggle-google-landmark-retrieval-challenge

---

Hi Everyone,

Ending final validation, I share my solution.<br>
My approach have three stage. First, I train embedding model with triplet-loss. Next, index images are registered for KNN (indexing). At last, test images are used query images. In addition, I use global verification and query expansion same as other teams !

Code: https://github.com/toshi-k/kaggle-google-landmark-retrieval-challenge

![conceptual diagram][1]

[1]: https://raw.githubusercontent.com/toshi-k/kaggle-google-landmark-retrieval-challenge/master/img/solution.png