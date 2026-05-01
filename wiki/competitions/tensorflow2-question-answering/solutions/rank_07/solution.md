# 7th place solution

- **Author:** Bo
- **Date:** 2020-01-23T04:56:36.910Z
- **Topic ID:** 127259
- **URL:** https://www.kaggle.com/competitions/tensorflow2-question-answering/discussion/127259

**GitHub links found:**
- https://github.com/boliu61/tf2qa
- https://github.com/google-research/language

---

# Framework and hardware
Initially we set out to try both TF 1.15 and TF 2.0. Unfortunately TF 2.0 pipeline's scores are significantly lower (we probably didn't figure out how to correctly use the TF 2.0 API), so all our top submissions and what is described below were done in TF 1.15. 

All the experiments were done in Google cloud TPUs. This is my first time seriously using TPUs and I have to say, it feels so good. Because they are so fast and Google is generous enough to give us 5 TPUs, the experiment cycle is dramatically reduced.

# Validation scheme and experiment setup
We noticed that the evaluation metric is not very stable on smaller validation set, for example better models on dev00 (1600 examples) may not be better on dev01. So we rely solely on the whole dev set (7830 examples) for validation (i.e. selecting checkpoints, selecting models, tuning thresholds, tuning ensemble weights). Same thing goes for the public LB. It only has 346 examples, even less stable than dev00.

Most of our models are based on the official implementation of [joint-bert](https://github.com/google-research/language/tree/master/language/question_answering/bert_joint), which is surprisingly hard to beat. For each variation to joint-bert, we ran 5 training sessions on TPU simultaneously, with different batch size and learning rate. We save checkpoints every 500 or 1000 steps. Usually bs=64 and lr=4e-5 for 1 epoch gives the best scores.

# Variations to official joint-bert
We tried the following variations to joint-bert. The ideas for many of them are drawn from this IBM paper: https://arxiv.org/pdf/1909.05286.pdf
1) and 2) are the most important. Adding them always help. They contribute to the best single model. 3) to 6) sometimes help, sometimes don't. They depend on each other. Nevertheless, training with these variations did produce many diverse models, which are good for ensembling. 
## 1) pre-trained weights
Official joint-bert was trained from "BERT-Large, Uncased", but training from "BERT-Large, Uncased (Whole Word Masking)" will see a big boost.

We also tried fine-tuning joint-bert on Squad 2.0 before fine-tuning it on NQ.

## 2) negative sampling
Official joint-bert samples 2% negative examples in both answerable questions (i.e. the sliding windows that don't contain an answer) and unanswerable questions. As explained in the IBM paper, joint-bert tends to be overconfident for unanswerable questions, so 1% for answerable and 4% unanswerable seem to be better. We saw about 1 point increase in F1 doing negative sampling.

## 3) `max_seq_length`, `doc_stride`
Default are 512 and 128 respectively. This means for answers not in the beginning of article, they appear about 4 times after pre-processing (in training the example is seen 4 times per epoch, in inference it's predicted 4 times, then the one with max logits is selected), which seems like an overkill.

So we changed doc_stride to 256 during inference, which doesn't affect score much but reduced inference time in half. 

For training, we used default 128 as well 192 and 256. IBM paper claims 192 gives best results, but we didn't see much difference.

## 4) max_contexts
Default is 48. There are some very very long wikepedia articles, so joint-bert only take first 48 paragraphs/tables/lists of each article. We tried different values like 100 and 200. Using a bigger value is tradeoff between more answer coverage v.s. more "empty" windows.

## 5) sentence order shuffling
Also proposed in the IBM paper: shuffling all the sentences in the paragraph containing short answers. This is an augmentation method. 

## 6) cased
`do_lower_case=False`
For this, we generated a new vocab file by adding all the NQ special tokens into the cased BERT vocab.

## 7) Attention-over-attention
Mentioned in the IBM paper as the most important change, but it didn't work for us.

# Ensemble
In 3 hours, we can do inference for 3 models with doc_stride=256. Luckily, n=3 happen to be the number of our best ensemble: adding a fourth model does not help anymore. The ensemble strategy is simply averaging the probability of each candidate span.

Our 2 submissions consist of the following 5 single models:
a. wwm, stride=256, dev 62.4
b. wwm, neg sampling, pre-tuned on squad, **dev 64.7** (long 69.5, short 57.8) - best single model
c. wwm, neg sampling, max_contexts=200, dev 64.5
d. wwm, neg sampling, stride=192, dev 63.8
e. wwm, neg sampling, cased, dev 63.3

sub1: ensemble of a,b,c, dev 66.8 (long 71.6, short 59.8), private LB 0.69
sub2: ensemble of c,d,e, **dev 67.0** (long 71.6, short 59.9), private LB 0.69
(note: these scores are after post-processing)

# Post-process
### yes/no thresholds
These are tuned on dev set as well. If the yes/no logits in the `answer_type_logit` are over the thresholds, predict "YES"/"NO" regardless of the short span predictions. This gives 0.5 boost to dev F1.

### max_contexts
Increase max_contexts from the default 48 to 100 or 80 can squeeze out another 0.3 F1 points, taking advantage of the leftover inference time within the 3 hour limit. For sub1 we did 100; for sub2 we only did 80 because generating features for the cased model `e` took a little more time.

# Code
repo: https://github.com/boliu61/tf2qa
inference notebook and model weights: https://www.kaggle.com/boliu0/7th-place-submission