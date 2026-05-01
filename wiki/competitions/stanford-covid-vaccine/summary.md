# OpenVaccine: COVID-19 mRNA Vaccine Degradation Prediction (2020)

**Modality:** text · **Task:** regression · **Metric:** rmse · **Domain:** biotechnology · **Prize:** $25,000 · **Teams:** 1,636

The competition required predicting mRNA vaccine degradation and per-nucleotide reactivity by modeling complex RNA secondary structures under noisy conditions. Winning solutions prioritized aggressive data preprocessing, multi-tool structural feature engineering, and large-scale ensembling of heterogeneous sequence and graph models. The most critical insight was that success hinged less on novel architecture design and more on robust validation strategies that accounted for structural uncertainty and train/test distribution shifts.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [biotechnology](../../by_domain/biotechnology.md) · [2020](../../by_year/2020.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_33](solutions/rank_33/solution.md)

This competition focused on RNA secondary structure prediction and per-nucleotide reactivity under varying environmental conditions, where biological data exhibited significant noise, structural uncertainty, and train/test distribution shifts. Winning approaches largely bypassed novel architecture design in favor of aggressive data preprocessing, multi-tool structural feature engineering, and robust pseudo-labeling pipelines. Success was ultimately driven by large-scale ensembling of heterogeneous sequence and graph models, coupled with careful validation strategies that accounted for sequence similarity and fold uncertainty.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_mrkmakr-covid-ae-pretrain-gnn-attn-cnn](notebooks/votes_01_mrkmakr-covid-ae-pretrain-gnn-attn-cnn/covid-ae-pretrain-gnn-attn-cnn.ipynb)
- [votes_02_tuckerarrants-openvaccine-gru-lstm](notebooks/votes_02_tuckerarrants-openvaccine-gru-lstm/openvaccine-gru-lstm.ipynb)
- [votes_03_its7171-gru-lstm-with-feature-engineering-and-augmentation](notebooks/votes_03_its7171-gru-lstm-with-feature-engineering-and-augmentation/gru-lstm-with-feature-engineering-and-augmentation.ipynb)
- [votes_04_xhlulu-openvaccine-simple-gru-model](notebooks/votes_04_xhlulu-openvaccine-simple-gru-model/openvaccine-simple-gru-model.ipynb)
- [votes_05_its7171-how-to-generate-augmentation-data](notebooks/votes_05_its7171-how-to-generate-augmentation-data/how-to-generate-augmentation-data.ipynb)
- [votes_06_takadaat-openvaccine-pytorch-ae-pretrain](notebooks/votes_06_takadaat-openvaccine-pytorch-ae-pretrain/openvaccine-pytorch-ae-pretrain.ipynb)
- [votes_08_isaienkov-openvaccine-eda-feature-engineering-modeling](notebooks/votes_08_isaienkov-openvaccine-eda-feature-engineering-modeling/openvaccine-eda-feature-engineering-modeling.ipynb)
- [votes_09_aestheteaman01-mvan-covid-mrna-vaccine-analysis-notebook-268](notebooks/votes_09_aestheteaman01-mvan-covid-mrna-vaccine-analysis-notebook-268/mvan-covid-mrna-vaccine-analysis-notebook-268.ipynb)
- [votes_10_robikscube-openvaccine-covid-19-mrna-starter-eda](notebooks/votes_10_robikscube-openvaccine-covid-19-mrna-starter-eda/openvaccine-covid-19-mrna-starter-eda.ipynb)

The community's top-voted notebooks for the OpenVaccine competition focus on predicting RNA degradation and reactivity using hybrid deep learning architectures (CNN-GNN-Attention, GRU/LSTM, DeepGCN) and gradient boosting baselines. Contributors heavily emphasize self-supervised pretraining on combined train/test data, domain-specific structural feature engineering (BPPs, MEA structures, loop types), and robust validation strategies that account for signal-to-noise filtering and variable sequence lengths. Final submissions consistently rely on cross-validation averaging and weighted model blending to stabilize predictions across public and private test distributions.
