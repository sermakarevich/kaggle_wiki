# Quora Question Pairs (2017)

**Modality:** text · **Task:** classification · **Metric:** logloss · **Domain:** nlp_similarity · **Prize:** $25,000 · **Teams:** 3,295

The Quora Question Pairs competition required classifying semantic similarity between pairs of questions, demanding robust handling of text variations and structural relationships. Winning solutions combined extensive NLP feature engineering with multi-layer stacking ensembles of diverse models. The most critical technical insight was the necessity of enforcing order-invariant representations and rigorously mitigating train/test distribution mismatches.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [nlp_similarity](../../by_domain/nlp_similarity.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_24](solutions/rank_24/solution.md)
- [rank_xx_32313](solutions/rank_xx_32313/solution.md)

This competition focused on determining semantic similarity between Quora question pairs, requiring robust handling of text variations, distribution shifts, and graph-based structural relationships. Winning approaches consistently combined extensive NLP and graph feature engineering with multi-layer stacking ensembles of tree-based, linear, and deep learning models. Success heavily depended on mitigating train/test distribution mismatches, enforcing order-invariant representations, and carefully calibrating predictions across multiple stacking layers.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_anokas-data-analysis-xgboost-starter-0-35460-lb](notebooks/votes_01_anokas-data-analysis-xgboost-starter-0-35460-lb/data-analysis-xgboost-starter-0-35460-lb.ipynb)
- [votes_02_rajmehra03-a-detailed-explanation-of-keras-embedding-layer](notebooks/votes_02_rajmehra03-a-detailed-explanation-of-keras-embedding-layer/a-detailed-explanation-of-keras-embedding-layer.ipynb)
- [votes_04_philschmidt-quora-eda-model-selection-roc-pr-plots](notebooks/votes_04_philschmidt-quora-eda-model-selection-roc-pr-plots/quora-eda-model-selection-roc-pr-plots.ipynb)
- [votes_05_cpmpml-spell-checker-using-word2vec](notebooks/votes_05_cpmpml-spell-checker-using-word2vec/spell-checker-using-word2vec.ipynb)
- [votes_06_jeffd23-visualizing-word-vectors-with-t-sne](notebooks/votes_06_jeffd23-visualizing-word-vectors-with-t-sne/visualizing-word-vectors-with-t-sne.ipynb)
- [votes_07_sudalairajkumar-simple-leaky-exploration-notebook-quora](notebooks/votes_07_sudalairajkumar-simple-leaky-exploration-notebook-quora/simple-leaky-exploration-notebook-quora.ipynb)
- [votes_08_jturkewitz-magic-features-0-03-gain](notebooks/votes_08_jturkewitz-magic-features-0-03-gain/magic-features-0-03-gain.ipynb)
- [votes_09_liananapalkova-simply-about-word2vec](notebooks/votes_09_liananapalkova-simply-about-word2vec/simply-about-word2vec.ipynb)
- [votes_10_currie32-the-importance-of-cleaning-text](notebooks/votes_10_currie32-the-importance-of-cleaning-text/the-importance-of-cleaning-text.ipynb)

The community's top-voted notebooks collectively focus on exploratory data analysis, baseline modeling, and feature engineering for text similarity tasks, with a strong emphasis on handling class imbalance and leveraging pre-trained embeddings. Contributors demonstrate how simple lexical overlap metrics, global question frequencies, and careful text normalization can significantly boost performance without complex architectures. Additionally, several notebooks serve as educational tutorials on embedding mechanics, visualization techniques, and backend selection for stable training.
