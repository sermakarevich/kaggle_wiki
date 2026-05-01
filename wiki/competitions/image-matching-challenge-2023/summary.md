# Image Matching Challenge 2023 (2023)

**Modality:** image · **Task:** metric_learning · **Metric:** custom · **Domain:** computer_vision · **Prize:** $50,000 · **Teams:** 494

The Image Matching Challenge required robust multi-view 3D reconstruction from unsorted, rotationally varied image sets. Winning solutions combined sparse feature detectors with deterministic Structure-from-Motion pipelines, emphasizing geometric verification and handling EXIF metadata. The most critical insight was that pipeline stability, rotation invariance, and robust pair-screening heuristics were more vital than achieving the highest raw feature matching accuracy.

---

**Tags:** [image](../../by_modality/image.md) · [metric_learning](../../by_task/metric_learning.md) · [custom](../../by_metric/custom.md) · [computer_vision](../../by_domain/computer_vision.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_16](solutions/rank_16/solution.md)
- [rank_28](solutions/rank_28/solution.md)
- [rank_39](solutions/rank_39/solution.md)
- [rank_46](solutions/rank_46/solution.md)

The Image Matching Challenge 2023 focused on robust multi-view 3D reconstruction from unsorted, rotationally varied image sets, where pipeline stability and deterministic execution proved as critical as matcher accuracy. Winning approaches predominantly combined carefully tuned sparse feature detectors (SuperPoint, KeyNet/AffNet/HardNet) with geometric verification and COLMAP, heavily emphasizing rotation invariance, EXIF metadata handling, and memory-aware model selection. Rather than relying on end-to-end dense matchers, top solutions prioritized deterministic COLMAP workflows, multi-scale/orientation ensembling, and pragmatic pair-screening heuristics to maximize multi-view consistency and leaderboard stability.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_eduardtrulls-imc-2023-submission-example](notebooks/votes_01_eduardtrulls-imc-2023-submission-example/imc-2023-submission-example.ipynb)
- [votes_02_leonidkulyk-eda-imc-3d-plots-interactive-vis](notebooks/votes_02_leonidkulyk-eda-imc-3d-plots-interactive-vis/eda-imc-3d-plots-interactive-vis.ipynb)
- [votes_03_qi7axu-imc-2023-submission-example](notebooks/votes_03_qi7axu-imc-2023-submission-example/imc-2023-submission-example.ipynb)
- [votes_04_bachngoh-imc-2023-testing](notebooks/votes_04_bachngoh-imc-2023-testing/imc-2023-testing.ipynb)
- [votes_05_eduardtrulls-imc2023-evaluation](notebooks/votes_05_eduardtrulls-imc2023-evaluation/imc2023-evaluation.ipynb)
- [votes_06_eduardtrulls-imc2023-training-data](notebooks/votes_06_eduardtrulls-imc2023-training-data/imc2023-training-data.ipynb)
- [votes_07_alexanderveicht-imc2023-from-repo](notebooks/votes_07_alexanderveicht-imc2023-from-repo/imc2023-from-repo.ipynb)
- [votes_08_jessevanderlinden-image-matching-data-discovery-and-sift-features](notebooks/votes_08_jessevanderlinden-image-matching-data-discovery-and-sift-features/image-matching-data-discovery-and-sift-features.ipynb)
- [votes_09_maxchen303-imc2023-final-pub](notebooks/votes_09_maxchen303-imc2023-final-pub/imc2023-final-pub.ipynb)
- [votes_10_averma111-pytorch-image-matching](notebooks/votes_10_averma111-pytorch-image-matching/pytorch-image-matching.ipynb)

The community's top-voted notebooks primarily focus on building robust inference pipelines that bridge deep learning feature extractors (e.g., EfficientNet-B7, DISK, LoFTR) with classical Structure-from-Motion tools like COLMAP. Alongside these pipelines, contributors provide foundational EDA walkthroughs, official evaluation metric implementations, and lightweight CNN baselines for direct pose regression. The collective emphasis is on optimizing pairwise shortlisting, handling EXIF intrinsics, and seamlessly integrating modern deep features into traditional SfM workflows for accurate camera pose estimation.
