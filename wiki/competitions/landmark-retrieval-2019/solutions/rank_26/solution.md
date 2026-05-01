# 26th place solution

- **Author:** toshi_k
- **Date:** 2019-06-25T11:35:29.630Z
- **Topic ID:** 97040
- **URL:** https://www.kaggle.com/competitions/landmark-retrieval-2019/discussion/97040

**GitHub links found:**
- https://github.com/toshi-k/kaggle-google-landmark-retrieval-2019

---

Hi Everyone,

Ending final validation, I share my solution.<br>
I trained two models. One uses raw images as input. The other uses DELF as input. I concatenated two vectors from two models for indexing. I also used query expansion and geometric verification.

Code: https://github.com/toshi-k/kaggle-google-landmark-retrieval-2019

![conceptual diagram][1]

[1]: https://raw.githubusercontent.com/toshi-k/kaggle-google-landmark-retrieval-2019/master/img/solution.png