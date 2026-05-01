# Galaxy Zoo - The Galaxy Challenge (2013)

**Modality:** image · **Task:** classification · **Metric:** rmse · **Domain:** astronomy · **Prize:** $16,000 · **Teams:** 326

The competition involved classifying galaxy morphology from astronomical images. Successful approaches utilized standard CNN architectures, often employing transfer learning with pre-trained backbones like VGG19 or Xception. The most critical technical insight was the combination of filtering high-confidence crowd-sourced labels with advanced training practices, such as domain-aware augmentation and efficient multi-GPU optimization.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [rmse](../../by_metric/rmse.md) · [astronomy](../../by_domain/astronomy.md) · [2013](../../by_year/2013.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_6803](solutions/rank_xx_6803/solution.md)

The provided solution writeups contain minimal technical details, focusing primarily on code documentation and benchmark comparison rather than specific architectural or training innovations. Consequently, the exact technical composition of the winning approaches cannot be characterized from this input, suggesting a reliance on standard baselines and careful implementation over novel methodological changes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_helmehelmuto-keras-cnn](notebooks/votes_01_helmehelmuto-keras-cnn/keras-cnn.ipynb)
- [votes_02_shibinjudah-galaxy-morphology-predictor](notebooks/votes_02_shibinjudah-galaxy-morphology-predictor/galaxy-morphology-predictor.ipynb)
- [votes_03_atogni85-galaxy-convnet](notebooks/votes_03_atogni85-galaxy-convnet/galaxy-convnet.ipynb)
- [votes_04_eladcohen3-galaxyclassifier](notebooks/votes_04_eladcohen3-galaxyclassifier/galaxyclassifier.ipynb)
- [votes_05_henriquelimanas-galaxy-zoo-classifier-galaxies](notebooks/votes_05_henriquelimanas-galaxy-zoo-classifier-galaxies/galaxy-zoo-classifier-galaxies.ipynb)
- [votes_06_hironobukawaguchi-galaxy-zoo-xception](notebooks/votes_06_hironobukawaguchi-galaxy-zoo-xception/galaxy-zoo-xception.ipynb)
- [votes_07_mgambati-teste-classifica-o-de-gal-xias](notebooks/votes_07_mgambati-teste-classifica-o-de-gal-xias/teste-classifica-o-de-gal-xias.ipynb)
- [votes_08_ansuman30sahu-galaxy-zoo-dataset](notebooks/votes_08_ansuman30sahu-galaxy-zoo-dataset/galaxy-zoo-dataset.ipynb)
- [votes_09_mgambati-galaxy-challenge](notebooks/votes_09_mgambati-galaxy-challenge/galaxy-challenge.ipynb)
- [votes_10_mihailgavrilita-galaxy-zoo-1-st-notebook](notebooks/votes_10_mihailgavrilita-galaxy-zoo-1-st-notebook/galaxy-zoo-1-st-notebook.ipynb)

Top-voted notebooks primarily establish baseline pipelines for galaxy morphology classification, ranging from scratch-built custom CNNs to transfer learning with pre-trained backbones like VGG19 and Xception. Common practices include filtering high-confidence crowd-sourced labels to simplify classes, applying domain-aware data augmentation, and leveraging TensorFlow/Keras workflows for efficient image loading and training. Several contributions highlight practical training techniques such as hierarchical constraint enforcement, multi-GPU configuration, and adaptive learning rate scheduling.
