# RecSys2013: Yelp Business Rating Prediction (2013)

**Modality:** tabular · **Task:** regression · **Metric:** rmse · **Domain:** recommendation_systems · **Prize:** $500 · **Teams:** 158

This competition required predicting continuous Yelp business ratings using tabular and textual data. Community approaches established strong NLP baselines, primarily utilizing scikit-learn pipelines and Multinomial Naive Bayes on review text. The most critical technical insight was the necessity of filtering the dataset to focus on extreme ratings (1 and 5 stars) and systematically comparing text vectorization strategies like CountVectorizer and TF-IDF.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [recommendation_systems](../../by_domain/recommendation_systems.md) · [2013](../../by_year/2013.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_eduardomarinho44-npl-model-yelp-comp](notebooks/votes_02_eduardomarinho44-npl-model-yelp-comp/npl-model-yelp-comp.ipynb)
- [votes_03_canerglcn-nlp-yelp-nb-svm-rforest-10crossvalidation](notebooks/votes_03_canerglcn-nlp-yelp-nb-svm-rforest-10crossvalidation/nlp-yelp-nb-svm-rforest-10crossvalidation.ipynb)
- [votes_04_bharathkumarkathula-yelp-nlp](notebooks/votes_04_bharathkumarkathula-yelp-nlp/yelp-nlp.ipynb)
- [votes_05_yellowberry-yelp-nlp](notebooks/votes_05_yellowberry-yelp-nlp/yelp-nlp.ipynb)

The top Kaggle notebooks for this competition focus on establishing robust NLP baselines for binary sentiment classification on Yelp reviews, primarily leveraging scikit-learn pipelines with Multinomial Naive Bayes. They emphasize exploratory data analysis on review lengths and rating distributions, while systematically comparing text vectorization strategies like CountVectorizer and TF-IDF. A consistent community finding is that filtering to extreme ratings (1 and 5 stars) and empirically validating vectorization choices are critical for reliable performance benchmarks.
