# Quora Insincere Questions Classification (2018)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** text_classification · **Prize:** $25,000 · **Teams:** 4,037

This competition required classifying text to determine if questions were sincere or insincere, demanding robust text preprocessing and careful ensemble calibration. Winning strategies utilized lightweight recurrent architectures like Bi-LSTMs combined with statistical features, emphasizing ensemble averaging over deep architectural complexity. The most critical insight was that creative data engineering, such as web scraping to expand labeled data, and stable cross-validation often provided greater performance gains than model scaling.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [text_classification](../../by_domain/text_classification.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)

The Quora Insincere Questions Classification competition demanded robust text preprocessing, custom embedding strategies, and careful ensemble calibration to handle high F1 score variance across splits. Winning approaches predominantly combined lightweight recurrent architectures (Bi-LSTMs/Bi-GRUs) with statistical features, emphasizing rank-averaging, seed averaging, or checkpoint ensembling over architectural complexity. A standout strategy involved unconventional data acquisition via web scraping to bypass label limitations, highlighting that creative data engineering and stable cross-validation often outweigh model scaling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sudalairajkumar-a-look-at-different-embeddings](notebooks/votes_01_sudalairajkumar-a-look-at-different-embeddings/a-look-at-different-embeddings.ipynb)
- [votes_02_christofhenkel-how-to-preprocessing-when-using-embeddings](notebooks/votes_02_christofhenkel-how-to-preprocessing-when-using-embeddings/how-to-preprocessing-when-using-embeddings.ipynb)
- [votes_03_shujian-single-rnn-with-4-folds-clr](notebooks/votes_03_shujian-single-rnn-with-4-folds-clr/single-rnn-with-4-folds-clr.ipynb)
- [votes_04_rajmehra03-a-detailed-explanation-of-keras-embedding-layer](notebooks/votes_04_rajmehra03-a-detailed-explanation-of-keras-embedding-layer/a-detailed-explanation-of-keras-embedding-layer.ipynb)
- [votes_05_sudalairajkumar-simple-exploration-notebook-qiqc](notebooks/votes_05_sudalairajkumar-simple-exploration-notebook-qiqc/simple-exploration-notebook-qiqc.ipynb)
- [votes_06_jannen-reaching-0-7-fork-from-bilstm-attention-kfold](notebooks/votes_06_jannen-reaching-0-7-fork-from-bilstm-attention-kfold/reaching-0-7-fork-from-bilstm-attention-kfold.ipynb)
- [votes_07_gmhost-gru-capsule](notebooks/votes_07_gmhost-gru-capsule/gru-capsule.ipynb)
- [votes_08_hung96ad-pytorch-starter](notebooks/votes_08_hung96ad-pytorch-starter/pytorch-starter.ipynb)
- [votes_09_artgor-text-modelling-in-pytorch](notebooks/votes_09_artgor-text-modelling-in-pytorch/text-modelling-in-pytorch.ipynb)
- [votes_10_theoviel-improve-your-score-with-some-text-preprocessing](notebooks/votes_10_theoviel-improve-your-score-with-some-text-preprocessing/improve-your-score-with-some-text-preprocessing.ipynb)

The community's top-voted notebooks primarily focus on robust text classification pipelines for highly imbalanced datasets, emphasizing aggressive preprocessing to maximize pre-trained embedding coverage. Contributors extensively experiment with RNN-based architectures (LSTM, GRU), capsule networks, and attention mechanisms, often blending multiple embedding sources like GloVe and Paragram. A strong consensus emerges around optimizing classification thresholds for F1-score, leveraging stratified cross-validation, and carefully aligning tokenization with embedding vocabulary constraints.
