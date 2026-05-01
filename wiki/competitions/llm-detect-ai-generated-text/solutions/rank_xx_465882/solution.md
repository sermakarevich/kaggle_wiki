# 0.963 with BERT - Transformers love diverse data

- **Author:** James Day
- **Date:** 2024-01-06T05:21:49.697Z
- **Topic ID:** 465882
- **URL:** https://www.kaggle.com/competitions/llm-detect-ai-generated-text/discussion/465882

**GitHub links found:**
- https://github.com/vllm-project/vllm
- https://github.com/unslothai/unsloth

---

Like many other people, I've observed that transformer based classification models don't seem to generalize well from PERSUADE corpus data to the secret test dataset. Finetuning DeBERTa-family models on data like that usually results in a model which scores around 0.75 or a little higher on the LB despite scoring 0.99+ during local cross-validation.

I figured more diverse data might help, so I took ~500,000 documents from [The Pile](https://pile.eleuther.ai/), randomly truncated them, and had a variety of locally hosted LLMs (12 models) generate ~500,000 plausible continuations with a wide variety of sampling configurations. I then tried training deberta-v3-base and deberta-v3-large to classify if document continuations are from the original documents or if they were written by one of the LLMs.

Models seem to generalize fairly well from the ultra-diverse data I've been using to the leaderboard. **Training on a quarter of my Pile data with deberta-v3-base rapidly improved my scores from 0.75 - 0.8 territory to roughly 0.90. Scaling up to the entire dataset with deberta-v3-large at a context length of 1024 tokens further improved scores to 0.958 - 0.960 for the individual models, 0.963 for an ensemble.**

Additionally, I figure it is worth mentioning that the scores observed during local cross-validation testing on my Pile continuations dataset were fairly well-correlated with the leaderboard scores until I reached a Pile CV score of ~0.99. Then the correlation broke down.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3512350%2Fd0bb3af59e2d5372d936d924fe77eae8%2FScreenshot%20from%202024-01-05%2023-07-30.png?generation=1704514696562835&alt=media)

I believe this likely because I'm starting to overfit to The Pile or the LLMs used to generate the document completions in a way that can't easily be caught by my current cross-validation strategy. That being said, I'm still pretty excited about the discovery that **a sufficiently strong general-purpose AI content detection model can hold its own against the top TF-IDF based solutions that are focusing on the test assignments**. 