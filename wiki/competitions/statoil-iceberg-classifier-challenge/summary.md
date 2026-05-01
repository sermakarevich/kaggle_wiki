# Statoil/C-CORE Iceberg Classifier Challenge (2017)

**Modality:** image · **Task:** classification · **Metric:** logloss · **Domain:** remote_sensing · **Prize:** $50,000 · **Teams:** 3,330

This competition required classifying ships and icebergs from dual-polarization SAR satellite imagery. Winning solutions combined massive CNN ensembles with statistical feature engineering, critically leveraging the incidence angle feature for stratification and leakage prevention. The most crucial insight was prioritizing robust validation stability and careful feature engineering over complex, aggressive model tuning.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [remote_sensing](../../by_domain/remote_sensing.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_xx_48102](solutions/rank_xx_48102/solution.md)

This satellite imagery competition centered on ship and iceberg detection, where winning approaches heavily leveraged the `inc_angle` feature for data stratification, spatial modeling, and leakage prevention alongside deep learning on dual-polarization SAR images. Top solutions consistently combined massive CNN ensembles with multi-level stacking, statistical feature engineering, and rigorous cross-validation strategies, prioritizing validation stability and robust blending over aggressive single-model tuning or complex post-processing.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_devm2024-keras-model-for-beginners-0-210-on-lb-eda-r-d](notebooks/votes_01_devm2024-keras-model-for-beginners-0-210-on-lb-eda-r-d/keras-model-for-beginners-0-210-on-lb-eda-r-d.ipynb)
- [votes_02_muonneutrino-exploration-transforming-images-in-python](notebooks/votes_02_muonneutrino-exploration-transforming-images-in-python/exploration-transforming-images-in-python.ipynb)
- [votes_03_dongxu027-explore-stacking-lb-0-1463](notebooks/votes_03_dongxu027-explore-stacking-lb-0-1463/explore-stacking-lb-0-1463.ipynb)
- [votes_04_devm2024-transfer-learning-with-vgg-16-cnn-aug-lb-0-1712](notebooks/votes_04_devm2024-transfer-learning-with-vgg-16-cnn-aug-lb-0-1712/transfer-learning-with-vgg-16-cnn-aug-lb-0-1712.ipynb)
- [votes_05_knowledgegrappler-a-keras-prototype-0-21174-on-pl](notebooks/votes_05_knowledgegrappler-a-keras-prototype-0-21174-on-pl/a-keras-prototype-0-21174-on-pl.ipynb)
- [votes_06_cbryant-keras-cnn-statoil-iceberg-lb-0-1995-now-0-1516](notebooks/votes_06_cbryant-keras-cnn-statoil-iceberg-lb-0-1995-now-0-1516/keras-cnn-statoil-iceberg-lb-0-1995-now-0-1516.ipynb)
- [votes_07_stefanie04736-simple-keras-model-with-k-fold-cross-validation](notebooks/votes_07_stefanie04736-simple-keras-model-with-k-fold-cross-validation/simple-keras-model-with-k-fold-cross-validation.ipynb)
- [votes_09_brassmonkey381-viewing-leak-and-machine-images](notebooks/votes_09_brassmonkey381-viewing-leak-and-machine-images/viewing-leak-and-machine-images.ipynb)
- [votes_10_submarineering-submarineering-even-better-public-score-until-now](notebooks/votes_10_submarineering-submarineering-even-better-public-score-until-now/submarineering-even-better-public-score-until-now.ipynb)

The community's top-voted notebooks primarily focus on establishing baseline CNN architectures, exploring transfer learning with pretrained models like VGG-16, and investigating stacking/ensembling techniques to refine leaderboard scores. They extensively cover SAR radar image preprocessing, band manipulation, and spatial feature extraction, while also highlighting critical data leakage mechanisms and metadata-driven shortcuts. Collectively, they emphasize that robust base modeling and careful threshold tuning are more impactful than complex ensembling alone.
