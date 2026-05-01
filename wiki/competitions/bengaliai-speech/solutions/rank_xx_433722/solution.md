# [LB 0.445] Finetuning is the key 😆‍♂️😆‍♂️

- **Author:** Nischay Dhankhar
- **Date:** 2023-08-22T17:19:15.030Z
- **Topic ID:** 433722
- **URL:** https://www.kaggle.com/competitions/bengaliai-speech/discussion/433722
---

Just started off with the competition and sharing the current progress publicly. I think many teams are still using pretrained models from HuggingFace, but at the end most of the winning solutions are going to be the one which are finetuned on competition data. 

Anyways, current solution is based on @ttahara great [baseline](https://www.kaggle.com/competitions/bengaliai-speech/discussion/432791). I basically finetuned the *Wav2vec2CTC* model & kept the pretrained LM model same as in the baseline. 

Here is the trained model checkpoint: [dataset](https://www.kaggle.com/datasets/nischaydnk/bengali-wav2vec2-finetuned)
Inference notebook: [link](https://www.kaggle.com/nischaydnk/bengali-finetuning-baseline-wav2vec2-inference)

I will release the training code in upcoming days, yet to clean it. 

Here are current settings I used in training:
- Only 10% of training data was used.
- Freeze encoder layers
-  loss function: CTC
- 5 epochs, Batch size 4, lr: 5e-5

I applied random kfold on train+valid samples, hence cv seems quite high. 

CV: 0.465 ---> 0.433
LB: 0.471  ---> 0.445

Will keep updated of more experiments in the thread, happy kaggling!! 