# State Farm Distracted Driver Detection (2016)

**Modality:** image · **Task:** classification · **Metric:** logloss · **Domain:** automotive · **Prize:** $65,000 · **Teams:** 1,438

The competition required classifying driver distraction levels from in-car images using a multiclass loss function. Winning solutions utilized fine-tuned pre-trained CNNs like ResNet and VGG, often incorporating temporal neighbor exploitation or explicit driver localization. The most critical technical insight is the necessity of implementing subject-level cross-validation to prevent data leakage and ensure robust generalization.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [automotive](../../by_domain/automotive.md) · [2016](../../by_year/2016.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_70](solutions/rank_70/solution.md)
- [rank_xx_19971](solutions/rank_xx_19971/solution.md)
- [rank_xx_20747](solutions/rank_xx_20747/solution.md)
- [rank_xx_22017](solutions/rank_xx_22017/solution.md)
- [rank_xx_22464](solutions/rank_xx_22464/solution.md)

The State Farm Distracted Driver Detection competition focused on classifying driver distraction levels from in-car images, with top solutions leveraging pre-trained CNNs, careful data augmentation, and strategic ensembling. Winning approaches typically combined robust cross-validation pipelines with either temporal neighbor exploitation, explicit driver localization, or streamlined fine-tuning of architectures like VGG and ResNet.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jiaodong-vgg-16-pretrained-loss-0-23800](notebooks/votes_01_jiaodong-vgg-16-pretrained-loss-0-23800/vgg-16-pretrained-loss-0-23800.ipynb)
- [votes_02_pierrelouisdanieau-computer-vision-tips-to-increase-accuracy](notebooks/votes_02_pierrelouisdanieau-computer-vision-tips-to-increase-accuracy/computer-vision-tips-to-increase-accuracy.ipynb)
- [votes_04_ismailchaida-cnn-to-detect-driver-actions](notebooks/votes_04_ismailchaida-cnn-to-detect-driver-actions/cnn-to-detect-driver-actions.ipynb)
- [votes_05_varanr-distracted-driver-detection](notebooks/votes_05_varanr-distracted-driver-detection/distracted-driver-detection.ipynb)
- [votes_06_longvan92-using-resnet-99-success-rate-on-validation-test](notebooks/votes_06_longvan92-using-resnet-99-success-rate-on-validation-test/using-resnet-99-success-rate-on-validation-test.ipynb)
- [votes_08_abhinavkrjha-using-cnn-architecture-99-631-accuracy](notebooks/votes_08_abhinavkrjha-using-cnn-architecture-99-631-accuracy/using-cnn-architecture-99-631-accuracy.ipynb)
- [votes_09_bharatsingh213-smartdrivermonitoringsystem](notebooks/votes_09_bharatsingh213-smartdrivermonitoringsystem/smartdrivermonitoringsystem.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baselines and educational tutorials for driver distraction and identification tasks. They heavily emphasize transfer learning with architectures like VGG-16, ResNet-34/50, and Wide Residual Networks, alongside custom CNN implementations. A recurring theme is the critical importance of subject-level cross-validation to prevent data leakage, coupled with strategic data augmentation, normalization, and memory-efficient preprocessing techniques.
