# Melbourne University AES/MathWorks/NIH Seizure Prediction (2016)

**Modality:** time_series · **Task:** classification · **Metric:** auc · **Domain:** medical_signal · **Prize:** $20,000 · **Teams:** 477

The competition required classifying seizures from raw EEG time-series data using AUC as the primary metric. Winning solutions emphasized meticulous feature engineering, extracting diverse spectral and statistical features from short signal epochs, and training them on tree-based or kernel classifiers. The most critical technical insight was the necessity of implementing rigorous, patient-level cross-validation to prevent data leakage and ensure temporal integrity.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [medical_signal](../../by_domain/medical_signal.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)

This competition focused on predicting seizures from raw EEG signals, requiring robust handling of non-stationary physiological data and careful mitigation of data leaks in cross-validation. Winning approaches consistently relied on segmenting raw signals into optimized short epochs, extracting a diverse suite of hand-crafted spectral, statistical, and correlation-based features, and training them on tree-based or kernel classifiers. Success was driven less by complex deep learning architectures and more by meticulous feature engineering, strategic window aggregation, and rigorous validation schemes to ensure leaderboard stability.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_deepcnn-feature-extractor-matlab2python-translated](notebooks/votes_02_deepcnn-feature-extractor-matlab2python-translated/feature-extractor-matlab2python-translated.ipynb)
- [votes_03_treina-feature-extractor-matlab2python-translated](notebooks/votes_03_treina-feature-extractor-matlab2python-translated/feature-extractor-matlab2python-translated.ipynb)
- [votes_04_solomonk-single-eeg-fft-entropy](notebooks/votes_04_solomonk-single-eeg-fft-entropy/single-eeg-fft-entropy.ipynb)
- [votes_05_anokas-seizure-boosting](notebooks/votes_05_anokas-seizure-boosting/seizure-boosting.ipynb)
- [votes_06_avilesmarcel-open-mat-in-python-pandas-dataframe](notebooks/votes_06_avilesmarcel-open-mat-in-python-pandas-dataframe/open-mat-in-python-pandas-dataframe.ipynb)
- [votes_08_gauss256-let-s-put-the-auc-score-issue-to-rest](notebooks/votes_08_gauss256-let-s-put-the-auc-score-issue-to-rest/let-s-put-the-auc-score-issue-to-rest.ipynb)
- [votes_09_deepcnn-spectrogram-pairs](notebooks/votes_09_deepcnn-spectrogram-pairs/spectrogram-pairs.ipynb)
- [votes_10_asterios-proper-cross-validation](notebooks/votes_10_asterios-proper-cross-validation/proper-cross-validation.ipynb)

The top-voted notebooks collectively focus on establishing robust baselines, extracting domain-specific EEG features, and rigorously addressing data leakage through custom cross-validation strategies. They emphasize efficient parsing of MATLAB `.mat` files, combining simple statistical aggregations with advanced spectral and non-linear dynamic features for gradient boosting models. Additionally, the community highlights critical evaluation nuances, particularly regarding AUC metric aggregation and patient-level sequence splitting to ensure temporal integrity.
