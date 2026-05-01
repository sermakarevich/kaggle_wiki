# Google Smartphone Decimeter Challenge 2022 (2022)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** geospatial_positioning · **Prize:** $10,000 · **Teams:** 573

The challenge required achieving high-precision geospatial positioning from noisy, device-specific smartphone GNSS logs under complex urban conditions. Winning solutions bypassed standard deep learning, relying instead on deterministic, physics-based optimization techniques like Factor Graph Optimization and custom Kalman filtering. Success fundamentally depended on meticulous device-specific calibration, robust signal processing, and strategic ensembling of multiple base solutions.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [geospatial_positioning](../../by_domain/geospatial_positioning.md) · [2022](../../by_year/2022.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_26](solutions/rank_26/solution.md)

The Google Smartphone Decimeter Challenge focused on achieving high-precision positioning from noisy, device-specific smartphone GNSS logs under challenging urban conditions. Winning approaches predominantly eschewed standard neural networks in favor of physics-based optimization, leveraging Factor Graph Optimization, custom Kalman smoothers, and RTKLIB pipelines. Success hinged on meticulous device-specific calibration, robust handling of missing ADR/Doppler data, and strategic ensembling of multiple parameter configurations or base station solutions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_taroz1461-carrier-smoothing-robust-wls-kalman-smoother](notebooks/votes_01_taroz1461-carrier-smoothing-robust-wls-kalman-smoother/carrier-smoothing-robust-wls-kalman-smoother.ipynb)
- [votes_02_saitodevel01-gsdc2-baseline-submission](notebooks/votes_02_saitodevel01-gsdc2-baseline-submission/gsdc2-baseline-submission.ipynb)
- [votes_03_mehrankazeminia-gsdc22-coordinate-with-nearestneighbors](notebooks/votes_03_mehrankazeminia-gsdc22-coordinate-with-nearestneighbors/gsdc22-coordinate-with-nearestneighbors.ipynb)
- [votes_04_robikscube-smartphone-competition-2022-twitch-stream](notebooks/votes_04_robikscube-smartphone-competition-2022-twitch-stream/smartphone-competition-2022-twitch-stream.ipynb)
- [votes_05_timeverett-getting-started-with-rtklib](notebooks/votes_05_timeverett-getting-started-with-rtklib/getting-started-with-rtklib.ipynb)
- [votes_06_ravishah1-gsdc2-savgol-filter-outlier-removal-with-bo](notebooks/votes_06_ravishah1-gsdc2-savgol-filter-outlier-removal-with-bo/gsdc2-savgol-filter-outlier-removal-with-bo.ipynb)
- [votes_07_saurabhbagchi-carrier-smoothing-robust-wls-kalman-smootherv2](notebooks/votes_07_saurabhbagchi-carrier-smoothing-robust-wls-kalman-smootherv2/carrier-smoothing-robust-wls-kalman-smootherv2.ipynb)
- [votes_08_cbeaud-gsdc22-coordinate-with-nearestneighbors-v3](notebooks/votes_08_cbeaud-gsdc22-coordinate-with-nearestneighbors-v3/gsdc22-coordinate-with-nearestneighbors-v3.ipynb)
- [votes_09_cbeaud-gsdc22-coordinate-with-nearestneighbors-v2](notebooks/votes_09_cbeaud-gsdc22-coordinate-with-nearestneighbors-v2/gsdc22-coordinate-with-nearestneighbors-v2.ipynb)
- [votes_10_tanxxx-vote-coordinate-with-nearestneighbor-new](notebooks/votes_10_tanxxx-vote-coordinate-with-nearestneighbor-new/vote-coordinate-with-nearestneighbor-new.ipynb)

The community's top-voted notebooks focus on deterministic GNSS positioning pipelines, mathematical baselines for coordinate conversion and timestamp alignment, and novel post-processing ensembling techniques using row-wise nearest-neighbor blending. They emphasize signal processing, outlier handling, and adaptive coordinate weighting over complex machine learning architectures. Readers are guided through satellite filtering, carrier smoothing, robust optimization, and proximity-based prediction fusion to maximize leaderboard scores.
