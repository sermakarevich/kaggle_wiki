# Image Matching Challenge 2025 (2025)

**Modality:** image · **Task:** metric_learning · **Metric:** other · **Domain:** 3d_reconstruction · **Prize:** $50,000 · **Teams:** 943

The Image Matching Challenge 2025 required robust 3D reconstruction and scene clustering from unstructured image collections. Winning solutions utilized hybrid pipelines combining foundation models (DINOv2, MASt3R) for initial retrieval with modern local feature matchers (ALIKED, LightGlue) for dense correspondence. The critical insight was that success depended on efficient candidate pair generation and precise geometric filtering rather than solely on end-to-end model training.

---

**Tags:** [image](../../by_modality/image.md) · [metric_learning](../../by_task/metric_learning.md) · [other](../../by_metric/other.md) · [3d_reconstruction](../../by_domain/3d_reconstruction.md) · [2025](../../by_year/2025.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_15](solutions/rank_15/solution.md)

The Image Matching Challenge 2025 focused on robust 3D reconstruction and scene clustering from unstructured image collections, where winning approaches prioritized efficient candidate pair generation and precise geometric filtering over end-to-end model training. Top solutions consistently leveraged hybrid pipelines combining foundation models (like DINOv2 and MASt3R) for retrieval with modern local feature matchers (ALIKED and LightGlue) for dense correspondence. Success hinged on strategic multi-scale matching, dynamic pair pruning, and careful COLMAP parameter tuning to maximize reconstruction coverage while mitigating cluster bias and computational bottlenecks.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_octaviograu-baseline-dinov2-aliked-lightglue](notebooks/votes_01_octaviograu-baseline-dinov2-aliked-lightglue/baseline-dinov2-aliked-lightglue.ipynb)
- [votes_02_itahiro-baseline-dino-aliked-lightglue](notebooks/votes_02_itahiro-baseline-dino-aliked-lightglue/baseline-dino-aliked-lightglue.ipynb)
- [votes_03_pragyatripathiii23-beginner-friendly-1st-submission-eda-orb](notebooks/votes_03_pragyatripathiii23-beginner-friendly-1st-submission-eda-orb/beginner-friendly-1st-submission-eda-orb.ipynb)
- [votes_04_olaflundstrom-image-matching-challenge-2025](notebooks/votes_04_olaflundstrom-image-matching-challenge-2025/image-matching-challenge-2025.ipynb)
- [votes_05_eduardtrulls-imc25-submission](notebooks/votes_05_eduardtrulls-imc25-submission/imc25-submission.ipynb)
- [votes_06_liuhaixu-fork-of-lb-28-12-first-dummy-submission-25aea8](notebooks/votes_06_liuhaixu-fork-of-lb-28-12-first-dummy-submission-25aea8/fork-of-lb-28-12-first-dummy-submission-25aea8.ipynb)
- [votes_07_sharifi76-eda-imc-locations](notebooks/votes_07_sharifi76-eda-imc-locations/eda-imc-locations.ipynb)
- [votes_08_suthcong-baseline-dino-aliked-lightglue-edit-params](notebooks/votes_08_suthcong-baseline-dino-aliked-lightglue-edit-params/baseline-dino-aliked-lightglue-edit-params.ipynb)
- [votes_09_columbia2131-sample-code-for-vggt-inference](notebooks/votes_09_columbia2131-sample-code-for-vggt-inference/sample-code-for-vggt-inference.ipynb)
- [votes_10_ns6464-imc2025-1st-place-solution](notebooks/votes_10_ns6464-imc2025-1st-place-solution/imc2025-1st-place-solution.ipynb)

The community's top-voted notebooks for the Image Matching Challenge 2025 primarily focus on rapid baseline generation and exploratory data analysis, with a strong emphasis on chaining modern vision foundation models (like DINOv2, ALIKED, and LightGlue) with classical structure-from-motion solvers (COLMAP). Several entries also demonstrate traditional computer vision pipelines using SIFT/ORB with geometric verification, while others explore advanced multi-model orchestration, distributed inference, and direct end-to-end reconstruction using architectures like VGGT.
