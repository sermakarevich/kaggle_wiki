# Jigsaw Rate Severity of Toxic Comments    (2021)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** content_moderation · **Prize:** $50,000 · **Teams:** 2,301

The competition required classifying the severity of toxic comments, demanding robust text classification models. Winning solutions utilized advanced transformer architectures like RoBERTa and DeBERTa, combined with sophisticated ensembling techniques and feature engineering from model probabilities. The most critical technical insight was the necessity of rigorous leakage prevention and using simpler models (like XGBoost or linear models) to aggregate complex, high-dimensional transformer representations.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [content_moderation](../../by_domain/content_moderation.md) · [2021](../../by_year/2021.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_52](solutions/rank_52/solution.md)

This competition focused on toxicity detection with a highly misleading public leaderboard containing only 5% of the test data, necessitating leak-free validation strategies and prioritization of internal scores over public rankings. Top solutions leveraged transformer models like RoBERTa, DeBERTa, and Luke-Roberta, often fine-tuned on external datasets, and employed advanced techniques such as extracting model probabilities as features, pairwise comment inference via RAPIDS FIL, and diverse ensembling methods including weighted rank averages and range-based blending. Key success factors included rigorous data processing to prevent leakage, strategic multi-stage fine-tuning orders, and the use of linear or XGBoost models to aggregate complex transformer representations.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_debarshichanda-pytorch-w-b-jigsaw-starter](notebooks/votes_01_debarshichanda-pytorch-w-b-jigsaw-starter/pytorch-w-b-jigsaw-starter.ipynb)
- [votes_02_yanhf16-0-9-try-better-parameters-better-score](notebooks/votes_02_yanhf16-0-9-try-better-parameters-better-score/0-9-try-better-parameters-better-score.ipynb)
- [votes_03_nkitgupta-text-representations](notebooks/votes_03_nkitgupta-text-representations/text-representations.ipynb)
- [votes_04_thomasdubail-jigsaw-ensemble-best-public-sub-0-898](notebooks/votes_04_thomasdubail-jigsaw-ensemble-best-public-sub-0-898/jigsaw-ensemble-best-public-sub-0-898.ipynb)
- [votes_05_julian3833-jigsaw-incredibly-simple-naive-bayes-0-768](notebooks/votes_05_julian3833-jigsaw-incredibly-simple-naive-bayes-0-768/jigsaw-incredibly-simple-naive-bayes-0-768.ipynb)
- [votes_06_samarthagarwal23-mega-b-ridge-to-the-top-lb-0-85](notebooks/votes_06_samarthagarwal23-mega-b-ridge-to-the-top-lb-0-85/mega-b-ridge-to-the-top-lb-0-85.ipynb)
- [votes_07_debarshichanda-0-816-jigsaw-inference](notebooks/votes_07_debarshichanda-0-816-jigsaw-inference/0-816-jigsaw-inference.ipynb)
- [votes_08_leolu1998-jigsaw-ensemble-tfidf-bert](notebooks/votes_08_leolu1998-jigsaw-ensemble-tfidf-bert/jigsaw-ensemble-tfidf-bert.ipynb)
- [votes_09_sytuannguyen-overfitting-lb-is-easier-than-solving-the-problem](notebooks/votes_09_sytuannguyen-overfitting-lb-is-easier-than-solving-the-problem/overfitting-lb-is-easier-than-solving-the-problem.ipynb)
- [votes_10_nkitgupta-jigsaw-ridge-ensemble-tfidf-fasttext-0-868](notebooks/votes_10_nkitgupta-jigsaw-ridge-ensemble-tfidf-fasttext-0-868/jigsaw-ridge-ensemble-tfidf-fasttext-0-868.ipynb)

The community's top-voted notebooks primarily focus on establishing strong baselines using traditional machine learning (TF-IDF + Ridge/LinearRegression) and transformer architectures (RoBERTa), alongside sophisticated ensemble strategies that blend multiple pipelines and optimize weights via rank transformations. Authors heavily emphasize text preprocessing techniques, including regex cleaning, custom tokenization, and embedding integration (FastText), while also sharing practical competition tactics like class imbalance mitigation, cross-validation setups, and leaderboard manipulation. Together, these notebooks demonstrate that careful feature engineering, strategic model blending, and robust validation metrics often outperform complex architectures alone.
