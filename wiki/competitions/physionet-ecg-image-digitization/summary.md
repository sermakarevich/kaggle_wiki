# PhysioNet - Digitization of ECG Images (2025)

**Modality:** image · **Task:** generation · **Metric:** other · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,424

This competition required the high-precision digitization of 12-lead ECG time-series signals from varied and degraded printed images. Winning solutions utilized multi-stage pipelines combining advanced image rectification and high-resolution vision backbones with specialized loss functions. The most critical technical insight involves integrating physics-informed post-processing, such as applying Einthoven’s Law corrections, to maximize signal accuracy beyond pure image extraction.

---

**Tags:** [image](../../by_modality/image.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_21](solutions/rank_21/solution.md)
- [rank_xx_613391](solutions/rank_xx_613391/solution.md)

This competition focused on high-precision ECG image digitization, requiring robust pipelines to extract accurate 12-lead time-series signals from varied, often degraded, printed ECG strips. Winning approaches consistently combined advanced image rectification and grid alignment with high-resolution vision backbones, leveraging diverse architectures and specialized loss functions to maximize signal-to-noise ratio (SNR). Success heavily relied on strategic data augmentation, sub-pixel mask generation, FFT-based resampling, and physics-informed post-processing like Einthoven’s Law corrections.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_tonylica-physionet-ecg-streamlined-inference](notebooks/votes_01_tonylica-physionet-ecg-streamlined-inference/physionet-ecg-streamlined-inference.ipynb)
- [votes_02_wasupandceacar-physio-v2-3-public](notebooks/votes_02_wasupandceacar-physio-v2-3-public/physio-v2-3-public.ipynb)
- [votes_03_eliasstenhede-open-ecg-digitizer](notebooks/votes_03_eliasstenhede-open-ecg-digitizer/open-ecg-digitizer.ipynb)
- [votes_04_sanpier-visual-qa-for-all-stages-of-ecg-digitization](notebooks/votes_04_sanpier-visual-qa-for-all-stages-of-ecg-digitization/visual-qa-for-all-stages-of-ecg-digitization.ipynb)
- [votes_05_ambrosm-ecg-original-explained-baseline](notebooks/votes_05_ambrosm-ecg-original-explained-baseline/ecg-original-explained-baseline.ipynb)
- [votes_06_hengck23-demo-submission](notebooks/votes_06_hengck23-demo-submission/demo-submission.ipynb)
- [votes_07_wasupandceacar-physio-v2-2-public](notebooks/votes_07_wasupandceacar-physio-v2-2-public/physio-v2-2-public.ipynb)
- [votes_08_antonoof-ecg-clear-code-fastmeandenoising](notebooks/votes_08_antonoof-ecg-clear-code-fastmeandenoising/ecg-clear-code-fastmeandenoising.ipynb)
- [votes_09_davidlist-demo-submission-validation-framework](notebooks/votes_09_davidlist-demo-submission-validation-framework/demo-submission-validation-framework.ipynb)
- [votes_10_abhishekgodara-digitization-of-ecg-images](notebooks/votes_10_abhishekgodara-digitization-of-ecg-images/digitization-of-ecg-images.ipynb)

The community's top-voted notebooks predominantly focus on multi-stage inference pipelines that sequentially correct ECG image geometry, extract pixel coordinates, and convert them into 12-lead time-series waveforms. Several contributors also explore deterministic baselines using template matching and plane-sweep algorithms, alongside direct CNN regression approaches. Common technical themes include source-aware preprocessing, modular pipeline debugging, signal smoothing, and careful submission formatting to match competition specifications.
