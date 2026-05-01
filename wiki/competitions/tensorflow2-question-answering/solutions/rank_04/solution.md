# 4th place Solution

- **Author:** toxu
- **Date:** 2020-01-23T14:27:48.363Z
- **Topic ID:** 127371
- **URL:** https://www.kaggle.com/competitions/tensorflow2-question-answering/discussion/127371
---

Thanks to Kaggle and the hosts for this competition.  It was my first time to participate a question answering competition. I'm happy I learned a lot by doing researches in this area.

Here is my solution:

# preprocessing

* No preprocessing for Text.
* Different Negative sampling rate. Tried 0.02, 0.04 and 0.06.

# Data Aug

* TTA. not work
* Change the answer by replacing it with similar questions' answer.  not work
* Transform from other question answer datasets like squad and hotpotQA. not work

# Models

* Tried XLNet, Bert Large Uncased/Cased, SpanBert Cased, Bert Large WWM.
* Same loss function and prediction as Bert-joint script.

All cased models Perform worse than its Uncased Version. Maybe there are something wrong in my data preparation script. WWM BERT Large Uncased performed best in my experiments.

# Knowledge Distillation

I believe knowledge distillation is the key part in my solution.
* Trained a combined Bert-large model, by adding bert-large weight and wwm-bert-large weight like 0.8 * wwm-bert-large + 0.2 * bert-large. 1 step, 3e-5 lr.
* Freeze bert layer only finetune classifier weights. 2 step, 1e-5 lr.
* Treat the first model as a teacher model and do knowledge distillation to get a student model.
* Finetune student model with only classifer weights. 3 step 1e-5 lr.

# Validation

The student model achieves 0.7117955439056357 on dev set. and 0.7 on both public lb and private lb.

# Other works

I failed to implement Adversarial Training using Estimator framework in TF1.0. But it worth trying if you are using pytorch.
