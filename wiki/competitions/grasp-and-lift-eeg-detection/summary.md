# Grasp-and-Lift EEG Detection (2015)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** neurophysiology · **Prize:** $10,000 · **Teams:** 378

The competition required classifying grasp-and-lift movements from EEG signals, utilizing tabular time-series data. Winning solutions employed custom CNN and RNN architectures combined with sophisticated ensembling strategies, such as weighted averaging and hierarchical pipelines. The most critical insight was that success hinged on maximizing prediction diversity and extending training time through architectural modifications rather than optimizing any single model.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [neurophysiology](../../by_domain/neurophysiology.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_xx_16288](solutions/rank_xx_16288/solution.md)
- [rank_xx_16479](solutions/rank_xx_16479/solution.md)
- [rank_xx_16617](solutions/rank_xx_16617/solution.md)

This competition focused on EEG signal detection and classification, where top performers leveraged custom neural architectures like CNNs, RCNNs, and RNNs tailored for temporal physiological data. Winning approaches consistently emphasized sophisticated ensembling strategies—ranging from multi-level hierarchical pipelines to greedy forward selection and weighted averaging of dozens of models—over relying on a single monolithic network. Ultimately, success was driven by architectural modifications that preserved temporal precision, prioritizing prediction diversity and extended training over raw individual model scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_banggiangle-cnn-eeg-pytorch](notebooks/votes_01_banggiangle-cnn-eeg-pytorch/cnn-eeg-pytorch.ipynb)
- [votes_06_widhiwinata-grasp-and-lift-movement-detection-with-dl](notebooks/votes_06_widhiwinata-grasp-and-lift-movement-detection-with-dl/grasp-and-lift-movement-detection-with-dl.ipynb)
- [votes_09_nefiseuysal-grasp-and-lift-movement-detection-with-ml](notebooks/votes_09_nefiseuysal-grasp-and-lift-movement-detection-with-ml/grasp-and-lift-movement-detection-with-ml.ipynb)

The top-voted notebooks predominantly focus on establishing robust baselines for EEG-based grasp and lift movement detection, leveraging a mix of signal processing techniques, traditional machine learning, and lightweight deep learning architectures. Contributors emphasize practical data handling strategies—such as chunking, sliding windows, and causal filtering—to manage sparse, noisy time-series data, while also exploring spatial filtering methods like CSP and xDAWN to isolate motor cortex activity. Across the collection, simple linear models and 1D CNNs consistently serve as strong starting points, with notable attention paid to gradient stabilization, subject-specific validation schemes, and efficient memory management for large CSV datasets.
