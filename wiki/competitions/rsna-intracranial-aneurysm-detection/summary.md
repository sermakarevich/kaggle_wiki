# RSNA Intracranial Aneurysm Detection (2025)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 1,147

The competition required detecting and localizing intracranial aneurysms from highly variable medical images, necessitating robust handling of extreme class imbalance and inconsistent data orientation. Winning solutions utilized coarse-to-fine, segmentation-guided pipelines that combined 2.5D slice stacking with targeted ROI cropping to balance spatial awareness and efficiency. The most critical technical insight involves rigorous data preprocessing, including modality-aware DICOM handling and patient-grouped cross-validation, to ensure reliable performance metrics.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This Kaggle competition focused on detecting and localizing intracranial aneurysms in highly variable medical imaging data, requiring robust handling of extreme class imbalance, inconsistent DICOM orientations, and sparse positive samples. Winning approaches predominantly favored coarse-to-fine, segmentation-guided pipelines over end-to-end models, leveraging 2.5D slice stacking, targeted ROI cropping, and hybrid 2D/3D architectures to balance computational efficiency with high-resolution spatial awareness. Success hinged on strategic data cleaning, heavy test-time augmentation, label noise mitigation, and carefully weighted ensembling of detection, classification, and meta-model outputs.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryanholbrook-rsna-aneurysm-detection-demo-submission](notebooks/votes_01_ryanholbrook-rsna-aneurysm-detection-demo-submission/rsna-aneurysm-detection-demo-submission.ipynb)
- [votes_02_yosukeyama-rsna2025-32ch-img-infer-lb-0-69-share](notebooks/votes_02_yosukeyama-rsna2025-32ch-img-infer-lb-0-69-share/rsna2025-32ch-img-infer-lb-0-69-share.ipynb)
- [votes_03_zshashz-rsna-iad-ensemble-lb-1](notebooks/votes_03_zshashz-rsna-iad-ensemble-lb-1/rsna-iad-ensemble-lb-1.ipynb)
- [votes_04_zshashz-rsna-iad-efficientnetv2-lb](notebooks/votes_04_zshashz-rsna-iad-efficientnetv2-lb/rsna-iad-efficientnetv2-lb.ipynb)
- [votes_05_nikitagajbhiye30-rsna-notebook](notebooks/votes_05_nikitagajbhiye30-rsna-notebook/rsna-notebook.ipynb)
- [votes_06_olaflundstrom-rsna-intracranial-aneurysm-detection-dtu-bioeng](notebooks/votes_06_olaflundstrom-rsna-intracranial-aneurysm-detection-dtu-bioeng/rsna-intracranial-aneurysm-detection-dtu-bioeng.ipynb)
- [votes_07_hideyukizushi-rsna2025-32ch-5fold-blending-weight-lb-69](notebooks/votes_07_hideyukizushi-rsna2025-32ch-5fold-blending-weight-lb-69/rsna2025-32ch-5fold-blending-weight-lb-69.ipynb)
- [votes_08_ahsuna123-voxel-by-voxel-3d-cnn-intracranial-aneurysms](notebooks/votes_08_ahsuna123-voxel-by-voxel-3d-cnn-intracranial-aneurysms/voxel-by-voxel-3d-cnn-intracranial-aneurysms.ipynb)
- [votes_09_ichigoe-train-224x224-dicom-pngs-efficientnetv2s](notebooks/votes_09_ichigoe-train-224x224-dicom-pngs-efficientnetv2s/train-224x224-dicom-pngs-efficientnetv2s.ipynb)
- [votes_10_amirmmahdavikia-rsna2025-explore-and-gain-insights](notebooks/votes_10_amirmmahdavikia-rsna2025-explore-and-gain-insights/rsna2025-explore-and-gain-insights.ipynb)

The community's top-voted notebooks for this competition span a spectrum from foundational exploratory data analysis and official inference templates to robust training pipelines and production-ready deployment scripts. Contributors heavily emphasize modality-aware DICOM preprocessing, 2.5D multi-channel volume construction, and strategic metadata fusion to handle heterogeneous medical imaging data. The prevailing consensus favors patient-grouped cross-validation, weighted model ensembling, and strict spatial orientation preservation to align cross-validation scores with leaderboard performance.
