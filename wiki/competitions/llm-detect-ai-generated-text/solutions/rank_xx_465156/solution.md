# Superfast Unsupervised Baseline [0.91 LB]

- **Author:** Ahmet Erdem
- **Date:** 2024-01-03T06:48:25.600Z
- **Topic ID:** 465156
- **URL:** https://www.kaggle.com/competitions/llm-detect-ai-generated-text/discussion/465156

**GitHub links found:**
- https://github.com/ing-bank/sparse_dot_topn

---

I noticed that student essays are very similar to each other, they refer to same sources and events. Therefore I wanted to tackle this problem in unsupervised manner. Here is a notebook which achieves 0.91 score without using any training data: https://www.kaggle.com/code/aerdem4/daigt-superfast-unsupervised-baseline

Summary of its pipeline:
- Weak label data based on existence of words "because" and "thing" (inspired by @tivfrvqhs5 https://www.kaggle.com/code/tivfrvqhs5/just-because ). Because of this part, the approach may be considered as semi-supervised because this knowledge comes from the data.
- Represent essays with sparse vectors. (binary count vectors without IDF)
- Calculate 30th best match score to both student and LLM weak labelled examples. This works like density estimation. If you are closer to student examples, then you are a student. But some examples are far from the both. So match_score_student / match_score_llm works better for estimating the likelihood of being a student.

I use sparse_dot_topn library for fast sparse matrix matching. It is optimized in C++ back in the day I was able to write C++ code:) Feel free to contribute: https://github.com/ing-bank/sparse_dot_topn/blob/master/sparse_dot_topn/sparse_dot_topn_source.cpp