# Carvana Image Masking Challenge (2017)

**Modality:** image · **Task:** segmentation · **Metric:** dice · **Domain:** automotive_imaging · **Prize:** $25,000 · **Teams:** 734

This competition required high-resolution instance segmentation of cars from automotive images, utilizing the Dice metric. Winning solutions employed modified U-Net, LinkNet, and PSPNet architectures trained across multiple scales with aggressive test-time augmentation. The most critical technical insight was preventing data leakage through careful validation split design and strategic ensemble weighting.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [dice](../../by_metric/dice.md) · [automotive_imaging](../../by_domain/automotive_imaging.md) · [2017](../../by_year/2017.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_40059](solutions/rank_xx_40059/solution.md)
- [rank_xx_40107](solutions/rank_xx_40107/solution.md)

This car instance segmentation competition demanded high-resolution processing, robust architectural choices, and careful validation design to prevent data leakage. Winning approaches predominantly leveraged modified U-Net, LinkNet, and PSPNet variants with custom encoders, trained across multiple high-resolution scales with aggressive test-time augmentation. Success hinged on strategic ensemble weighting, targeted contour-based post-processing, and validation splits that accurately mirrored the competition's car-level distribution.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vfdev5-data-visualization](notebooks/votes_01_vfdev5-data-visualization/data-visualization.ipynb)
- [votes_02_kmader-vgg16-u-net-on-carvana](notebooks/votes_02_kmader-vgg16-u-net-on-carvana/vgg16-u-net-on-carvana.ipynb)
- [votes_04_dikshabhati2002-image-segmentation-u-net](notebooks/votes_04_dikshabhati2002-image-segmentation-u-net/image-segmentation-u-net.ipynb)
- [votes_05_bguberfain-naive-keras](notebooks/votes_05_bguberfain-naive-keras/naive-keras.ipynb)
- [votes_06_stainsby-fast-tested-rle](notebooks/votes_06_stainsby-fast-tested-rle/fast-tested-rle.ipynb)
- [votes_07_ecobill-u-nets-with-keras](notebooks/votes_07_ecobill-u-nets-with-keras/u-nets-with-keras.ipynb)
- [votes_08_gaborfodor-augmentation-methods](notebooks/votes_08_gaborfodor-augmentation-methods/augmentation-methods.ipynb)
- [votes_09_vfdev5-pil-vs-opencv](notebooks/votes_09_vfdev5-pil-vs-opencv/pil-vs-opencv.ipynb)

The top-voted notebooks collectively focus on segmentation pipelines, with a strong emphasis on utility scripts for data handling and augmentation, alongside tutorials and baselines for U-Net and CNN architectures. Key themes include optimizing data loading and preprocessing, implementing custom loss functions like Dice-BCE, and rigorously validating dataset splits to prevent leakage. The community prioritizes practical, reproducible workflows ranging from raw RLE encoding benchmarks to end-to-end training pipelines with transfer learning.
