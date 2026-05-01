# Open Problems – Single-Cell Perturbations (2023)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** genomics · **Prize:** $100,000 · **Teams:** 1,097

This regression competition required predicting single-cell perturbation responses using sparse biological and chemical inputs. Winning solutions enriched raw features with domain-specific embeddings and statistical aggregations, utilizing custom neural architectures like Transformers and LSTMs. The most critical technical insight is implementing cell-type-aware validation and custom cross-validation schemes to mitigate severe leaderboard mismatch.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [genomics](../../by_domain/genomics.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)

This regression competition focused on predicting single-cell perturbation responses using sparse biological and chemical inputs. Winning approaches consistently enriched raw keyword features with domain-specific embeddings and statistical aggregations, leveraging custom neural architectures like LSTMs, GRUs, CNNs, and Transformers. Success hinged on cell-type-aware validation strategies, extensive data augmentation, and carefully weighted ensembles of diverse models trained on full datasets with pseudolabels.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_alexandervc-op2-eda-baseline-s](notebooks/votes_01_alexandervc-op2-eda-baseline-s/op2-eda-baseline-s.ipynb)
- [votes_02_mehrankazeminia-1-op2-eda-linearsvr-regressorchain](notebooks/votes_02_mehrankazeminia-1-op2-eda-linearsvr-regressorchain/1-op2-eda-linearsvr-regressorchain.ipynb)
- [votes_03_mehrankazeminia-3-op2-feature-augment-fragments-of-smiles](notebooks/votes_03_mehrankazeminia-3-op2-feature-augment-fragments-of-smiles/3-op2-feature-augment-fragments-of-smiles.ipynb)
- [votes_04_mirenaborisova-scp-data-augmentation-lb-0-531](notebooks/votes_04_mirenaborisova-scp-data-augmentation-lb-0-531/scp-data-augmentation-lb-0-531.ipynb)
- [votes_05_kishanvavdara-neural-network-regression](notebooks/votes_05_kishanvavdara-neural-network-regression/neural-network-regression.ipynb)
- [votes_06_ayushs9020-understanding-the-competition-open-problems](notebooks/votes_06_ayushs9020-understanding-the-competition-open-problems/understanding-the-competition-open-problems.ipynb)
- [votes_07_mirenaborisova-scp-ensembling-submissions-lb-0-542](notebooks/votes_07_mirenaborisova-scp-ensembling-submissions-lb-0-542/scp-ensembling-submissions-lb-0-542.ipynb)
- [votes_08_alexandervc-op2-models-cv-tuning](notebooks/votes_08_alexandervc-op2-models-cv-tuning/op2-models-cv-tuning.ipynb)
- [votes_09_alexandervc-pyboost-secret-grandmaster-s-tool](notebooks/votes_09_alexandervc-pyboost-secret-grandmaster-s-tool/pyboost-secret-grandmaster-s-tool.ipynb)
- [votes_10_jocelyndumlao-smiles](notebooks/votes_10_jocelyndumlao-smiles/smiles.ipynb)

The top-voted notebooks collectively focus on establishing robust baselines and exploring feature engineering strategies for a high-dimensional, multi-output single-cell perturbation regression task. They emphasize that simple linear models, tree-based regressors, and dense neural networks can be highly effective when paired with target denoising (via SVD/PCA), domain-informed chemical features (SMILES fingerprints), and strategic ensembling. A recurring theme is the critical need for custom cross-validation schemes to mitigate severe CV-to-leaderboard mismatch, alongside the surprising efficacy of naive aggregations over complex architectures on this extremely small dataset.
