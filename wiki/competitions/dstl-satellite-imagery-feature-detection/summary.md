# Dstl Satellite Imagery Feature Detection (2016)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** remote_sensing · **Prize:** $100,000 · **Teams:** 419

The Dstl Satellite Imagery Feature Detection competition required segmenting multiple land cover and object classes from multispectral imagery, dealing with severe class imbalance and scale variation. Winning solutions utilized class-specific U-Net or SegNet architectures trained on multi-scale patches, complemented by rigorous post-processing and diverse ensembling. The most critical insight is that maximizing the Jaccard score requires combining advanced deep learning models with practical geospatial engineering, such as custom sampling and post-processing thresholds.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [remote_sensing](../../by_domain/remote_sensing.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_133](solutions/rank_133/solution.md)
- [rank_24](solutions/rank_24/solution.md)
- [rank_xx_29747](solutions/rank_xx_29747/solution.md)
- [rank_xx_29755](solutions/rank_xx_29755/solution.md)
- [rank_xx_29767](solutions/rank_xx_29767/solution.md)
- [rank_xx_29789](solutions/rank_xx_29789/solution.md)
- [rank_xx_29790](solutions/rank_xx_29790/solution.md)
- [rank_xx_29829](solutions/rank_xx_29829/solution.md)

The DSTL satellite image segmentation competition required predicting multiple land cover and object classes from multispectral imagery, characterized by severe class imbalance, varying object scales, and inter-band misalignment. Winning approaches predominantly utilized class-specific U-Net or SegNet architectures trained on multi-scale patches, combined with rigorous post-processing, custom sampling strategies, and diverse ensembling techniques ranging from ZFTurbo pipelines to logical AND operations and Shapely polygon unions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_lopuhin-full-pipeline-demo-poly-pixels-ml-poly](notebooks/votes_02_lopuhin-full-pipeline-demo-poly-pixels-ml-poly/full-pipeline-demo-poly-pixels-ml-poly.ipynb)
- [votes_04_torrinos-exploration-and-plotting](notebooks/votes_04_torrinos-exploration-and-plotting/exploration-and-plotting.ipynb)
- [votes_07_resolut-waterway-0-095-lb](notebooks/votes_07_resolut-waterway-0-095-lb/waterway-0-095-lb.ipynb)
- [votes_08_resolut-panchromatic-sharpening](notebooks/votes_08_resolut-panchromatic-sharpening/panchromatic-sharpening.ipynb)
- [votes_09_ksishawon-segnet-dstl](notebooks/votes_09_ksishawon-segnet-dstl/segnet-dstl.ipynb)
- [votes_10_jubergandharv-u-net-8-band-0-77jk-on-cv](notebooks/votes_10_jubergandharv-u-net-8-band-0-77jk-on-cv/u-net-8-band-0-77jk-on-cv.ipynb)

The top-voted notebooks collectively cover a complete satellite imagery segmentation workflow, ranging from geospatial EDA and vector-to-raster conversion utilities to classical baselines and deep learning architectures like U-Net and SegNet. The community heavily emphasizes practical pipeline engineering, including percentile-based contrast stretching, patch extraction, coordinate scaling, and post-processing thresholds to maximize Jaccard scores. While deep learning models dominate the training-focused submissions, several notebooks demonstrate that heuristic spectral indices and classical pansharpening techniques can yield competitive results without complex ML.
