# LEAP - Atmospheric Physics using AI (ClimSim) (2024)

**Modality:** tabular · **Task:** other · **Metric:** other · **Domain:** atmospheric_science · **Prize:** $50,000 · **Teams:** 693

The LEAP competition required predicting high-resolution climate simulations via a multi-target regression task. Winning solutions utilized lightweight sequence models like LSTMs and Transformers, trained on blended low- and high-resolution data streams. The most critical technical insight was the necessity of physics-informed feature engineering combined with robust normalization and diverse ensembling to handle complex temporal dependencies and data shifts.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [other](../../by_task/other.md) · [other](../../by_metric/other.md) · [atmospheric_science](../../by_domain/atmospheric_science.md) · [2024](../../by_year/2024.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_10](solutions/rank_10/solution.md)

The LEAP atmospheric physics competition focused on high-resolution climate simulation prediction, framing the task as a complex multi-target regression problem. Winning approaches predominantly leveraged lightweight to medium-sized sequence models (LSTMs, Transformers, Mambas, and CNNs) trained on blended low- and high-resolution data, with a strong emphasis on robust normalization, physics-informed feature engineering, and diverse ensembling strategies to mitigate temporal leakage and dataset shifts.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_konstantinboyko-keras-baseline-seq2seq](notebooks/votes_01_konstantinboyko-keras-baseline-seq2seq/keras-baseline-seq2seq.ipynb)
- [votes_02_enzosebiane-keras-baseline-seq2seq](notebooks/votes_02_enzosebiane-keras-baseline-seq2seq/keras-baseline-seq2seq.ipynb)
- [votes_03_greysky-leap-pytorch-baseline](notebooks/votes_03_greysky-leap-pytorch-baseline/leap-pytorch-baseline.ipynb)
- [votes_04_titericz-giba-baseline-xgboost](notebooks/votes_04_titericz-giba-baseline-xgboost/giba-baseline-xgboost.ipynb)
- [votes_05_abiolatti-keras-baseline-seq2seq](notebooks/votes_05_abiolatti-keras-baseline-seq2seq/keras-baseline-seq2seq.ipynb)
- [votes_06_bestwater-leap-u-net](notebooks/votes_06_bestwater-leap-u-net/leap-u-net.ipynb)
- [votes_07_tanakar-nn-tensorflow-tpu-starter](notebooks/votes_07_tanakar-nn-tensorflow-tpu-starter/nn-tensorflow-tpu-starter.ipynb)
- [votes_08_egortrushin-leap-ffnn-pytorch](notebooks/votes_08_egortrushin-leap-ffnn-pytorch/leap-ffnn-pytorch.ipynb)
- [votes_09_docxian-leap-climsim-visual-eda](notebooks/votes_09_docxian-leap-climsim-visual-eda/leap-climsim-visual-eda.ipynb)
- [votes_10_happykiter-gpu-lightgmb-leap-include-physicis-gradient4](notebooks/votes_10_happykiter-gpu-lightgmb-leap-include-physicis-gradient4/gpu-lightgmb-leap-include-physicis-gradient4.ipynb)

The community's top-voted notebooks primarily establish robust baselines for atmospheric physics regression, leveraging hybrid sequence models (CNN-LSTM-GRU, U-Net), tree-based regressors (XGBoost, LightGBM), and dense feedforward networks. Authors consistently emphasize physics-informed feature engineering, target normalization, and domain-specific post-processing to handle noisy or unlearnable variables. Additionally, practical considerations like TPU/GPU acceleration, efficient data loading with Polars, and careful validation splits are widely shared to streamline reproducible workflows.
