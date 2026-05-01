# 3rd place solution

- **Author:** sakami
- **Date:** 2019-06-27T09:25:43.540Z
- **Topic ID:** 97471
- **URL:** https://www.kaggle.com/competitions/jigsaw-unintended-bias-in-toxicity-classification/discussion/97471

**GitHub links found:**
- https://github.com/sakami0000/kaggle_jigsaw
- https://github.com/pfnet/optuna
- https://github.com/huggingface/pytorch-pretrained-BERT

---

First of all, I would like to express my sincere gratitude to everyone, especially to my great teammates [flowlight](https://www.kaggle.com/flowlight), [hiromu](https://www.kaggle.com/hiromoon166), [Draconda](https://www.kaggle.com/ryunosukeishizaki), and [从心](https://www.kaggle.com/dafchen)!!

The following is a brief summary of our solution.

- LSTM models
- BERT &amp; GPT2 models
- Blending strategy
- What didn't work for us

## LSTM models (LB 0.94061)

- Blending of 4 models: 2 LSTM + GRU models, LSTM + Capsule + Attention model, LSTM + Conv model.
- 5 fold, 6 epoch training.
- EMA &amp; checkpoint ensemble.
- Pseudo labeling.
- Projection + sum of Glove and Fasttext embeddings. https://arxiv.org/abs/1804.07983
- Target weight multiplied by log(toxicity\_annotator\_count + 2).

You can check my LSTM code [here](https://www.kaggle.com/sakami/single-lstm-pseudo-label).  

**Target weight**

In LSTM part, we use target weight as follows:

```
weights = np.ones((len(train),))
weights += train[identity_columns].fillna(0).values.sum(axis=1) * 3
weights += train['target'].values * 8
weights /= weights.max()
```

1. samples with `identity column` &gt;= 0.5 are evaluated twice   
2. `target` value has inverse correlation with their frequency and  performed as `class_weight`.

## BERT &amp; GPT2 models

- Head + tail tokens. https://arxiv.org/abs/1905.05583
- Dynamic learning rate decay. https://arxiv.org/abs/1905.05583
- Further fine-tuning with [old toxic competition](https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge#description) data.

Blending of the following:

- BERT base uncased, cased (LB 0.94398, 0.94370)
- BERT Large uncased, cased (LB 0.94443, 0.94520)
- BERT WWM uncased, cased (LB 0.94377, 0.94346)
- GPT2 (LB 0.94136)

**Negative down sampling**

We use negative down sampling, which boosted our score.  
On the 1st epoch, we cut off 50% of negative samples, whose target value, aux_target values, and subgroup values are all zero. On the 2nd epoch, we use half dropped negative samples and positive samples.  
This improve our score from 0.94239 to 0.94353!!! (BERT base uncased)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F2133818%2F056a0ded2d250df39604847a500d339b%2Fnegative_down_sampling.png?generation=1661764423281002&alt=media)

## Blending strategy

We use [optuna](https://github.com/pfnet/optuna) to determine our blending weight because it is difficult to optimize metrics for this competition directly.

We made 200k validation predictions and optimized weight about half of them and checked score of the rest. After repeating this step 10 times, we scoop only those that have relatively small deviation between score of train data and that of validation data, then take an average of them.

This works well. Our public score: 0.94705 -&gt; private score: 0.94707.

## What didn't work for us

- Simple pre-training. https://github.com/huggingface/pytorch-pretrained-BERT/blob/master/examples/lm\_finetuning/simple\_lm\_finetuning.py
- Dataset augmentation.
- Pseudo labeling for BERT.
- Prediction value shift of each subgroup to optimize BPSN &amp; BNSP AUC.

Thank you for taking time for reading.