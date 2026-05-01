# APTOS 2019 Blindness Detection (2019)

**Modality:** image · **Task:** classification · **Metric:** kappa · **Domain:** medical_imaging · **Prize:** $50,000 · **Teams:** 2,928

The competition required classifying retinal fundus images to detect blindness, utilizing an ordinal regression task evaluated by Quadratic Weighted Kappa. Top solutions prioritized robust data handling, ensemble diversity, and pseudo-labeling test sets by merging historical and current data. The most critical insight was that maximizing performance relied less on novel architectures and more on aggressive, metric-aware post-processing, including careful threshold tuning and test-time augmentation.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [kappa](../../by_metric/kappa.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_xx_107864](solutions/rank_xx_107864/solution.md)

The APTOS 2019 Blindness Detection competition focused on ordinal regression and classification of retinal fundus images, where top performers consistently prioritized robust data handling and ensemble diversity over architectural novelty. Winning approaches heavily relied on pseudo-labeling test sets, merging historical (2015) and current (2019) datasets to align cross-validation with the leaderboard, and applying aggressive, architecture-specific augmentations. Final success was typically secured through simple model averaging, careful threshold tuning, and strategic test-time augmentation rather than complex meta-learning or stacking.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ratthachat-aptos-eye-preprocessing-in-diabetic-retinopathy](notebooks/votes_01_ratthachat-aptos-eye-preprocessing-in-diabetic-retinopathy/aptos-eye-preprocessing-in-diabetic-retinopathy.ipynb)
- [votes_02_xhlulu-aptos-2019-densenet-keras-starter](notebooks/votes_02_xhlulu-aptos-2019-densenet-keras-starter/aptos-2019-densenet-keras-starter.ipynb)
- [votes_03_tanlikesmath-intro-aptos-diabetic-retinopathy-eda-starter](notebooks/votes_03_tanlikesmath-intro-aptos-diabetic-retinopathy-eda-starter/intro-aptos-diabetic-retinopathy-eda-starter.ipynb)
- [votes_04_abhishek-pytorch-inference-kernel-lazy-tta](notebooks/votes_04_abhishek-pytorch-inference-kernel-lazy-tta/pytorch-inference-kernel-lazy-tta.ipynb)
- [votes_05_carlolepelaars-efficientnetb5-with-keras-aptos-2019](notebooks/votes_05_carlolepelaars-efficientnetb5-with-keras-aptos-2019/efficientnetb5-with-keras-aptos-2019.ipynb)
- [votes_06_drhabib-starter-kernel-for-0-79](notebooks/votes_06_drhabib-starter-kernel-for-0-79/starter-kernel-for-0-79.ipynb)
- [votes_07_mathormad-aptos-resnet50-baseline](notebooks/votes_07_mathormad-aptos-resnet50-baseline/aptos-resnet50-baseline.ipynb)
- [votes_08_ahoukang-aptos-vote](notebooks/votes_08_ahoukang-aptos-vote/aptos-vote.ipynb)
- [votes_09_chanhu-eye-inference-num-class-1-ver3](notebooks/votes_09_chanhu-eye-inference-num-class-1-ver3/eye-inference-num-class-1-ver3.ipynb)
- [votes_10_abhishek-very-simple-pytorch-training-0-59](notebooks/votes_10_abhishek-very-simple-pytorch-training-0-59/very-simple-pytorch-training-0-59.ipynb)

The community's top-voted notebooks for the APTOS 2019 Blindness Detection competition primarily focus on exploratory data analysis, robust image preprocessing, and establishing baseline training pipelines using pre-trained CNNs like DenseNet, ResNet, and EfficientNet. A recurring theme is adapting ordinal medical grading tasks through regression formulations or cumulative multilabel targets, coupled with post-training threshold optimization and test-time augmentation to maximize the Quadratic Weighted Kappa metric. Finally, several notebooks demonstrate how strategic ensembling and metric-aware callbacks significantly stabilize predictions and improve leaderboard performance.
