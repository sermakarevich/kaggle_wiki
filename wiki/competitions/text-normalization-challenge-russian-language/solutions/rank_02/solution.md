# 2nd place solution - fully convolutional network

- **Author:** Dmitriy Umerenkov
- **Date:** 2017-11-21T11:15:57.973Z
- **Topic ID:** 43917
- **URL:** https://www.kaggle.com/competitions/text-normalization-challenge-russian-language/discussion/43917

**GitHub links found:**
- https://github.com/facebookresearch/fairseq-py
- https://github.com/rwsproat/text-normalization-data

---

My solution is a fully convolutional network, made with FAIR Sequence-to-Sequence Toolkit https://github.com/facebookresearch/fairseq-py

I used en-fr architecture described in https://arxiv.org/abs/1705.03122

Data preparation was the same as in the reference seq2seq RNN https://arxiv.org/abs/1611.00068

I used 8 files from full Russian data set https://github.com/rwsproat/text-normalization-data including all non-self tokens and 10% of self tokens. Total size of training set was about 5M examples.

The toolkit works on byte-pair encodings (BPE). I got best results wen using a 20K BPE dictionary for source items, taking care not to include any digits in BPE. For destination dictionary I included all tokens with frequency &gt;2, total size of target dictionary was about 2K BPE.

The model was trained for 17 hours (13 epoch) on a single Tesla V100 (AWS p3.2xlarge instance) and did not converge fully as I was running out of time.

No post-processing was used on model output.

Some thoughts

The most surprising part of this competition is that after spending all the time optimizing the model on English data (mostly BPE dictionary experiments) I got 0.9890 score on English data set, while the only Russian model got 0.9928.

The majority of errors I saw when doing error checking where due to wrong transliteration, so that could be an easy and fast way to improve accuracy.

Compared with reference RNN, training set size matters for convolutional models I got score increase of 0.9875-&gt; 0.9888 when retraining the English model from the best checkpoint with more data 3M examples - &gt; 5.5M examples 