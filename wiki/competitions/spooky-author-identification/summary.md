# Spooky Author Identification (2017)

**Modality:** text · **Task:** classification · **Metric:** logloss · **Domain:** authorship_attribution · **Prize:** $25,000 · **Teams:** 1,241

This competition required text classification for authorship attribution, aiming to distinguish between different authors based on provided text samples. Top solutions achieved high scores by employing feature-level ensembling, which combined diverse inputs from classical NLP vectorizers and deep learning models. The most critical insight was that success relied less on novel data engineering and more on maximizing model diversity and strategically fusing multiple feature representations.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [authorship_attribution](../../by_domain/authorship_attribution.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_45918](solutions/rank_xx_45918/solution.md)
- [rank_xx_45980](solutions/rank_xx_45980/solution.md)

This competition centered on text classification tasks where top performers achieved scores around 0.24 by leveraging diverse machine learning and deep learning architectures. Winning approaches primarily relied on feature-level ensembling, combining classical NLP vectorizers with neural networks and dimensionality reduction techniques. Success hinged on model diversity, strategic feature fusion, and efficient pipeline orchestration rather than complex data engineering.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_abhishek-approaching-almost-any-nlp-problem-on-kaggle](notebooks/votes_01_abhishek-approaching-almost-any-nlp-problem-on-kaggle/approaching-almost-any-nlp-problem-on-kaggle.ipynb)
- [votes_02_arthurtok-spooky-nlp-and-topic-modelling-tutorial](notebooks/votes_02_arthurtok-spooky-nlp-and-topic-modelling-tutorial/spooky-nlp-and-topic-modelling-tutorial.ipynb)
- [votes_03_baghern-a-deep-dive-into-sklearn-pipelines](notebooks/votes_03_baghern-a-deep-dive-into-sklearn-pipelines/a-deep-dive-into-sklearn-pipelines.ipynb)
- [votes_04_kashnitsky-vowpal-wabbit-tutorial-blazingly-fast-learning](notebooks/votes_04_kashnitsky-vowpal-wabbit-tutorial-blazingly-fast-learning/vowpal-wabbit-tutorial-blazingly-fast-learning.ipynb)
- [votes_05_sudalairajkumar-simple-feature-engg-notebook-spooky-author](notebooks/votes_05_sudalairajkumar-simple-feature-engg-notebook-spooky-author/simple-feature-engg-notebook-spooky-author.ipynb)
- [votes_06_rtatman-beginner-s-tutorial-python](notebooks/votes_06_rtatman-beginner-s-tutorial-python/beginner-s-tutorial-python.ipynb)
- [votes_07_itratrahman-nlp-tutorial-using-python](notebooks/votes_07_itratrahman-nlp-tutorial-using-python/nlp-tutorial-using-python.ipynb)
- [votes_09_enerrio-scary-nlp-with-spacy-and-keras](notebooks/votes_09_enerrio-scary-nlp-with-spacy-and-keras/scary-nlp-with-spacy-and-keras.ipynb)
- [votes_10_nzw0301-simple-keras-fasttext-val-loss-0-31](notebooks/votes_10_nzw0301-simple-keras-fasttext-val-loss-0-31/simple-keras-fasttext-val-loss-0-31.ipynb)

The top-voted notebooks collectively provide a comprehensive guide to text classification pipelines, ranging from foundational exploratory data analysis and rule-based lexical baselines to advanced feature engineering and deep learning architectures. They emphasize iterative model improvement through systematic vectorization (TF-IDF, character n-grams, FastText), dimensionality reduction (SVD), and modular preprocessing workflows. The community heavily favors stacking ensembles, hyperparameter tuning, and efficient linear models like Vowpal Wabbit for scalable prototyping.
