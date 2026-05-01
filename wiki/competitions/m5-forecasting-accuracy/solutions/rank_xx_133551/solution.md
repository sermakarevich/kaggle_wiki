# Beating M4's Winner Score: N-BEATS 

- **Author:** Emin Ozturk
- **Date:** 2020-03-03T08:59:34.747Z
- **Topic ID:** 133551
- **URL:** https://www.kaggle.com/competitions/m5-forecasting-accuracy/discussion/133551

**GitHub links found:**
- https://github.com/takotab/fastseq
- https://github.com/slaweks17/ES_RNN
- https://github.com/damitkwr/ESRNN-GPU
- https://github.com/philipperemy/n-beats

---

The winner method of M4 Competition was ES-RNN which is a hybrid model of Exponential Smoothing and dilated LSTM created by Slawek Smyl;
Paper; https://www.sciencedirect.com/science/article/pii/S0169207019301153
Pytorch Implementation; https://github.com/damitkwr/ESRNN-GPU
Slawek's own repository with the solution implemented in C++; https://github.com/slaweks17/ES_RNN

ElementAI (a startup co-founded by Yoshua Bengio) published N-BEATS (Neural Basis Expansion Analysis for interpretable Time Series forecasting) which is end-to-end Deep Learning approach for time series predictions beating ES-RNN’s score in M4 competition. 
Paper; https://arxiv.org/abs/1905.10437
Pytorch/Keras Implementation; https://github.com/philipperemy/n-beats

Blog post summarizing these approaches;
https://towardsdatascience.com/n-beats-beating-statistical-models-with-neural-nets-28a4ba4a4de8