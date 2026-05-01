# Home Depot Product Search Relevance (2016)

**Modality:** tabular · **Task:** regression · **Metric:** rmse · **Domain:** ecommerce_search · **Prize:** $40,000 · **Teams:** 2,123

This competition required predicting the relevance score of products based on user search queries within the Home Depot e-commerce domain. Successful approaches utilized hybrid models that combined content-based features derived from product text with collaborative filtering and tree-based ensembles. The most critical technical insight was the necessity of rigorous text normalization and dimensionality reduction, such as combining TF-IDF with Truncated SVD, to effectively model noisy, real-world search data.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [ecommerce_search](../../by_domain/ecommerce_search.md) · [2016](../../by_year/2016.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_shawamar-product-recommendation-system-for-e-commerce](notebooks/votes_01_shawamar-product-recommendation-system-for-e-commerce/product-recommendation-system-for-e-commerce.ipynb)
- [votes_04_steubk-fixing-typos](notebooks/votes_04_steubk-fixing-typos/fixing-typos.ipynb)
- [votes_07_keithtrnka-data-exploration](notebooks/votes_07_keithtrnka-data-exploration/data-exploration.ipynb)
- [votes_08_nadagamal3-product-recommendation-system-for-e-commerce](notebooks/votes_08_nadagamal3-product-recommendation-system-for-e-commerce/product-recommendation-system-for-e-commerce.ipynb)

The top-voted notebooks primarily focus on building robust baselines and recommendation systems for e-commerce search relevance and product discovery. They emphasize practical text normalization, lexical feature engineering, and dimensionality reduction techniques like TF-IDF combined with Truncated SVD. Additionally, the community explores hybrid approaches that blend collaborative filtering, content-based clustering, and tree-based ensembles to handle cold-start scenarios and noisy query data.
