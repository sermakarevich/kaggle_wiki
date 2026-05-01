# TrackML Particle Tracking Challenge (2018)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** particle_physics · **Prize:** $25,000 · **Teams:** 651

The TrackML challenge involved reconstructing charged particle trajectories from sparse detector hits across multiple layers. Winning approaches combined classical geometric modeling, unsupervised clustering, and heuristic track assignment, often leveraging pairwise hit classification. Success hinged on robust feature engineering, incorporating domain-specific physical constraints, which proved more critical than complex deep learning architectures.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [particle_physics](../../by_domain/particle_physics.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_54](solutions/rank_54/solution.md)
- [rank_xx_56580](solutions/rank_xx_56580/solution.md)
- [rank_xx_63250](solutions/rank_xx_63250/solution.md)

This particle tracking competition focused on reconstructing charged particle trajectories from sparse detector hits across multiple layers. Winning approaches largely diverged between classical geometric modeling with heuristic track assignment and unsupervised clustering pipelines, while a few leveraged lightweight neural networks for pairwise hit classification. Across the board, success hinged on robust feature engineering, domain-specific physical constraints, and strategic post-processing rather than complex deep learning architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_wesamelshamy-trackml-problem-explanation-and-data-exploration](notebooks/votes_01_wesamelshamy-trackml-problem-explanation-and-data-exploration/trackml-problem-explanation-and-data-exploration.ipynb)
- [votes_03_mikhailhushchyn-dbscan-benchmark](notebooks/votes_03_mikhailhushchyn-dbscan-benchmark/dbscan-benchmark.ipynb)
- [votes_06_jbonatt-trackml-eda-etc](notebooks/votes_06_jbonatt-trackml-eda-etc/trackml-eda-etc.ipynb)
- [votes_07_mikhailhushchyn-hough-transform](notebooks/votes_07_mikhailhushchyn-hough-transform/hough-transform.ipynb)
- [votes_08_codename007-a-very-extensive-eda-of-physics-particles-plotly](notebooks/votes_08_codename007-a-very-extensive-eda-of-physics-particles-plotly/a-very-extensive-eda-of-physics-particles-plotly.ipynb)
- [votes_09_outrunner-trackml-2-solution-example](notebooks/votes_09_outrunner-trackml-2-solution-example/trackml-2-solution-example.ipynb)
- [votes_10_mikhailhushchyn-knn-approach](notebooks/votes_10_mikhailhushchyn-knn-approach/knn-approach.ipynb)

The top-voted notebooks for the TrackML competition primarily focus on exploratory data analysis to understand detector geometry and particle kinematics, alongside rule-based and unsupervised baselines like DBSCAN and Hough Transform for track reconstruction. Several entries also demonstrate supervised machine learning approaches, including pairwise classification with dense neural networks and k-Nearest Neighbors, often incorporating coordinate transformations, hard negative mining, and test-time augmentation to handle sparse spatial data and class imbalance. Collectively, these works emphasize geometric feature engineering, physics-informed visualizations, and practical pipeline construction over complex deep learning architectures.
