# 3rd place kernel

- **Author:** Guanshuo Xu
- **Date:** 2019-02-14T03:17:57.323Z
- **Topic ID:** 80495
- **URL:** https://www.kaggle.com/competitions/quora-insincere-questions-classification/discussion/80495
---

Hi,
I have published the 3rd place kernel.
https://www.kaggle.com/wowfattie/3rd-place

I used a lot of others works. The key factors of my method are:
- Spacy tokenizer
- No truncation of tokens
- Try stemmer, lemmatizer, spell correcter, etc. to find word vectors
- 2 layer of globalmaxpooling
- checkpoint ensemble
- Local solid CV to tune all the hyperparameters

Questions, advises, suggestions are all welcome.

EDIT: I forgot to mention that all the punctuations are included.  "if token.pos_ is not "PUNCT" has no actual effect
