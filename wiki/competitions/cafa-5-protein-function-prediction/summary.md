# CAFA 5 Protein Function Prediction (2023)

**Modality:** text · **Task:** classification · **Metric:** custom · **Domain:** bioinformatics · **Prize:** $50,000 · **Teams:** 1,625

The CAFA 5 competition required predicting Gene Ontology terms for proteins, a challenging multi-label classification task characterized by extreme class imbalance and strict hierarchical constraints. Winning solutions utilized protein language model embeddings (e.g., ESM, T5) fused with diverse biological metadata, requiring sophisticated post-processing and ensembling to enforce biological rules. The critical technical insight involves treating the prediction not just as classification, but as a constrained inference problem that respects the inherent structure of the Gene Ontology hierarchy.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [custom](../../by_metric/custom.md) · [bioinformatics](../../by_domain/bioinformatics.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_13](solutions/rank_13/solution.md)

The CAFA5 protein function prediction competition required participants to predict Gene Ontology terms across diverse biological modalities under extreme class imbalance and strict hierarchical constraints. Winning approaches heavily leveraged protein language model embeddings (ESM, T5, Ankh) fused with multi-source biological metadata (taxonomy, 3D structure, literature, network data), and relied on sophisticated post-processing and ensembling techniques to enforce biological propagation rules and align validation distributions with test data.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gusthema-cafa-5-protein-function-with-tensorflow](notebooks/votes_01_gusthema-cafa-5-protein-function-with-tensorflow/cafa-5-protein-function-with-tensorflow.ipynb)
- [votes_02_henriupton-proteinet-pytorch-ems2-t5-protbert-embeddings](notebooks/votes_02_henriupton-proteinet-pytorch-ems2-t5-protbert-embeddings/proteinet-pytorch-ems2-t5-protbert-embeddings.ipynb)
- [votes_03_siddhvr-cafa5-ems2-embeds-with-pytorch](notebooks/votes_03_siddhvr-cafa5-ems2-embeds-with-pytorch/cafa5-ems2-embeds-with-pytorch.ipynb)
- [votes_04_siddhvr-cafa5-using-protbert-embeds](notebooks/votes_04_siddhvr-cafa5-using-protbert-embeds/cafa5-using-protbert-embeds.ipynb)
- [votes_05_inversion-submitting-to-the-cafa-competition](notebooks/votes_05_inversion-submitting-to-the-cafa-competition/submitting-to-the-cafa-competition.ipynb)
- [votes_06_alexandervc-baseline-multilabel-to-multitarget-binary](notebooks/votes_06_alexandervc-baseline-multilabel-to-multitarget-binary/baseline-multilabel-to-multitarget-binary.ipynb)
- [votes_07_leonidkulyk-eda-cafa5-pfp-interactive-dags-plotly](notebooks/votes_07_leonidkulyk-eda-cafa5-pfp-interactive-dags-plotly/eda-cafa5-pfp-interactive-dags-plotly.ipynb)
- [votes_08_siddhvr-cafa-5-t5-embeds-ensemble](notebooks/votes_08_siddhvr-cafa-5-t5-embeds-ensemble/cafa-5-t5-embeds-ensemble.ipynb)
- [votes_09_siddhvr-foldseek-blastp-ensemble](notebooks/votes_09_siddhvr-foldseek-blastp-ensemble/foldseek-blastp-ensemble.ipynb)
- [votes_10_simonveitner-simple-mlp](notebooks/votes_10_simonveitner-simple-mlp/simple-mlp.ipynb)

The community's top-voted notebooks primarily establish baseline pipelines for the CAFA 5 protein function prediction competition by leveraging pre-computed protein language model embeddings (T5, ProtBERT, EMS2) as fixed features. Authors predominantly frame the multi-label GO term prediction task as a multi-target binary classification problem, applying label frequency filtering to reduce computational overhead and training lightweight architectures like MLPs, CNN1Ds, or Ridge regression. Alongside these modeling approaches, the collection also includes essential EDA of the Gene Ontology hierarchy, tutorial guidance on Kaggle's notebook-based submission workflow, and straightforward ensemble blending strategies.
