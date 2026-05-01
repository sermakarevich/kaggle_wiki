# Toxic Comment Classification Challenge (2017)

**Modality:** text · **Task:** classification · **Metric:** auc · **Domain:** online_safety · **Prize:** $35,000 · **Teams:** 4,539

The Toxic Comment Classification Challenge required classifying multi-label toxicity in online text data. Winning solutions relied on ensembling diverse deep learning architectures, such as RNNs and CNNs, combined with pre-trained embeddings and extensive data augmentation. Success was ultimately driven by rigorous cross-validation, strategic model blending, and effectively managing the train-test distribution gap.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [online_safety](../../by_domain/online_safety.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_xx_47964](solutions/rank_xx_47964/solution.md)
- [rank_xx_48836](solutions/rank_xx_48836/solution.md)
- [rank_xx_51058](solutions/rank_xx_51058/solution.md)
- [rank_xx_52644](solutions/rank_xx_52644/solution.md)

This competition focused on classifying toxic online comments, where top performers consistently leveraged rich textual representations and extensive data augmentation to bridge train-test distribution gaps. Winning approaches heavily favored ensembling diverse architectures—primarily RNNs, CNNs, and tree-based models—combined with pre-trained word embeddings (FastText, GloVe) and translation-based augmentations. Success ultimately hinged on rigorous cross-validation, strategic model blending, and careful handling of out-of-vocabulary mismatches rather than relying on a single monolithic architecture.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jhoward-nb-svm-strong-linear-baseline](notebooks/votes_01_jhoward-nb-svm-strong-linear-baseline/nb-svm-strong-linear-baseline.ipynb)
- [votes_02_jagangupta-stop-the-s-toxic-comments-eda](notebooks/votes_02_jagangupta-stop-the-s-toxic-comments-eda/stop-the-s-toxic-comments-eda.ipynb)
- [votes_03_sbongo-for-beginners-tackling-toxic-using-keras](notebooks/votes_03_sbongo-for-beginners-tackling-toxic-using-keras/for-beginners-tackling-toxic-using-keras.ipynb)
- [votes_05_jhoward-improved-lstm-baseline-glove-dropout](notebooks/votes_05_jhoward-improved-lstm-baseline-glove-dropout/improved-lstm-baseline-glove-dropout.ipynb)
- [votes_07_rhodiumbeng-classifying-multi-label-comments-0-9741-lb](notebooks/votes_07_rhodiumbeng-classifying-multi-label-comments-0-9741-lb/classifying-multi-label-comments-0-9741-lb.ipynb)
- [votes_08_jhoward-minimal-lstm-nb-svm-baseline-ensemble](notebooks/votes_08_jhoward-minimal-lstm-nb-svm-baseline-ensemble/minimal-lstm-nb-svm-baseline-ensemble.ipynb)
- [votes_09_sbongo-do-pretrained-embeddings-give-you-the-extra-edge](notebooks/votes_09_sbongo-do-pretrained-embeddings-give-you-the-extra-edge/do-pretrained-embeddings-give-you-the-extra-edge.ipynb)
- [votes_10_eashish-bidirectional-gru-with-convolution](notebooks/votes_10_eashish-bidirectional-gru-with-convolution/bidirectional-gru-with-convolution.ipynb)

The community's top-voted notebooks primarily establish strong linear and deep learning baselines for multi-label toxic comment classification, emphasizing effective text preprocessing, TF-IDF feature engineering, and strategic use of pre-trained embeddings. They extensively explore problem transformation techniques like Binary Relevance and Classifier Chains, while highlighting the critical importance of model diversity and simple probability averaging for early-stage ensemble gains.
