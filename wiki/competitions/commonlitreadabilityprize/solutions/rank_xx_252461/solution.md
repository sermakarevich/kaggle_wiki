# The road to LB = 0.464

- **Author:** Vikram Sandu
- **Date:** 2021-07-12T12:48:26.533Z
- **Topic ID:** 252461
- **URL:** https://www.kaggle.com/competitions/commonlitreadabilityprize/discussion/252461
---

First of all, I am very grateful for having participated in this competition. 3 months ago, I knew nothing about NLP. Now at least I have some confidence in this area.

Now coming down to business, By now, I am assuming most of the people know that the **Roberta-base** model is more suitable for this competition (At least in my case it is). Here are some of the observations that I have come across in this competition.

1) Fine-tune(FT) the complete Roberta-base model. (Instead of fine-tuning only head)
2) Use embeddings of the FT model in combination with **support vector regressor (SVR)/ Random Forest** for predictions. On a quick note, In my case, SVR yielded better results than Random Forest. My LB score increased from **0.492 to 0.482** by just replacing Random forest with SVR.
3) Use the K-fold strategy (preferably K = 5). Thanks to K-fold, My LB score took a huge leap from **0.482 to 0.475**.
4) LB score is further improved to **0.472** by training the Roberta-base model with an **Attention head**.
5) **Weighted Ensemble** of **Roberta-base** and **Roberta-base with attention head** yielded the LB score of **0.469**.
6) Added **FT Albert**  and **FT Distil-Roberta** with the existing Ensemble to get the final LB score (hopefully not the final)  of **0.464**. 

**EDITED**:  

1) people using **Keras** for this competition, might find this helpful. I have fine-tuned my model using [this](https://keras.io/examples/nlp/semantic_similarity_with_bert/) technique.

2) **Roberta-large does perform better than Roberta-base.**