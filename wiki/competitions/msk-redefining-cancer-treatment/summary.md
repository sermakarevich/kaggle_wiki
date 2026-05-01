# Personalized Medicine: Redefining Cancer Treatment (2017)

**Modality:** text · **Task:** classification · **Metric:** logloss · **Domain:** genetics · **Prize:** $15,000 · **Teams:** 1,386

The competition required classifying genetic mutations using textual data within the domain of personalized medicine. Community approaches focused on NLP feature engineering, combining traditional vectorization (TF-IDF, Word2Vec) and dimensionality reduction (PCA) with robust models like XGBoost. The most critical technical insight was the necessity of addressing severe class imbalance and text sparsity, while also being cautious of public leaderboard reliability.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [genetics](../../by_domain/genetics.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_reiinakano-basic-nlp-bag-of-words-tf-idf-word2vec-lstm](notebooks/votes_02_reiinakano-basic-nlp-bag-of-words-tf-idf-word2vec-lstm/basic-nlp-bag-of-words-tf-idf-word2vec-lstm.ipynb)
- [votes_03_dextrousjinx-brief-insight-on-genetic-variations](notebooks/votes_03_dextrousjinx-brief-insight-on-genetic-variations/brief-insight-on-genetic-variations.ipynb)
- [votes_04_chanchal24-alternate-medicine-recommendation-system](notebooks/votes_04_chanchal24-alternate-medicine-recommendation-system/alternate-medicine-recommendation-system.ipynb)
- [votes_05_sudalairajkumar-simple-exploration-notebook-personalized-medicine](notebooks/votes_05_sudalairajkumar-simple-exploration-notebook-personalized-medicine/simple-exploration-notebook-personalized-medicine.ipynb)
- [votes_06_alyosama-doc2vec-with-keras-0-77](notebooks/votes_06_alyosama-doc2vec-with-keras-0-77/doc2vec-with-keras-0-77.ipynb)
- [votes_07_miracl16-basic-xgboost-tfidf-russian-version](notebooks/votes_07_miracl16-basic-xgboost-tfidf-russian-version/basic-xgboost-tfidf-russian-version.ipynb)
- [votes_08_bhuvaneshwaran-redefining-cancer-treatment-linear-svc](notebooks/votes_08_bhuvaneshwaran-redefining-cancer-treatment-linear-svc/redefining-cancer-treatment-linear-svc.ipynb)
- [votes_09_umutto-preliminary-data-analysis-using-word2vec](notebooks/votes_09_umutto-preliminary-data-analysis-using-word2vec/preliminary-data-analysis-using-word2vec.ipynb)
- [votes_10_danofer-genetic-variants-to-protein-features](notebooks/votes_10_danofer-genetic-variants-to-protein-features/genetic-variants-to-protein-features.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis, baseline modeling, and NLP feature engineering for genetic mutation classification. Contributors extensively experiment with traditional vectorization techniques (TF-IDF, Word2Vec, Doc2Vec), dimensionality reduction (TruncatedSVD, PCA), and tabular/text fusion strategies. While simple linear models and XGBoost establish strong baselines, several notebooks highlight the critical impact of class imbalance, text sparsity, and the unreliability of public leaderboard metrics.
