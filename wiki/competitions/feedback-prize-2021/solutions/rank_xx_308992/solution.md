# [Placeholder] my solution and insights

- **Author:** hengck23
- **Date:** 2022-02-21T10:41:21.423Z
- **Topic ID:** 308992
- **URL:** https://www.kaggle.com/competitions/feedback-prize-2021/discussion/308992

**GitHub links found:**
- https://github.com/lucidrains/hourglass-transformer-pytorch
- https://github.com/pytorch/fairseq
- https://github.com/google-research/bert
- https://github.com/microsoft/DeepSpeed
- https://github.com/woven-planet/l5kit

---

... to be updated ...

for a start:
- baseline method : my inference code and CV/LB score
https://www.kaggle.com/hengck23/1-birdformer-1-longformer-one-fold


the most import tricks:
-  "The private evaluation data will contain the same essay topics. Hope this helps!"
- identify the 15 topics and create your own dataset! in theory you can add  cut and paste  from same position. If the position is different claim becomes counter-claim ... i want to use another BERT model to generate synthetic data

https://www.kaggle.com/c/feedback-prize-2021/discussion/297688
https://www.kaggle.com/c/feedback-prize-2021/discussion/295181


- PERSUADE  Corpus : demographic distribution of the students, etc
https://www.kaggle.com/c/feedback-prize-2021/discussion/297688

- information on dataset
https://files.eric.ed.gov/fulltext/ED615492.pdf
https://www.kaggle.com/c/feedback-prize-2021/discussion/296658

- annotation process
using tagtog
https://www.youtube.com/watch?v=uAL3J9E457U


---
concluding statement  and position detection rate are high (also due to their position in the document).
 - use this to decide if it is a claim or counter claim (iu.e. it is easier to classify claim or counter-claim if we know what is the position of the author)
- maybe the model need to read the document twice
- since there are only 15 topics, you might just build a 30-class topic classifier (for and against)

e.g. you can use a question-and-answer, seq-seq model for:

input [position #1][suspected claim #2]
output  #2 is claim with probability ....
