# [lb 0.481] My experimental results

- **Author:** hengck23
- **Date:** 2023-07-19T04:52:14.643Z
- **Topic ID:** 425496
- **URL:** https://www.kaggle.com/competitions/bengaliai-speech/discussion/425496

**GitHub links found:**
- https://github.com/Open-Speech-EkStep/ULCA-asr-dataset-corpus
- https://github.com/Open-Speech-EkStep/vakyansh-models
- https://github.com/navana-tech/baseline_recipe_is21s_indic_asr_challenge
- https://github.com/AI4Bharat/vistaar
- https://github.com/ukiuki-satoshi/visedit

---

#more details later,  ... here is the lb0.481 recipe:
#[a]model: 
https://huggingface.co/ai4bharat/indicwav2vec_v1_bengali (CTC model only)

#[b]decoder: 
add a LM yourself, you can train one or use e.g. https://huggingface.co/shahruk10/wav2vec2-xls-r-300m-bengali-commonvoice

#[c]post-process:
normalise + dari

```
some lbscore:
[a]+[b]+[c]: 0.481
[a]+[c]: 0.520
[a]+[b]: 0.550
[a]: 0.585
[a]+[b]+[c/only normalise]: 0.490
```

----


![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F113660%2Fd1010fbf802e033d78dfb6ed2043dbea%2FSelection_999(2747).png?generation=1689742315359191&alt=media)

https://www.kaggle.com/code/hengck23/local-wer-0-2600-nemo-baseline-conformer
initial results .... to be updated as experiments progress