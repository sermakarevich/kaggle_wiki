# Otto Group Product Classification Challenge (2015)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** ecommerce · **Prize:** $10,000 · **Teams:** 3,507

This competition required classifying e-commerce products using tabular data, optimizing for multiclass loss. Top-performing solutions combined the speed of gradient boosting methods with optimized neural networks, focusing on efficiency and strong leaderboard scores. The most critical technical insight was the necessity of systematic probability calibration and hyperparameter tuning to minimize log-loss effectively.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [ecommerce](../../by_domain/ecommerce.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

This competition attracted diverse approaches ranging from rapid baseline implementations to optimized deep learning architectures. Winning and high-ranking strategies prioritized speed and efficiency, leveraging gradient boosting and neural networks with specific normalization and activation techniques to achieve strong leaderboard scores with minimal training time.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_05_jiuzhang-ai-camp-neural-networks-otto](notebooks/votes_05_jiuzhang-ai-camp-neural-networks-otto/ai-camp-neural-networks-otto.ipynb)
- [votes_07_innixma-autogluon-rapids-top-1](notebooks/votes_07_innixma-autogluon-rapids-top-1/autogluon-rapids-top-1.ipynb)
- [votes_08_threecourse-gbdt-implementation-kaggle-days-tokyo](notebooks/votes_08_threecourse-gbdt-implementation-kaggle-days-tokyo/gbdt-implementation-kaggle-days-tokyo.ipynb)
- [votes_09_jiuzhang-ai-camp-neural-networks-otto-homework](notebooks/votes_09_jiuzhang-ai-camp-neural-networks-otto-homework/ai-camp-neural-networks-otto-homework.ipynb)
- [votes_10_mok0na-tc1-projet-otto-xgboost](notebooks/votes_10_mok0na-tc1-projet-otto-xgboost/tc1-projet-otto-xgboost.ipynb)

The top-voted notebooks collectively focus on establishing robust baselines for tabular classification, emphasizing rapid experimentation with AutoML, neural networks, and gradient boosting. They extensively cover exploratory data analysis, probability calibration, and systematic hyperparameter tuning to optimize log-loss. Additionally, they explore advanced ensemble weighting techniques and from-scratch algorithm implementations to demystify core machine learning mechanics.
