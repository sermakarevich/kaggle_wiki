# American Epilepsy Society Seizure Prediction Challenge (2014)

**Modality:** time_series · **Task:** classification · **Metric:** auc · **Domain:** medical_neurology · **Prize:** $25,000 · **Teams:** 504

This competition required predicting seizures from raw EEG time-series data using an AUC metric. Winning solutions focused on optimizing robust cross-validation pipelines and leveraging deep learning models applied to spectrogram representations of the signals. The most critical technical insight was the necessity of integrating advanced signal processing, such as wavelet and fractal analysis, with standard CNN architectures to extract meaningful physiological features.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [medical_neurology](../../by_domain/medical_neurology.md) · [2014](../../by_year/2014.md)
**Models:** [rnn](../../by_model_family/rnn.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_11024](solutions/rank_xx_11024/solution.md)
- [rank_xx_11129](solutions/rank_xx_11129/solution.md)
- [rank_xx_19119](solutions/rank_xx_19119/solution.md)

This competition emphasized robust data splitting and pipeline optimization to mitigate overfitting and accelerate training. Winning approaches primarily leveraged scikit-learn to implement custom cross-validation rules, alongside parallelized data input/output techniques to streamline the overall workflow.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ahernandez1-american-epilepsy-society-seizure-a-playground](notebooks/votes_01_ahernandez1-american-epilepsy-society-seizure-a-playground/american-epilepsy-society-seizure-a-playground.ipynb)
- [votes_02_m0nika-seizurecnn](notebooks/votes_02_m0nika-seizurecnn/seizurecnn.ipynb)
- [votes_03_mpwolke-epilepsy-mat-file](notebooks/votes_03_mpwolke-epilepsy-mat-file/epilepsy-mat-file.ipynb)
- [votes_04_nizarislah-american-epilepsy-society-seizure-prediction](notebooks/votes_04_nizarislah-american-epilepsy-society-seizure-prediction/american-epilepsy-society-seizure-prediction.ipynb)
- [votes_05_widhiwinata-seizurecnn](notebooks/votes_05_widhiwinata-seizurecnn/seizurecnn.ipynb)
- [votes_06_kiran3799-epilepsy-prediction-notebook](notebooks/votes_06_kiran3799-epilepsy-prediction-notebook/epilepsy-prediction-notebook.ipynb)
- [votes_07_ayushi97-stft-seizure](notebooks/votes_07_ayushi97-stft-seizure/stft-seizure.ipynb)
- [votes_08_narnedheeraj-american-epilepsy-seizure-prediction](notebooks/votes_08_narnedheeraj-american-epilepsy-seizure-prediction/american-epilepsy-seizure-prediction.ipynb)
- [votes_09_mnaczk-seizurecnn-timed-cupy-cusignal](notebooks/votes_09_mnaczk-seizurecnn-timed-cupy-cusignal/seizurecnn-timed-cupy-cusignal.ipynb)
- [votes_10_gianmarcoguarnier-fractal-analysis-on-dog-ieeg-data](notebooks/votes_10_gianmarcoguarnier-fractal-analysis-on-dog-ieeg-data/fractal-analysis-on-dog-ieeg-data.ipynb)

The community's top-voted notebooks for this EEG seizure prediction competition primarily establish baseline pipelines that convert raw `.mat` time-series signals into 2D spectrogram representations for standard CNN architectures. Alongside these deep learning baselines, several notebooks explore alternative feature extraction strategies, including wavelet-based entropy metrics and fractal dimension analysis, while others focus on GPU-accelerated signal processing and rigorous data validation. Collectively, they emphasize bridging physiological signal processing with computer vision techniques, highlighting the limitations of raw visual inspection and the necessity of careful normalization and holdout validation schemes.
