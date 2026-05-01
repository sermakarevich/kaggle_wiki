#  Baseline solutions (glove and IR)

- **Author:** Mikhail Pavlov
- **Date:** 2015-12-15T21:03:48.813Z
- **Topic ID:** 17932
- **URL:** https://www.kaggle.com/competitions/the-allen-ai-science-challenge/discussion/17932

**GitHub links found:**
- https://github.com/5vision/kaggle_allen

---

Hi all,

We developed simple baseline solutions for this competition to start with.
We would like to make it open for everyone. You can find the code here:
https://github.com/5vision/kaggle_allen 

1) Glove based part: 
The already computed wiki glove word2vec is used co calculate cosine similaruty of questions and answers.
Scores are around 0.31875.

2) IR based part:
The ideas of retrivieng ck12 topics from wiki from Junwei Pan github are used.
Scores are around 0.35375.