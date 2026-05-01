# 15th Solution Summary: Byte Pair Encoding

- **Author:** Mohsin hasan
- **Date:** 2018-03-21T05:12:34.377Z
- **Topic ID:** 52563
- **URL:** https://www.kaggle.com/competitions/jigsaw-toxic-comment-classification-challenge/discussion/52563

**GitHub links found:**
- https://github.com/commonsense/conceptnet-numberbatch
- https://github.com/ravishchawla/word_2_vec
- https://github.com/bfelbo/DeepMoji
- https://github.com/neptune-ml/kaggle-toxic-starter
- https://github.com/bheinzerling/bpemb

---

First of all! Thanks to everyone here who participated and contributed. The community here is just awesome :)
 
Solution Summary:

 1. **Embeddings**: [GLoVe][1],  [Fasttext][2], [ConceptNet-NumberBatch][3], Reddit embeddings from [here][4]

 2. **Neural network architectures**: Our team mostly used Bi-GRU with max+attention pooling. Other networks in our blend were Hierarchical attention networks, [DeepMoji][5], [CapsuleNet][6], Bi-LSTM, [DPCNN][7]. My teammates put in lot of effort to tune those!

 3. **Other Models**: Logistic regression on tfidf of words and chars, LightGBM public kernel by Olivier [here][8], WordBatch FM_FTRL by anttip [here][9]

 4. **Preprocessing** : I would like to highlight this! Test had lot of different words than train (~60% for glove embedding), probably one of the reasons setting embedding layers to trainable didn't work well in this competition. We used two techniques to handle this:

      1.  [**BPE (Byte Pair Encoding)**][10]  - I tried breaking OOV(Out of Vocab) using BPE and then again finding those broken parts in embedding.

      2. **Spell Correction using Embedding**: We used this [excellent script by CPMP][11]. I wanted to change word_rank based on index to based on NB probability of belonging to toxic class but dropped ball on that.

       Individually, models with BPE and spell correction were only marginally better on validation but score improved from 9923 to 9929 during blending. After preprocessing using language translation, BPE and spell correction, one of the models had only 60 OOV words (train and test combined :D) 

 5. **Blending**: Combination of simple average and geometric average worked best for us. I had no luck with non-linear stacking whatsoever. I also did hill-climbing for linear blending using this excellent kernel by [Hakon][12]
     
DeepMoji was our best model on public lb (0.9865) while a fastext preprocessed with BPE and Bi-GRU had best CV score of 0.9910.

Finally, our cross-validation score after blending was 0.99294 (which might be a little optimistic as most of the models share same oof splits) which is also our best lb score!

Special thanks to Jeremy, Jagan, Vladimir, Bojan, Konrad, Tilli, Olivier, Sterby, Alexander, Roussi, Pavel, SpongeBob, Jakub,  to name a few, for great kernels and discussions! 

A thumbs up to [Neptune ML][13] team for free GPU credits and starter code. 

A big thanks to all my teammates Apoorv, Rahul and Soham for putting in lot of effort and a great learning experience!

I'll will make available my github repository with my portion of codes in few days!

An excellent post by Sebastian Ruder on [recent trends in NLP][14] [here][15] was really inspirational and helpful!


  [1]: https://nlp.stanford.edu/projects/glove/
  [2]: https://fasttext.cc/docs/en/english-vectors.html
  [3]: https://github.com/commonsense/conceptnet-numberbatch
  [4]: https://github.com/ravishchawla/word_2_vec
  [5]: https://github.com/bfelbo/DeepMoji
  [6]: https://www.kaggle.com/chongjiujjin/capsule-net-with-gru
  [7]: https://github.com/neptune-ml/kaggle-toxic-starter
  [8]: https://www.kaggle.com/ogrellier/lgbm-with-words-and-chars-n-gram
  [9]: https://www.kaggle.com/anttip/wordbatch-1-3-3-fm-ftrl-lb-0-9812
  [10]: https://github.com/bheinzerling/bpemb
  [11]: https://www.kaggle.com/cpmpml/spell-checker-using-word2vec
  [12]: https://www.kaggle.com/hhstrand/hillclimb-ensembling
  [13]: https://neptune.ml/
  [14]: http://ruder.io/word-embeddings-2017/index.html
  [15]: http://ruder.io/word-embeddings-2017/index.html

EDIT: Best model on public LB was CapsuleNet closely followed by DeepMoji