# TGS Salt Identification Challenge (2018)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** geology · **Prize:** $100,000 · **Teams:** 3,219

The TGS Salt Identification Challenge required precise segmentation of salt deposits within seismic images, a task complicated by sparse masks and data leaks. Winning solutions relied heavily on iterative pseudo-labeling pipelines, specialized attention mechanisms, and robust multi-stage training to stabilize segmentation boundaries. The most critical insight was that systematic pipeline engineering and careful post-processing outweighed the need for complex, novel decoder architectures.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [geology](../../by_domain/geology.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_43](solutions/rank_43/solution.md)
- [rank_xx_61949](solutions/rank_xx_61949/solution.md)

The TGS Salt Identification competition focused on precise boundary detection and segmentation of salt deposits in seismic data, characterized by sparse target masks, train/test data leaks, and a heavy reliance on architectural refinement and pseudo-labeling. Winning approaches predominantly leveraged iterative pseudo-labeling pipelines, specialized attention mechanisms, and modified Lovasz loss variants to overcome validation unreliability. Success hinged on systematic multi-stage training, robust cross-validation strategies, and careful post-processing rather than complex decoder architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jesperdramsch-intro-to-seismic-salt-and-how-to-geophysics](notebooks/votes_01_jesperdramsch-intro-to-seismic-salt-and-how-to-geophysics/intro-to-seismic-salt-and-how-to-geophysics.ipynb)
- [votes_02_phoenigs-u-net-dropout-augmentation-stratification](notebooks/votes_02_phoenigs-u-net-dropout-augmentation-stratification/u-net-dropout-augmentation-stratification.ipynb)
- [votes_03_shaojiaxin-u-net-with-simple-resnet-blocks-v2-new-loss](notebooks/votes_03_shaojiaxin-u-net-with-simple-resnet-blocks-v2-new-loss/u-net-with-simple-resnet-blocks-v2-new-loss.ipynb)
- [votes_04_bguberfain-unet-with-depth](notebooks/votes_04_bguberfain-unet-with-depth/unet-with-depth.ipynb)
- [votes_05_aerdem4-u-net-with-simple-resnet-blocks-forked](notebooks/votes_05_aerdem4-u-net-with-simple-resnet-blocks-forked/u-net-with-simple-resnet-blocks-forked.ipynb)
- [votes_06_shaojiaxin-u-net-with-simple-resnet-blocks](notebooks/votes_06_shaojiaxin-u-net-with-simple-resnet-blocks/u-net-with-simple-resnet-blocks.ipynb)
- [votes_07_meaninglesslives-unet-resnet34-in-keras](notebooks/votes_07_meaninglesslives-unet-resnet34-in-keras/unet-resnet34-in-keras.ipynb)
- [votes_08_meaninglesslives-apply-crf](notebooks/votes_08_meaninglesslives-apply-crf/apply-crf.ipynb)
- [votes_09_alexanderliao-u-net-bn-aug-strat-focal-loss-fixed](notebooks/votes_09_alexanderliao-u-net-bn-aug-strat-focal-loss-fixed/u-net-bn-aug-strat-focal-loss-fixed.ipynb)
- [votes_10_abhilashawasthi-unet-with-simple-resnet-blocks](notebooks/votes_10_abhilashawasthi-unet-with-simple-resnet-blocks/unet-with-simple-resnet-blocks.ipynb)

The top-voted notebooks primarily focus on establishing robust U-Net baselines for semantic segmentation, heavily leveraging ResNet-style residual blocks and custom loss functions like Lovász-hinge and Focal loss to address severe class imbalance. They emphasize practical pipeline engineering, including coverage-based stratification, horizontal flip test-time augmentation, and post-processing threshold optimization to align with the competition's IoU metric. A few standout contributions explore integrating auxiliary geological depth metadata and applying dense CRF refinement to sharpen segmentation boundaries without retraining.
