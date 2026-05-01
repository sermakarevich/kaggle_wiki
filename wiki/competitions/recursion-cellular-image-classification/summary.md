# Recursion Cellular Image Classification (2019)

**Modality:** image · **Task:** classification · **Metric:** accuracy · **Domain:** cell_biology · **Prize:** $13,000 · **Teams:** 865

This competition required multi-class classification of over 1100 cell types using complex 6-channel microscopy images under strict plate-level constraints. Winning solutions combined metric learning techniques like ArcFace with progressive pseudo-labeling and sophisticated post-processing pipelines. The most critical insight is that success hinged less on novel model architecture and more on robust data normalization, plate-aware domain adaptation, and careful ensemble aggregation.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [accuracy](../../by_metric/accuracy.md) · [cell_biology](../../by_domain/cell_biology.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_100414](solutions/rank_xx_100414/solution.md)
- [rank_xx_110346](solutions/rank_xx_110346/solution.md)

This competition focused on multi-class cellular image classification across 1108+ cell types using 6-channel microscopy data, with strict plate-level constraints and significant domain shifts across experiments. Winning approaches predominantly leveraged metric learning (ArcFace/CosFace), progressive pseudo-labeling, and heavy post-processing pipelines involving linear assignment algorithms to enforce biological constraints. Success relied heavily on careful normalization strategies, plate-aware domain adaptation, and ensemble aggregation techniques rather than novel architectural breakthroughs.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jesucristo-quick-visualization-eda](notebooks/votes_01_jesucristo-quick-visualization-eda/quick-visualization-eda.ipynb)
- [votes_02_leighplt-densenet121-pytorch](notebooks/votes_02_leighplt-densenet121-pytorch/densenet121-pytorch.ipynb)
- [votes_03_zaharch-keras-model-boosted-with-plates-leak](notebooks/votes_03_zaharch-keras-model-boosted-with-plates-leak/keras-model-boosted-with-plates-leak.ipynb)
- [votes_04_yhn112-resnet18-baseline-pytorch-ignite](notebooks/votes_04_yhn112-resnet18-baseline-pytorch-ignite/resnet18-baseline-pytorch-ignite.ipynb)
- [votes_05_xhlulu-recursion-2019-load-resize-and-save-images](notebooks/votes_05_xhlulu-recursion-2019-load-resize-and-save-images/recursion-2019-load-resize-and-save-images.ipynb)
- [votes_06_tanlikesmath-rcic-fastai-starter](notebooks/votes_06_tanlikesmath-rcic-fastai-starter/rcic-fastai-starter.ipynb)
- [votes_07_liucong12601-mlchapter3](notebooks/votes_07_liucong12601-mlchapter3/mlchapter3.ipynb)
- [votes_08_roydatascience-cellular-stacking-1-5](notebooks/votes_08_roydatascience-cellular-stacking-1-5/cellular-stacking-1-5.ipynb)
- [votes_09_xhlulu-recursion-2-headed-efficientnet-2-stage-training](notebooks/votes_09_xhlulu-recursion-2-headed-efficientnet-2-stage-training/recursion-2-headed-efficientnet-2-stage-training.ipynb)
- [votes_10_hmendonca-fold1h4r3-arcenetb4-2-256px-rcic-lb-0-9759](notebooks/votes_10_hmendonca-fold1h4r3-arcenetb4-2-256px-rcic-lb-0-9759/fold1h4r3-arcenetb4-2-256px-rcic-lb-0-9759.ipynb)

The top-voted notebooks collectively establish a comprehensive pipeline for multi-channel cellular image classification, spanning foundational EDA and data loading utilities to robust baseline CNN implementations. They highlight critical preprocessing tricks for adapting 3-channel pretrained weights to 6-channel inputs, exploiting structural data leakage in plate assignments, and leveraging advanced ensembling and metric learning techniques. Together, they demonstrate how combining careful data handling, architectural adaptations, and post-processing yields significant leaderboard gains.
