# DecMeg2014 - Decoding the Human Brain (2014)

**Modality:** time_series · **Task:** classification · **Metric:** accuracy · **Domain:** neuroimaging · **Prize:** $5,000 · **Teams:** 267

This competition required classifying human brain states using high-dimensional MEG time-series data. Winning solutions achieved top scores by strategically implementing Hinge Loss to directly optimize the evaluation metric, rather than relying on standard cross-entropy losses. The key technical insight is that selecting a loss function tailored to the specific competition metric can be a decisive factor in maximizing performance.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [accuracy](../../by_metric/accuracy.md) · [neuroimaging](../../by_domain/neuroimaging.md) · [2014](../../by_year/2014.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_7805](solutions/rank_xx_7805/solution.md)

This competition centered on surpassing a predefined benchmark, with top-performing solutions achieving scores near 0.66100. The winning approach highlighted the strategic use of Hinge Loss to directly optimize the evaluation metric, demonstrating that targeted loss function selection can be a decisive factor in competitive performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_abdelrahmanyehia-bci-project](notebooks/votes_01_abdelrahmanyehia-bci-project/bci-project.ipynb)
- [votes_02_dimitridl-decoding-human-brain](notebooks/votes_02_dimitridl-decoding-human-brain/decoding-human-brain.ipynb)
- [votes_03_nickfury1432-decoding-human-brain-374efe](notebooks/votes_03_nickfury1432-decoding-human-brain-374efe/decoding-human-brain-374efe.ipynb)

The top notebooks primarily focus on exploratory data analysis and baseline modeling for high-dimensional MEG sensor data. Contributors demonstrate signal denoising via Gaussian Processes, stationarity testing, and mutual information scoring to rank sensor importance. A simple baseline pipeline is also provided, showing how to flatten multi-channel time-series data, apply standard filtering, and train a Support Vector Classifier for direct submission.
