# Prostate cANcer graDe Assessment (PANDA) Challenge (2020)

**Modality:** image · **Task:** classification · **Metric:** kappa · **Domain:** medical_imaging · **Prize:** $25,000 · **Teams:** 1,010

The PANDA competition required classifying prostate cancer grades from whole-slide pathology images, a task complicated by severe label noise and large data biases. Winning solutions prioritized robust pipeline design, label denoising, and strategic ensemble methods over complex architectures, often utilizing tile-based processing and noise-robust loss functions. The most critical technical insight was that mitigating label noise and managing data bias through careful validation and pre-processing was more impactful than model sophistication.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [kappa](../../by_metric/kappa.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_11](solutions/rank_11/solution.md)

The PANDA competition focused on prostate cancer grade assessment from whole-slide pathology images, characterized by severe label noise, large image sizes, and significant train/test bias. Winning approaches universally prioritized robust pipeline design, label denoising, and strategic ensemble diversity over architectural complexity, often leveraging tile-based processing, noise-robust loss functions, and careful validation strategies to mitigate leaderboard drift.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_haqishen-train-efficientnet-b0-w-36-tiles-256-lb0-87](notebooks/votes_01_haqishen-train-efficientnet-b0-w-36-tiles-256-lb0-87/train-efficientnet-b0-w-36-tiles-256-lb0-87.ipynb)
- [votes_02_rohitsingh9990-panda-eda-better-visualization-simple-baseline](notebooks/votes_02_rohitsingh9990-panda-eda-better-visualization-simple-baseline/panda-eda-better-visualization-simple-baseline.ipynb)
- [votes_03_iafoss-panda-concat-tile-pooling-starter-0-79-lb](notebooks/votes_03_iafoss-panda-concat-tile-pooling-starter-0-79-lb/panda-concat-tile-pooling-starter-0-79-lb.ipynb)
- [votes_04_iafoss-panda-16x128x128-tiles](notebooks/votes_04_iafoss-panda-16x128x128-tiles/panda-16x128x128-tiles.ipynb)
- [votes_05_tanulsingh077-prostate-cancer-in-depth-understanding-eda-model](notebooks/votes_05_tanulsingh077-prostate-cancer-in-depth-understanding-eda-model/prostate-cancer-in-depth-understanding-eda-model.ipynb)
- [votes_06_haqishen-panda-inference-w-36-tiles-256](notebooks/votes_06_haqishen-panda-inference-w-36-tiles-256/panda-inference-w-36-tiles-256.ipynb)
- [votes_07_wouterbulten-getting-started-with-the-panda-dataset](notebooks/votes_07_wouterbulten-getting-started-with-the-panda-dataset/getting-started-with-the-panda-dataset.ipynb)
- [votes_08_iafoss-panda-concat-tile-pooling-starter-inference](notebooks/votes_08_iafoss-panda-concat-tile-pooling-starter-inference/panda-concat-tile-pooling-starter-inference.ipynb)
- [votes_09_yasufuminakama-panda-se-resnext50-classification-baseline](notebooks/votes_09_yasufuminakama-panda-se-resnext50-classification-baseline/panda-se-resnext50-classification-baseline.ipynb)
- [votes_10_yasufuminakama-panda-se-resnext50-regression-baseline](notebooks/votes_10_yasufuminakama-panda-se-resnext50-regression-baseline/panda-se-resnext50-regression-baseline.ipynb)

The community's top-voted notebooks for the PANDA competition primarily focus on establishing robust baselines and conducting thorough exploratory data analysis for gigapixel whole-slide histopathology images. Contributors consistently address the challenge of massive image sizes through strategic tiling and tissue-density filtering, while leveraging architectures like EfficientNet and ResNeXt variants. Key methodological themes include stratified cross-validation, multi-hot or regression-based loss functions, and test-time augmentation to stabilize ordinal grade predictions.
