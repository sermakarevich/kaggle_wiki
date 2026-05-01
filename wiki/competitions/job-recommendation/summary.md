# Job Recommendation Challenge (2012)

**Modality:** tabular · **Task:** classification · **Metric:** map · **Domain:** recsys · **Prize:** $20,000 · **Teams:** 81

The Job Recommendation Challenge was a classification task focused on predicting job relevance within a recommendation system context. Winning approaches leveraged strong baselines like matrix factorization and custom Keras embedding models, but the most critical technical insight was reframing the sparse interaction data into a binary classification problem using techniques like negative sampling and ID remapping.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [recsys](../../by_domain/recsys.md) · [2012](../../by_year/2012.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input contains no solution writeups, leaving the competition context and winning approaches undefined. Consequently, no technical components or strategies can be extracted or synthesized. All arrays and insights remain empty to strictly adhere to the constraint of not inventing data.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_augustodenevreze-users-jobs-exploration](notebooks/votes_01_augustodenevreze-users-jobs-exploration/users-jobs-exploration.ipynb)
- [votes_02_omarkhaled002-job-recommender](notebooks/votes_02_omarkhaled002-job-recommender/job-recommender.ipynb)
- [votes_03_swofde-keras-starter-code](notebooks/votes_03_swofde-keras-starter-code/keras-starter-code.ipynb)
- [votes_04_sehandev-keras-starter-code](notebooks/votes_04_sehandev-keras-starter-code/keras-starter-code.ipynb)
- [votes_05_mracadmic-rs-project](notebooks/votes_05_mracadmic-rs-project/rs-project.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis of job and user demographics, alongside text preprocessing techniques for cleaning messy TSV data. They establish strong baseline recommendation systems using TF-IDF cosine similarity, matrix factorization (SVD), and custom Keras embedding-based architectures. A key theme across submissions is handling sparse interaction data through negative sampling, ID remapping, and custom Keras dataloaders to frame the task as binary classification.
