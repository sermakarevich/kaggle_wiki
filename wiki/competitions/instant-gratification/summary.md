# Instant Gratification (2019)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** unknown · **Prize:** $5,000 · **Teams:** 1,818

This classification competition required modeling a tabular dataset where the most effective solutions combined iterative pseudo-labeling with foundational models like QDA and GMM. Winning approaches demonstrated that strategic threshold selection and simple pipelines often outperformed complex deep learning architectures. The single most critical insight was recognizing the dataset's inherent partitioned or grouped structure, necessitating group-wise modeling and variance thresholding to mitigate global feature sparsity.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [unknown](../../by_domain/unknown.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)

The competition centers on classification tasks where iterative pseudo-labeling and clustering techniques proved highly effective. Winning approaches relied on straightforward pipelines combining Quadratic Discriminant Analysis (QDA) and Gaussian Mixture Models (GMM) to generate and refine labels, demonstrating that minimal hyperparameter tuning and strategic threshold selection can yield top-tier results.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cdeotte-pseudo-labeling-qda-0-969](notebooks/votes_01_cdeotte-pseudo-labeling-qda-0-969/pseudo-labeling-qda-0-969.ipynb)
- [votes_02_cdeotte-support-vector-machine-0-925](notebooks/votes_02_cdeotte-support-vector-machine-0-925/support-vector-machine-0-925.ipynb)
- [votes_03_cdeotte-logistic-regression-0-800](notebooks/votes_03_cdeotte-logistic-regression-0-800/logistic-regression-0-800.ipynb)
- [votes_04_rohandeysarkar-instant-gratification-qda](notebooks/votes_04_rohandeysarkar-instant-gratification-qda/instant-gratification-qda.ipynb)
- [votes_05_speedwagon-quadratic-discriminant-analysis](notebooks/votes_05_speedwagon-quadratic-discriminant-analysis/quadratic-discriminant-analysis.ipynb)
- [votes_06_cdeotte-private-lb-probing-0-950](notebooks/votes_06_cdeotte-private-lb-probing-0-950/private-lb-probing-0-950.ipynb)
- [votes_08_christofhenkel-graphicallasso-gaussianmixture](notebooks/votes_08_christofhenkel-graphicallasso-gaussianmixture/graphicallasso-gaussianmixture.ipynb)
- [votes_09_mhviraf-synthetic-data-for-next-instant-gratification](notebooks/votes_09_mhviraf-synthetic-data-for-next-instant-gratification/synthetic-data-for-next-instant-gratification.ipynb)
- [votes_10_cdeotte-3-clusters-per-class-0-975](notebooks/votes_10_cdeotte-3-clusters-per-class-0-975/3-clusters-per-class-0-975.ipynb)

The community's top-voted notebooks primarily focus on tutorial-style explorations and ensemble strategies that exploit the competition's hidden grouped structure. Contributors consistently identify a partitioned dataset architecture, applying variance thresholding and group-wise modeling to overcome global feature sparsity. Techniques range from simple probabilistic baselines and pseudo-labeling to advanced stacking pipelines and synthetic data validation, emphasizing mathematical alignment and structural probing over complex architectures.
