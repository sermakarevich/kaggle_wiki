# NeurIPS - Ariel Data Challenge 2025 (2025)

**Modality:** multimodal · **Task:** regression · **Metric:** other · **Domain:** astronomy · **Prize:** $50,000 · **Teams:** 860

This competition required participants to characterize exoplanet transits from noisy, instrument-specific spectroscopic signals. Winning approaches combined rigorous physics-based transit modeling with targeted signal calibration and robust uncertainty quantification. Success hinged on domain-specific feature engineering and lightweight inference, demonstrating that careful signal processing often outweighs reliance on complex deep learning architectures.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [astronomy](../../by_domain/astronomy.md) · [2025](../../by_year/2025.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)

This exoplanet transit characterization competition required participants to extract precise transit depths and uncertainties from noisy, instrument-specific spectroscopic signals. Winning approaches predominantly combined rigorous physics-based transit modeling (e.g., batman, differentiable physical models) with targeted signal calibration, chunking strategies, and lightweight post-processing pipelines. Success heavily depended on handling detector systematics, implementing robust uncertainty calibration, and leveraging ensemble or gradient-boosting refinements rather than relying solely on complex deep learning architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vitalykudelya-neurips-non-ml-transit-curve-fitting](notebooks/votes_01_vitalykudelya-neurips-non-ml-transit-curve-fitting/neurips-non-ml-transit-curve-fitting.ipynb)
- [votes_02_gordonyip-calibrating-and-binning-ariel-data](notebooks/votes_02_gordonyip-calibrating-and-binning-ariel-data/calibrating-and-binning-ariel-data.ipynb)
- [votes_03_antonoof-0-374-lb-score-bronze-medal](notebooks/votes_03_antonoof-0-374-lb-score-bronze-medal/0-374-lb-score-bronze-medal.ipynb)
- [votes_04_ahsuna123-neurips-adc-25-intro-training](notebooks/votes_04_ahsuna123-neurips-adc-25-intro-training/neurips-adc-25-intro-training.ipynb)
- [votes_05_ilu000-ariel25-baseline-submission-1d-modelling](notebooks/votes_05_ilu000-ariel25-baseline-submission-1d-modelling/ariel25-baseline-submission-1d-modelling.ipynb)
- [votes_06_seowoohyeon-resnet-for-airs-finetuned-lb0-369](notebooks/votes_06_seowoohyeon-resnet-for-airs-finetuned-lb0-369/resnet-for-airs-finetuned-lb0-369.ipynb)
- [votes_07_qaedtgyh-a-simple-resnet-solution](notebooks/votes_07_qaedtgyh-a-simple-resnet-solution/a-simple-resnet-solution.ipynb)
- [votes_08_yusuketogashi-lb-0-339-very-fast-with-hot-pixels-enabled-v2](notebooks/votes_08_yusuketogashi-lb-0-339-very-fast-with-hot-pixels-enabled-v2/lb-0-339-very-fast-with-hot-pixels-enabled-v2.ipynb)
- [votes_09_antonsibilev-very-fast-with-hot-pixels-enabled](notebooks/votes_09_antonsibilev-very-fast-with-hot-pixels-enabled/very-fast-with-hot-pixels-enabled.ipynb)
- [votes_10_antonoof-0-359-score-bronze](notebooks/votes_10_antonoof-0-359-score-bronze/0-359-score-bronze.ipynb)

The top-voted notebooks for the Ariel Data Challenge 2025 predominantly focus on building robust, physics-informed calibration pipelines for raw astronomical sensor data, followed by hybrid modeling strategies that combine analytical transit depth estimation with pre-trained residual neural networks. Contributors emphasize efficient signal processing techniques like correlated double sampling, variance-based weighting, and dynamic uncertainty quantification to bridge raw telemetry with machine learning. The community demonstrates that careful domain-specific feature engineering and lightweight inference can yield competitive leaderboard scores without extensive model training.
