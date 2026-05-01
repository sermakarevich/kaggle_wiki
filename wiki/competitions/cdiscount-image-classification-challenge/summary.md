# Cdiscount’s Image Classification Challenge (2017)

**Modality:** image · **Task:** classification · **Metric:** accuracy · **Domain:** e_commerce · **Prize:** $35,000 · **Teams:** 626

This challenge required large-scale product image classification across thousands of categories, demanding robust handling of multi-view inputs. Winning solutions utilized ensemble architectures and two-stage feature extraction pipelines, often incorporating advanced aggregation techniques like KNN retrieval. The most critical technical insight was the necessity of mitigating representation bottlenecks and rigorously managing dataset leakage and class imbalance.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [accuracy](../../by_metric/accuracy.md) · [e_commerce](../../by_domain/e_commerce.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_43](solutions/rank_43/solution.md)
- [rank_xx_45709](solutions/rank_xx_45709/solution.md)
- [rank_xx_45850](solutions/rank_xx_45850/solution.md)
- [rank_xx_45863](solutions/rank_xx_45863/solution.md)

This competition focused on large-scale product image classification across thousands of categories, requiring robust handling of multi-view inputs and high-cardinality targets. Winning approaches predominantly leveraged ensemble architectures, two-stage feature extraction pipelines, and advanced aggregation techniques like KNN retrieval and gradient boosting stacking. Success hinged on mitigating representation bottlenecks, managing dataset leakage via hash matching and class priors, and optimizing training strategies under varying hardware constraints.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_inversion-processing-bson-files](notebooks/votes_01_inversion-processing-bson-files/processing-bson-files.ipynb)
- [votes_02_humananalog-keras-generator-for-reading-directly-from-bson](notebooks/votes_02_humananalog-keras-generator-for-reading-directly-from-bson/keras-generator-for-reading-directly-from-bson.ipynb)
- [votes_03_vfdev5-data-visualization-and-analysis](notebooks/votes_03_vfdev5-data-visualization-and-analysis/data-visualization-and-analysis.ipynb)
- [votes_04_blazeka-multi-gpu-tensorflow-convnet-0-65](notebooks/votes_04_blazeka-multi-gpu-tensorflow-convnet-0-65/multi-gpu-tensorflow-convnet-0-65.ipynb)
- [votes_05_mihaskalic-keras-xception-model-0-68-on-pl-weights](notebooks/votes_05_mihaskalic-keras-xception-model-0-68-on-pl-weights/keras-xception-model-0-68-on-pl-weights.ipynb)
- [votes_06_bguberfain-not-so-naive-way-to-convert-bson-to-files](notebooks/votes_06_bguberfain-not-so-naive-way-to-convert-bson-to-files/not-so-naive-way-to-convert-bson-to-files.ipynb)
- [votes_07_bguberfain-just-showing-a-few-images](notebooks/votes_07_bguberfain-just-showing-a-few-images/just-showing-a-few-images.ipynb)
- [votes_08_cerebrium-multi-class-logistic-regression-using-tensor-flow](notebooks/votes_08_cerebrium-multi-class-logistic-regression-using-tensor-flow/multi-class-logistic-regression-using-tensor-flow.ipynb)
- [votes_09_ezietsman-inception-v3-finetune](notebooks/votes_09_ezietsman-inception-v3-finetune/inception-v3-finetune.ipynb)
- [votes_10_sophieg-explore-dataset](notebooks/votes_10_sophieg-explore-dataset/explore-dataset.ipynb)

The community's top-voted notebooks primarily focus on efficient BSON data parsing, exploratory analysis of extreme class imbalance, and establishing baselines using transfer learning and simple architectures. Rather than complex feature engineering, the emphasis is on memory-efficient streaming, progressive fine-tuning strategies, and multi-GPU training pipelines to handle large-scale image classification tasks.
