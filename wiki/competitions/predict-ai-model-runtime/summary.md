# Google - Fast or Slow? Predict AI Model Runtime (2023)

**Modality:** graph · **Task:** regression · **Metric:** other · **Domain:** ml_infrastructure · **Prize:** $50,000 · **Teams:** 616

The competition required predicting AI model runtime by analyzing complex, graph-structured computational configurations. Winning solutions utilized Graph Neural Networks combined with tabular features and specialized ranking losses, often employing ensemble methods for stability. The most critical technical insight was the necessity of graph compression and careful dimensional scaling to stabilize training on massive, heterogeneous graph structures.

---

**Tags:** [graph](../../by_modality/graph.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [ml_infrastructure](../../by_domain/ml_infrastructure.md) · [2023](../../by_year/2023.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)

The Google Fast or Slow competition required predicting AI model runtime from computational graph configurations, with top solutions leveraging graph neural networks, tabular feature extraction, and specialized ranking losses. Winning approaches consistently emphasized graph compression, configuration deduplication, and careful handling of dimensional scaling to stabilize training on massive, heterogeneous graph structures. Ensembling diverse architectures and leveraging TTA or configuration permutation strategies were common final steps to mitigate leaderboard instability.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_chenboluo-simple-prediction-for-five-datasets](notebooks/votes_01_chenboluo-simple-prediction-for-five-datasets/simple-prediction-for-five-datasets.ipynb)
- [votes_02_gusthema-starter-notebook-fast-or-slow-with-tensorflow-gnn](notebooks/votes_02_gusthema-starter-notebook-fast-or-slow-with-tensorflow-gnn/starter-notebook-fast-or-slow-with-tensorflow-gnn.ipynb)
- [votes_03_ksmcg90-bertlike-gat-tile-wlayout-dataset](notebooks/votes_03_ksmcg90-bertlike-gat-tile-wlayout-dataset/bertlike-gat-tile-wlayout-dataset.ipynb)
- [votes_04_werus23-tile-xla-end-to-end-train-infer](notebooks/votes_04_werus23-tile-xla-end-to-end-train-infer/tile-xla-end-to-end-train-infer.ipynb)
- [votes_05_satheeshbhukya1-google-fast-or-slow](notebooks/votes_05_satheeshbhukya1-google-fast-or-slow/google-fast-or-slow.ipynb)
- [votes_06_ayushs9020-understanding-the-competition-google-slow-vs-fast](notebooks/votes_06_ayushs9020-understanding-the-competition-google-slow-vs-fast/understanding-the-competition-google-slow-vs-fast.ipynb)
- [votes_07_abaojiang-google-fast-or-slow-detailed-eda](notebooks/votes_07_abaojiang-google-fast-or-slow-detailed-eda/google-fast-or-slow-detailed-eda.ipynb)
- [votes_08_yinankaggle-improved-tile-xla-end-to-end-submission](notebooks/votes_08_yinankaggle-improved-tile-xla-end-to-end-submission/improved-tile-xla-end-to-end-submission.ipynb)
- [votes_09_robikscube-thinking-fast-slower-runtime-predictions](notebooks/votes_09_robikscube-thinking-fast-slower-runtime-predictions/thinking-fast-slower-runtime-predictions.ipynb)
- [votes_10_maxverstappen-bertgraph-tile-train-infer-5fold-cv](notebooks/votes_10_maxverstappen-bertgraph-tile-train-infer-5fold-cv/bertgraph-tile-train-infer-5fold-cv.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis of hierarchical graph-structured compiler data, followed by baseline implementations using Graph Neural Networks and graph-augmented Transformers. Key technical contributions include adapting ranking losses for ordinal configuration prediction, implementing robust normalization and padding strategies for variable-length sequences, and optimizing inference pipelines to handle memory constraints. Together, these works establish a comprehensive foundation for predicting AI model runtime configurations across diverse hardware and domain splits.
