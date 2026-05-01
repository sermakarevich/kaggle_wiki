# 2018 Data Science Bowl  (2018)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** medical_imaging · **Prize:** $100,000 · **Teams:** 3,634

The competition required instance segmentation of nuclei in histology and microscopy images, demanding models capable of distinguishing overlapping and ambiguously shaped cells. Winning solutions utilized deep UNet or Mask R-CNN architectures, trained with combined cross-entropy and Dice losses. The most critical technical insight involved sophisticated post-processing pipelines, such as watershed segmentation and geometric augmentations, to refine masks and handle cell overlap.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_xx_47590](solutions/rank_xx_47590/solution.md)
- [rank_xx_49692](solutions/rank_xx_49692/solution.md)
- [rank_xx_50903](solutions/rank_xx_50903/solution.md)
- [rank_xx_53720](solutions/rank_xx_53720/solution.md)
- [rank_xx_54426](solutions/rank_xx_54426/solution.md)

The Data Science Bowl 2018 competition focused on nuclei instance segmentation in histology and microscopy images, requiring models to distinguish overlapping and ambiguously shaped cells. Winning approaches predominantly leveraged deep UNet or Mask R-CNN architectures trained with combined cross-entropy and Dice losses, heavily relying on task-specific augmentations, vector field predictions, and sophisticated post-processing pipelines like watershed segmentation and LightGBM filtering to achieve high precision.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_keegil-keras-u-net-starter-lb-0-277](notebooks/votes_01_keegil-keras-u-net-starter-lb-0-277/keras-u-net-starter-lb-0-277.ipynb)
- [votes_02_stkbailey-teaching-notebook-for-total-imaging-newbies](notebooks/votes_02_stkbailey-teaching-notebook-for-total-imaging-newbies/teaching-notebook-for-total-imaging-newbies.ipynb)
- [votes_03_kmader-nuclei-overview-to-submission](notebooks/votes_03_kmader-nuclei-overview-to-submission/nuclei-overview-to-submission.ipynb)
- [votes_04_raoulma-nuclei-dsb-2018-tensorflow-u-net-score-0-352](notebooks/votes_04_raoulma-nuclei-dsb-2018-tensorflow-u-net-score-0-352/nuclei-dsb-2018-tensorflow-u-net-score-0-352.ipynb)
- [votes_05_bryanb-image-segmentation-u-net](notebooks/votes_05_bryanb-image-segmentation-u-net/image-segmentation-u-net.ipynb)
- [votes_06_mpware-ensembling-on-instance-segmentation-lb-0-419](notebooks/votes_06_mpware-ensembling-on-instance-segmentation-lb-0-419/ensembling-on-instance-segmentation-lb-0-419.ipynb)
- [votes_07_akshayt19nayak-getting-started-image-processing-basics](notebooks/votes_07_akshayt19nayak-getting-started-image-processing-basics/getting-started-image-processing-basics.ipynb)
- [votes_08_shenmbsw-data-augmentation-and-tensorflow-u-net](notebooks/votes_08_shenmbsw-data-augmentation-and-tensorflow-u-net/data-augmentation-and-tensorflow-u-net.ipynb)
- [votes_09_vijaybj-yolo-tensorflow-2-from-scratch](notebooks/votes_09_vijaybj-yolo-tensorflow-2-from-scratch/yolo-tensorflow-2-from-scratch.ipynb)
- [votes_10_wcukierski-example-metric-implementation](notebooks/votes_10_wcukierski-example-metric-implementation/example-metric-implementation.ipynb)

The community's top-voted notebooks primarily focus on educational tutorials and baseline implementations for nuclei segmentation, heavily favoring U-Net architectures alongside traditional computer vision pipelines. Contributors emphasize robust data preprocessing, geometric data augmentation, and metric-aligned loss functions like Dice loss to handle mixed microscopy modalities and overlapping cells. Advanced approaches explore instance-level ensembling with Non-Maximum Suppression, custom object detection models (YOLO), and pixel-level feature extraction to refine coarse masks.
