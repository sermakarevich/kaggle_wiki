# NeurIPS - Ariel Data Challenge 2024 (2024)

**Modality:** multimodal · **Task:** regression · **Metric:** other · **Domain:** astronomy · **Prize:** $50,000 · **Teams:** 1,151

The competition required estimating exoplanet atmospheric compositions and transit depths from low signal-to-noise synthetic spectroscopic data. Winning solutions employed hybrid modeling strategies combining classical polynomial fitting, Gaussian Processes, and neural networks, all built upon rigorous signal preprocessing. The most critical insight was that success depended less on complex deep learning and more on domain-specific, simulator-aware artifact detection and robust uncertainty calibration.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [astronomy](../../by_domain/astronomy.md) · [2024](../../by_year/2024.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)

The Ariel Data Challenge 2024 focused on estimating exoplanet transit depths and atmospheric compositions from low signal-to-noise synthetic spectroscopic data, heavily penalizing distribution shifts between training and test sets. Winning approaches predominantly combined rigorous signal preprocessing (handling hot/dead pixels, foreground contamination, and polynomial drift) with hybrid modeling strategies that blended classical polynomial fitting, Gaussian Processes, and lightweight neural networks. Success hinged on simulator-aware artifact detection, dynamic uncertainty calibration, and robust validation strategies that prioritized leaderboard alignment over strict cross-validation metrics.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gordonyip-host-starter-solution](notebooks/votes_01_gordonyip-host-starter-solution/host-starter-solution.ipynb)
- [votes_02_gordonyip-update-calibrating-and-binning-astronomical-data](notebooks/votes_02_gordonyip-update-calibrating-and-binning-astronomical-data/update-calibrating-and-binning-astronomical-data.ipynb)
- [votes_03_sergeifironov-ariel-only-correlation](notebooks/votes_03_sergeifironov-ariel-only-correlation/ariel-only-correlation.ipynb)
- [votes_04_gromml-neurips-scale-sigmas](notebooks/votes_04_gromml-neurips-scale-sigmas/neurips-scale-sigmas.ipynb)
- [votes_05_vitalykudelya-neurips-ariel-data-correlation-parallel-scale](notebooks/votes_05_vitalykudelya-neurips-ariel-data-correlation-parallel-scale/neurips-ariel-data-correlation-parallel-scale.ipynb)
- [votes_06_ambrosm-adc24-intro-training](notebooks/votes_06_ambrosm-adc24-intro-training/adc24-intro-training.ipynb)
- [votes_07_ambrosm-adc24-intro-inference](notebooks/votes_07_ambrosm-adc24-intro-inference/adc24-intro-inference.ipynb)
- [votes_08_hideyukizushi-ad24-train-inf-ridge-addfe-lb-441](notebooks/votes_08_hideyukizushi-ad24-train-inf-ridge-addfe-lb-441/ad24-train-inf-ridge-addfe-lb-441.ipynb)
- [votes_09_ambrosm-adc24-quickstart](notebooks/votes_09_ambrosm-adc24-quickstart/adc24-quickstart.ipynb)
- [votes_10_xiaocao123-ariel-data-challenge-2024](notebooks/votes_10_xiaocao123-ariel-data-challenge-2024/ariel-data-challenge-2024.ipynb)

The top-voted notebooks for the Ariel Data Challenge 2024 predominantly focus on rigorous astronomical calibration pipelines, physics-driven optimization baselines, and simple linear models applied to carefully engineered temporal features. While a few entries explore custom CNN architectures for spectral reconstruction, the community heavily favors interpretable, domain-specific signal processing and uncertainty calibration over complex deep learning. Collectively, they demonstrate that precise detector corrections, differential photometry, and strategic feature aggregation often outperform naive machine learning approaches.
