# Peking University/Baidu - Autonomous Driving (2019)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** autonomous_driving · **Prize:** $25,000 · **Teams:** 864

This competition required accurate 3D vehicle pose estimation and detection, emphasizing geometric consistency and metric sensitivity within the autonomous driving domain. Winning solutions utilized specialized data augmentations, custom post-processing, and diverse ensembling techniques to align model outputs with the strict evaluation metric. The most critical technical insight was the necessity of decoding the non-standard 3D annotation format and implementing sin/cos encoding for stable angular regression.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [autonomous_driving](../../by_domain/autonomous_driving.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)

This autonomous driving competition focused on 3D vehicle pose estimation and detection, requiring robust handling of geometric consistency and metric sensitivity. Winning approaches universally leveraged specialized data augmentations, custom post-processing pipelines, and diverse ensembling strategies ranging from raw map averaging to Hungarian matching. Success heavily depended on aligning model outputs with the evaluation metric's strict translation and rotation sensitivities.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_hocop1-centernet-baseline](notebooks/votes_01_hocop1-centernet-baseline/centernet-baseline.ipynb)
- [votes_02_phunghieu-a-quick-simple-eda](notebooks/votes_02_phunghieu-a-quick-simple-eda/a-quick-simple-eda.ipynb)
- [votes_03_robikscube-autonomous-driving-introduction-data-review](notebooks/votes_03_robikscube-autonomous-driving-introduction-data-review/autonomous-driving-introduction-data-review.ipynb)
- [votes_04_mobassir-center-resnext50-baseline](notebooks/votes_04_mobassir-center-resnext50-baseline/center-resnext50-baseline.ipynb)
- [votes_05_khoongweihao-autonomous-driving-epoch-on-fire-resnext50](notebooks/votes_05_khoongweihao-autonomous-driving-epoch-on-fire-resnext50/autonomous-driving-epoch-on-fire-resnext50.ipynb)
- [votes_06_diegojohnson-centernet-objects-as-points](notebooks/votes_06_diegojohnson-centernet-objects-as-points/centernet-objects-as-points.ipynb)
- [votes_07_phoenix9032-center-resnet-starter](notebooks/votes_07_phoenix9032-center-resnet-starter/center-resnet-starter.ipynb)
- [votes_08_ebouteillon-augmented-reality](notebooks/votes_08_ebouteillon-augmented-reality/augmented-reality.ipynb)
- [votes_09_seshadrikolluri-vehicle-angle-prediction-understanding-eda](notebooks/votes_09_seshadrikolluri-vehicle-angle-prediction-understanding-eda/vehicle-angle-prediction-understanding-eda.ipynb)
- [votes_10_zstusnoopy-visualize-the-location-and-3d-bounding-box-of-car](notebooks/votes_10_zstusnoopy-visualize-the-location-and-3d-bounding-box-of-car/visualize-the-location-and-3d-bounding-box-of-car.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis to decode the competition's non-standard 3D annotation format and coordinate conventions, alongside implementing CenterNet-style baseline architectures (ResNeXt, ResNet, EfficientNet, HourglassNet) for heatmap-based detection and regression. Key technical contributions include strategic preprocessing pipelines, dynamic loss weighting, sin/cos encoding for angular targets, and leveraging GroupNorm for stable training with small batch sizes.
