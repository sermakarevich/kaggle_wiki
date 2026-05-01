# Jane Street Market Prediction (2020)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $100,000 · **Teams:** 4,245

The competition involved forecasting multi-label trading actions from highly volatile financial time-series data under strict inference constraints. Winning solutions blended deep learning models, such as autoencoders, with robust tree-based methods like XGBoost. The single most critical technical insight was the mandatory use of purged time-series cross-validation to prevent data leakage and ensure model generalization.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2020](../../by_year/2020.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_xx_199189](solutions/rank_xx_199189/solution.md)
- [rank_xx_205112](solutions/rank_xx_205112/solution.md)

This Jane Street market prediction competition required forecasting multi-label trading actions from highly volatile financial time-series data under strict inference constraints. Winning approaches predominantly blended deep learning architectures (such as supervised autoencoders and mixture density networks) with tree-based models like XGBoost, emphasizing purged time-series cross-validation to prevent data leakage. Key success factors included forward-filling missing values, weighting samples by absolute response magnitude, and engineering robust drift parameters or thresholding rules to maximize utility while avoiding overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_carlmcbrideellis-jane-street-eda-of-day-0-and-feature-importance](notebooks/votes_01_carlmcbrideellis-jane-street-eda-of-day-0-and-feature-importance/jane-street-eda-of-day-0-and-feature-importance.ipynb)
- [votes_02_aimind-bottleneck-encoder-mlp-keras-tuner-8601c5](notebooks/votes_02_aimind-bottleneck-encoder-mlp-keras-tuner-8601c5/bottleneck-encoder-mlp-keras-tuner-8601c5.ipynb)
- [votes_03_hamditarek-market-prediction-xgboost-with-gpu-fit-in-1min](notebooks/votes_03_hamditarek-market-prediction-xgboost-with-gpu-fit-in-1min/market-prediction-xgboost-with-gpu-fit-in-1min.ipynb)
- [votes_04_gogo827jz-jane-street-neural-network-starter](notebooks/votes_04_gogo827jz-jane-street-neural-network-starter/jane-street-neural-network-starter.ipynb)
- [votes_05_gogo827jz-jane-street-supervised-autoencoder-mlp](notebooks/votes_05_gogo827jz-jane-street-supervised-autoencoder-mlp/jane-street-supervised-autoencoder-mlp.ipynb)
- [votes_06_a763337092-blending-tensorflow-and-pytorch](notebooks/votes_06_a763337092-blending-tensorflow-and-pytorch/blending-tensorflow-and-pytorch.ipynb)
- [votes_07_tarlannazarov-own-jane-street-with-keras-nn](notebooks/votes_07_tarlannazarov-own-jane-street-with-keras-nn/own-jane-street-with-keras-nn.ipynb)
- [votes_08_snippsy-bottleneck-encoder-mlp-keras-tuner](notebooks/votes_08_snippsy-bottleneck-encoder-mlp-keras-tuner/bottleneck-encoder-mlp-keras-tuner.ipynb)
- [votes_09_code1110-jane-street-with-keras-nn-overfit](notebooks/votes_09_code1110-jane-street-with-keras-nn-overfit/jane-street-with-keras-nn-overfit.ipynb)
- [votes_10_mouafekmk-simple-pytorch-tensorflow-mlp](notebooks/votes_10_mouafekmk-simple-pytorch-tensorflow-mlp/simple-pytorch-tensorflow-mlp.ipynb)

The community's top-voted notebooks for the Jane Street Market Prediction competition focus on comprehensive exploratory data analysis of financial time-series data, rapid baseline establishment using XGBoost and MLPs, and the implementation of advanced architectures like bottleneck and supervised autoencoders for feature denoising. Contributors heavily emphasize leakage-safe purged time-series cross-validation, practical tricks such as GPU acceleration, framework-agnostic model blending, and robust NaN imputation strategies to handle noisy tabular market data.
