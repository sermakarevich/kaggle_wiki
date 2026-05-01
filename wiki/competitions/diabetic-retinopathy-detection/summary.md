# Diabetic Retinopathy Detection (2015)

**Modality:** image · **Task:** classification · **Metric:** kappa · **Domain:** medical_imaging · **Prize:** $100,000 · **Teams:** 660

This competition required classifying diabetic retinopathy severity from retinal fundus images, prioritizing robust feature extraction and context integration. Successful pipelines combined careful preprocessing, such as multi-scale resizing and border removal, with bilateral eye feature fusion and ensemble methods optimized specifically for the QuadraticWeightedKappa metric. The most critical technical insight was that maximizing performance required rigorous data handling, including patient-level stratified splitting and progressive training, rather than relying solely on novel deep learning architectures.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [kappa](../../by_metric/kappa.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2015](../../by_year/2015.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_82](solutions/rank_82/solution.md)
- [rank_xx_15585](solutions/rank_xx_15585/solution.md)
- [rank_xx_15589](solutions/rank_xx_15589/solution.md)
- [rank_xx_15617](solutions/rank_xx_15617/solution.md)
- [rank_xx_15801](solutions/rank_xx_15801/solution.md)
- [rank_xx_15807](solutions/rank_xx_15807/solution.md)
- [rank_xx_242755](solutions/rank_xx_242755/solution.md)

This competition focused on grading diabetic retinopathy from retinal fundus images, where successful approaches prioritized input resolution scaling, bilateral eye feature fusion, and metric-aligned optimization over architectural novelty. Winning pipelines typically combined careful preprocessing (like border removal and multi-scale resizing) with either single-model MSE-optimized heads or ensembles of diverse CNNs, often leveraging cross-eye context and progressive training strategies to maximize QuadraticWeightedKappa scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kmader-inceptionv3-for-retinopathy-gpu-hr](notebooks/votes_01_kmader-inceptionv3-for-retinopathy-gpu-hr/inceptionv3-for-retinopathy-gpu-hr.ipynb)
- [votes_02_meenavyas-diabetic-retinopathy-detection](notebooks/votes_02_meenavyas-diabetic-retinopathy-detection/diabetic-retinopathy-detection.ipynb)
- [votes_03_manifoldix-inceptionv3-for-retinopathy-gpu-hr](notebooks/votes_03_manifoldix-inceptionv3-for-retinopathy-gpu-hr/inceptionv3-for-retinopathy-gpu-hr.ipynb)
- [votes_04_tanlikesmath-diabetic-retinopathy-with-resnet50-oversampling](notebooks/votes_04_tanlikesmath-diabetic-retinopathy-with-resnet50-oversampling/diabetic-retinopathy-with-resnet50-oversampling.ipynb)
- [votes_05_mitramishra93-diabetic-retinopathy-detection-cnn](notebooks/votes_05_mitramishra93-diabetic-retinopathy-detection-cnn/diabetic-retinopathy-detection-cnn.ipynb)
- [votes_06_kmader-tf-data-tutorial-with-retina-and-keras](notebooks/votes_06_kmader-tf-data-tutorial-with-retina-and-keras/tf-data-tutorial-with-retina-and-keras.ipynb)
- [votes_07_poudelsagar-dr-cnn](notebooks/votes_07_poudelsagar-dr-cnn/dr-cnn.ipynb)
- [votes_08_tanumoynandy-diabeticretinopathyvgg16-finetuning](notebooks/votes_08_tanumoynandy-diabeticretinopathyvgg16-finetuning/diabeticretinopathyvgg16-finetuning.ipynb)
- [votes_09_fanbyprinciple-pytorch-diabetic-retinopathy](notebooks/votes_09_fanbyprinciple-pytorch-diabetic-retinopathy/pytorch-diabetic-retinopathy.ipynb)
- [votes_10_ayank77-college-work](notebooks/votes_10_ayank77-college-work/college-work.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baseline pipelines for diabetic retinopathy severity classification, emphasizing transfer learning with pretrained CNNs (InceptionV3, ResNet-50, VGG-16, InceptionResNetV2) and custom lightweight architectures. A strong consensus exists on critical data handling practices, particularly patient-level stratified splitting to prevent leakage, GPU-accelerated augmentation pipelines, and targeted oversampling to address severe class imbalance. Several notebooks also explore advanced interpretability and efficiency techniques, such as custom spatial/channel attention mechanisms and progressive resizing.
