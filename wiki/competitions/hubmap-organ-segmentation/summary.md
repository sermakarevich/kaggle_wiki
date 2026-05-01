# HuBMAP + HPA - Hacking the Human Body (2022)

**Modality:** image · **Task:** segmentation · **Metric:** dice · **Domain:** medical_imaging · **Prize:** $60,000 · **Teams:** 1,174

The competition required segmenting histology images across significant domain gaps between HPA training and HuBMAP testing data. Winning approaches leveraged heavy stain normalization, pseudo-labeling from external datasets, and multi-resolution ensembling of diverse CNN and Transformer architectures. The most critical technical insight was developing robust pipelines that explicitly addressed stain variability and domain shift to ensure generalization across different protocols.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [dice](../../by_metric/dice.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)

The HuBMAP + HPA histology segmentation competition required models to generalize across highly variable pixel sizes, stain protocols, and domain gaps between training (HPA) and test (HuBMAP) data. Winning approaches consistently leveraged heavy stain/color normalization, extensive pseudo-labeling of external datasets, and multi-resolution training pipelines. Top solutions converged on ensembling diverse CNN and Transformer architectures with multi-scale TTA, organ-specific thresholding, and careful validation strategies tailored to the private leaderboard.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_thedevastator-training-fastai-baseline](notebooks/votes_01_thedevastator-training-fastai-baseline/training-fastai-baseline.ipynb)
- [votes_02_w3579628328-mmsegmentation-lb0-78-inference-1-5folds](notebooks/votes_02_w3579628328-mmsegmentation-lb0-78-inference-1-5folds/mmsegmentation-lb0-78-inference-1-5folds.ipynb)
- [votes_03_thedevastator-inference-fastai-baseline](notebooks/votes_03_thedevastator-inference-fastai-baseline/inference-fastai-baseline.ipynb)
- [votes_04_hengck23-lb-0-78-coat-with-no-decoder](notebooks/votes_04_hengck23-lb-0-78-coat-with-no-decoder/lb-0-78-coat-with-no-decoder.ipynb)
- [votes_05_ishandutta-hubmap-complete-understanding-and-eda-w-b](notebooks/votes_05_ishandutta-hubmap-complete-understanding-and-eda-w-b/hubmap-complete-understanding-and-eda-w-b.ipynb)
- [votes_06_alincijov-training-hubmap-lb-0-75-swin-transformer-v1](notebooks/votes_06_alincijov-training-hubmap-lb-0-75-swin-transformer-v1/training-hubmap-lb-0-75-swin-transformer-v1.ipynb)
- [votes_07_w3579628328-multi-class-mmsegmentation-training](notebooks/votes_07_w3579628328-multi-class-mmsegmentation-training/multi-class-mmsegmentation-training.ipynb)
- [votes_08_dschettler8845-eda-hubmap-hpa-organ-segmentation](notebooks/votes_08_dschettler8845-eda-hubmap-hpa-organ-segmentation/eda-hubmap-hpa-organ-segmentation.ipynb)
- [votes_09_thedevastator-converting-to-256x256](notebooks/votes_09_thedevastator-converting-to-256x256/converting-to-256x256.ipynb)
- [votes_10_jirkaborovec-ftus-segm-baseline-flash-unet-tiled-aug-imgs](notebooks/votes_10_jirkaborovec-ftus-segm-baseline-flash-unet-tiled-aug-imgs/ftus-segm-baseline-flash-unet-tiled-aug-imgs.ipynb)

The community's top-voted notebooks primarily focus on establishing robust training baselines and inference pipelines for medical image segmentation, heavily leveraging tiling strategies to handle gigapixel TIFF files. Contributors extensively experiment with hierarchical vision transformers (Swin, CoAT) and CNN variants (UNet++, UneXt50), while emphasizing data preprocessing, stain normalization, and test-time augmentation to bridge domain shifts. A strong emphasis is placed on efficient memory management, RLE mask encoding, and interactive EDA to understand dataset biases and annotation formats.
