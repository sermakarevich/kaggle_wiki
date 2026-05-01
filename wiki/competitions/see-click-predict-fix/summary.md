# See Click Predict Fix (2013)

**Modality:** tabular · **Task:** regression · **Metric:** rmsle · **Domain:** municipal_services · **Prize:** $4,000 · **Teams:** 530

This competition involved predicting municipal service outcomes using a combination of structured and textual data, evaluated via Root Mean Squared Logarithmic Error. Winning approaches established multi-modal baselines, combining spatial-temporal features derived from tabular data with text embeddings (e.g., GloVe) using multi-input Keras architectures. The most critical technical insight was the necessity of rigorous KFold cross-validation combined with careful feature engineering, including filtering vote thresholds and proper one-hot encoding of categorical variables.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmsle](../../by_metric/rmsle.md) · [municipal_services](../../by_domain/municipal_services.md) · [2013](../../by_year/2013.md)
**Models:** [rnn](../../by_model_family/rnn.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_6754](solutions/rank_xx_6754/solution.md)

No solution data was provided in the input to synthesize a summary. Please populate the per-solution analyses with actual model architectures, loss functions, processing steps, and insights to generate the cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_masdeval-seeclickfix](notebooks/votes_01_masdeval-seeclickfix/seeclickfix.ipynb)

The community's top-voted notebooks primarily establish a multi-modal baseline for text-tabular prediction, emphasizing rigorous EDA and spatial-temporal feature engineering. They leverage frozen GloVe embeddings for text preprocessing and combine linguistic with tabular signals using multi-input Keras architectures. Evaluation relies on KFold cross-validation and manual holdout splits, with a focus on stabilizing training through filtered vote thresholds and OneHotEncoded categorical features.
