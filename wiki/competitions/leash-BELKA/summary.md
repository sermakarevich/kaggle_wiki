# NeurIPS 2024 - Predict New Medicines with BELKA (2024)

**Modality:** multimodal · **Task:** classification · **Metric:** other · **Domain:** drug_discovery · **Prize:** $50,000 · **Teams:** 1,950

This multimodal drug discovery competition required predicting molecular binding affinity while managing highly imbalanced data and complex structural splits. Winning solutions utilized diverse architectural ensembles (transformers, CNNs, GNNs) combined with aggressive pre-training and robust validation protocols to prevent data leakage. The most critical insight is the necessity of rigorous, domain-specific feature engineering and ensemble methods to reliably generalize predictions across varied molecular structures.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [drug_discovery](../../by_domain/drug_discovery.md) · [2024](../../by_year/2024.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_988](solutions/rank_988/solution.md)

This molecular binding prediction competition required navigating highly imbalanced data, partial labels, and a critical split between shared and non-shared building blocks that severely impacted validation reliability. Winning approaches converged on leveraging diverse architectural ensembles (transformers, CNNs, GNNs, and sequence models), aggressive pre-training strategies, and robust validation protocols that explicitly prevented data leakage or adapted to rapid overfitting patterns.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_andrewdblevins-leash-tutorial-ecfps-and-random-forest](notebooks/votes_01_andrewdblevins-leash-tutorial-ecfps-and-random-forest/leash-tutorial-ecfps-and-random-forest.ipynb)
- [votes_02_ahmedelfazouan-belka-1dcnn-starter-with-all-data](notebooks/votes_02_ahmedelfazouan-belka-1dcnn-starter-with-all-data/belka-1dcnn-starter-with-all-data.ipynb)
- [votes_03_yongsukprasertsuk-leash-bio-ensemble-0-601](notebooks/votes_03_yongsukprasertsuk-leash-bio-ensemble-0-601/leash-bio-ensemble-0-601.ipynb)
- [votes_04_cuboorandell-ensemble-pb-0-601](notebooks/votes_04_cuboorandell-ensemble-pb-0-601/ensemble-pb-0-601.ipynb)
- [votes_05_andrey67-leash-bio-blender-0-440](notebooks/votes_05_andrey67-leash-bio-blender-0-440/leash-bio-blender-0-440.ipynb)
- [votes_06_hugowjd-belka-1dcnn-with-all-data-15-folds-20-epoch](notebooks/votes_06_hugowjd-belka-1dcnn-with-all-data-15-folds-20-epoch/belka-1dcnn-with-all-data-15-folds-20-epoch.ipynb)
- [votes_07_horikitasaku-0-589-tokenize-in-terms-of-chemical-principles](notebooks/votes_07_horikitasaku-0-589-tokenize-in-terms-of-chemical-principles/0-589-tokenize-in-terms-of-chemical-principles.ipynb)
- [votes_08_tetsuya3510-leash-bio-chemberta-baseline](notebooks/votes_08_tetsuya3510-leash-bio-chemberta-baseline/leash-bio-chemberta-baseline.ipynb)
- [votes_09_hengck23-lb0-602-graph-nn-example](notebooks/votes_09_hengck23-lb0-602-graph-nn-example/lb0-602-graph-nn-example.ipynb)
- [votes_10_motono0223-leash-bio-automl-baseline](notebooks/votes_10_motono0223-leash-bio-automl-baseline/leash-bio-automl-baseline.ipynb)

The community's top-voted notebooks primarily focus on establishing strong baselines using tabular models (Random Forest, AutoGluon) and sequence-based architectures (1D CNNs, ChemBERTa), alongside advanced feature engineering for SMILES tokenization and molecular graph construction. Several high-ranking entries demonstrate that simple ensembling techniques, such as weighted averaging of public submissions or cross-fold predictions, reliably boost leaderboard scores. Collectively, these notebooks emphasize practical workflows for molecular binding prediction, highlighting the importance of domain-specific tokenization, memory-efficient data processing, and rigorous evaluation of generalization.
