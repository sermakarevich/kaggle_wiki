# Lyft Motion Prediction for Autonomous Vehicles (2020)

**Modality:** multimodal · **Task:** forecasting · **Metric:** other · **Domain:** autonomous_driving · **Prize:** $30,000 · **Teams:** 935

The competition required forecasting future agent trajectories using multimodal sensor and map data for autonomous vehicles. Winning solutions combined optimized rasterization pipelines with diverse architectures, emphasizing robust ensembling and precise distribution alignment. Success was achieved not through architectural complexity alone, but by rigorously balancing computational efficiency with advanced data filtering and loss calibration.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [autonomous_driving](../../by_domain/autonomous_driving.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_22](solutions/rank_22/solution.md)

The Lyft Motion Prediction competition focused on forecasting future agent trajectories from raw sensor and map data, with top solutions relying heavily on optimized rasterization pipelines and diverse architectural choices ranging from EfficientNets and ResNets to PointNet and VectorNet. Winning approaches consistently emphasized precise alignment between training and test distributions, innovative ensembling techniques like embedding stacking and Gaussian Mixture Models, and rigorous validation strategies to mitigate leaderboard instability. Ultimately, success hinged on balancing computational efficiency with robust data filtering and loss calibration rather than relying solely on architectural complexity.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_nxrprime-understanding-the-data-catalyst-kekas-baseline](notebooks/votes_01_nxrprime-understanding-the-data-catalyst-kekas-baseline/understanding-the-data-catalyst-kekas-baseline.ipynb)
- [votes_02_huanvo-lyft-complete-train-and-prediction-pipeline](notebooks/votes_02_huanvo-lyft-complete-train-and-prediction-pipeline/lyft-complete-train-and-prediction-pipeline.ipynb)
- [votes_03_corochann-lyft-comprehensive-guide-to-start-competition](notebooks/votes_03_corochann-lyft-comprehensive-guide-to-start-competition/lyft-comprehensive-guide-to-start-competition.ipynb)
- [votes_04_pestipeti-pytorch-baseline-inference](notebooks/votes_04_pestipeti-pytorch-baseline-inference/pytorch-baseline-inference.ipynb)
- [votes_05_pestipeti-pytorch-baseline-train](notebooks/votes_05_pestipeti-pytorch-baseline-train/pytorch-baseline-train.ipynb)
- [votes_06_corochann-lyft-deep-into-the-l5kit-library](notebooks/votes_06_corochann-lyft-deep-into-the-l5kit-library/lyft-deep-into-the-l5kit-library.ipynb)
- [votes_07_corochann-lyft-prediction-with-multi-mode-confidence](notebooks/votes_07_corochann-lyft-prediction-with-multi-mode-confidence/lyft-prediction-with-multi-mode-confidence.ipynb)
- [votes_08_kool777-lyft-level5-eda-training-inference](notebooks/votes_08_kool777-lyft-level5-eda-training-inference/lyft-level5-eda-training-inference.ipynb)
- [votes_09_corochann-lyft-training-with-multi-mode-confidence](notebooks/votes_09_corochann-lyft-training-with-multi-mode-confidence/lyft-training-with-multi-mode-confidence.ipynb)
- [votes_10_louis925-lyft-complete-train-and-prediction-pipeline](notebooks/votes_10_louis925-lyft-complete-train-and-prediction-pipeline/lyft-complete-train-and-prediction-pipeline.ipynb)

The top-voted notebooks primarily focus on foundational EDA and end-to-end baseline pipelines for the Lyft Motion Prediction competition, leveraging the official `l5kit` library to rasterize `.zarr` sensor data into Birds-Eye-View (BEV) images. They predominantly utilize modified ResNet backbones (ResNet-18/34/50) and FPN architectures, emphasizing multi-modal trajectory forecasting with specialized loss functions like Negative Multi-Log-Likelihood and masked MSE. While most entries stick to standard computer vision and PyTorch training loops, a few introduce callback-based frameworks (Catalyst, Kekas, PyTorch-Ignite) and spatial augmentations to streamline development and improve optimization alignment.
