# Right Whale Recognition (2015)

**Modality:** image · **Task:** classification · **Metric:** logloss · **Domain:** wildlife_conservation · **Prize:** $10,000 · **Teams:** 364

This competition involved classifying images to accurately recognize right whales, supporting wildlife conservation efforts. Winning approaches centered on establishing rapid baselines using transfer learning architectures such as ResNet and EfficientNet, typically implemented via PyTorch. The most critical technical insight was the necessity of robust preprocessing pipelines, including class-aware data splitting and object detection cropping, to manage extreme image variability and data imbalance.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [wildlife_conservation](../../by_domain/wildlife_conservation.md) · [2015](../../by_year/2015.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)

The provided competition analyses are placeholders that lack technical specifics, directing readers to external resources instead of detailing the solutions. As a result, the competition's domain, data characteristics, and the technical strategies employed by the top performers remain undefined in this dataset. No models, loss functions, or preprocessing steps can be extracted from the current inputs.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_lucasgvazquez-road-to-the-top-part-1-a-dive-to-the-bottom](notebooks/votes_01_lucasgvazquez-road-to-the-top-part-1-a-dive-to-the-bottom/road-to-the-top-part-1-a-dive-to-the-bottom.ipynb)
- [votes_02_lucasgvazquez-road-to-the-top-part-2-less-is-more](notebooks/votes_02_lucasgvazquez-road-to-the-top-part-2-less-is-more/road-to-the-top-part-2-less-is-more.ipynb)
- [votes_03_solyoh21-fish-1-test](notebooks/votes_03_solyoh21-fish-1-test/fish-1-test.ipynb)
- [votes_04_zhiyuanzhang15-resnet-34](notebooks/votes_04_zhiyuanzhang15-resnet-34/resnet-34.ipynb)
- [votes_05_arihantdebnath-right-whale-resnet26d-v2](notebooks/votes_05_arihantdebnath-right-whale-resnet26d-v2/right-whale-resnet26d-v2.ipynb)
- [votes_06_chharia-dl-project-right-whale-recognition](notebooks/votes_06_chharia-dl-project-right-whale-recognition/dl-project-right-whale-recognition.ipynb)
- [votes_07_jalkuwari-whale-finder](notebooks/votes_07_jalkuwari-whale-finder/whale-finder.ipynb)
- [votes_08_gagan010-right-whale-resnet26d-v2](notebooks/votes_08_gagan010-right-whale-resnet26d-v2/right-whale-resnet26d-v2.ipynb)
- [votes_09_kristinapoberezhna-right-whale-part-1](notebooks/votes_09_kristinapoberezhna-right-whale-part-1/right-whale-part-1.ipynb)
- [votes_10_kristinapoberezhna-right-whale-part-2](notebooks/votes_10_kristinapoberezhna-right-whale-part-2/right-whale-part-2.ipynb)

The community's top notebooks for the NOAA Right Whale Recognition competition primarily focus on establishing rapid, robust baselines using transfer learning architectures like ResNet and EfficientNet, alongside practical data preprocessing pipelines. Key themes include handling extreme image size variance through pre-resizing, implementing class-aware train/validation splits to prevent leakage in highly imbalanced datasets, and leveraging YOLOv8 for automated object cropping. While most entries prioritize fastai and PyTorch for quick iteration, a few explore TensorFlow/Keras and custom CNNs, with only one notebook demonstrating a simple probability averaging ensemble.
