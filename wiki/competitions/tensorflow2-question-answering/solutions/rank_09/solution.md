# 9th place solution

- **Author:** Anastasia Karpovich
- **Date:** 2020-01-30T02:30:02.813Z
- **Topic ID:** 128278
- **URL:** https://www.kaggle.com/competitions/tensorflow2-question-answering/discussion/128278

**GitHub links found:**
- https://github.com/google-research/language
- https://github.com/GoogleCloudPlatform/training-data-analyst

---

First I would like to thank Kaggle Team and  TensorFlow for wonderful competition, TFRC program for TPU credits, Google Cloud for 300$ credits and @prokaj  for sharing his solution. 
It was great experience to work on big real-world high quality dataset, use TensorFlow 2.0 and TPUs first time, run inference in couple of seconds, train with batch_size=128 and finally win Gold Medal.

My solution is single model in TF 2.1 trained on TPU. It is Bert Joint with some tweaks and postprocessing. Here are main differences from Bert Joint:
1)	Pretrained model: Whole-Word-Masking Bert Large
2)	Tfrecords generated with include_unknowns=0.2 (10 time more examples without answer than in original paper).
3)	Trained 1 epoch with batch size 128, lr=5e-5 (4-5 hours on TPU).
4)	Use answer type logits: 
-	If answer_type=1 =&gt; yes_no_answer=’NO’
-	If answer_type=2 =&gt; yes_no_answer=’YES’
-	If answer_type=4 =&gt; no short answers


5)	Get some answers with top_level=False

I did EDA and noticed that if 2 long answer candidates contain short answer and one candidate is top_level and another candidate is not top_level and it starts with "Li" HTML  token  =&gt; about 70% chance that correct candidate is non top_level one. 
So I implemented this idea as postprocessing.


6)	Linear regression over 9 logits as answer verifier.
9 logits included 5 answer type logits, cls_start_logit, cls_end_logit, start_span_logit, end_span_logit.

P.S.
In my local metric I had long__non__null__threshold = 1, short_non_null_threshold = 1 but for some reason it didn’t have big influence on leaderboard score (comparing to long_non_null_threshold = 2, short_non_null_threshold = 2).


Inference kernel: https://www.kaggle.com/user189546/tfqa-bert-train-tf2
Model weights: https://www.kaggle.com/user189546/unk0201128w
Train code: https://www.kaggle.com/user189546/tfqa-train-code
Tfrecords: https://www.kaggle.com/user189546/train-tfrecords


P.S. I reused code from these sources:
1. https://www.kaggle.com/prokaj/bert-joint-baseline-notebook
2. https://github.com/google-research/language/tree/master/language/question_answering/bert_joint
3. https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/courses/fast-and-lean-data-science/keras_flowers_gputputpupod_tf2.1.ipynb