# Google AI Open Images - Object Detection Track (2018)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** computer_vision · **Prize:** $30,000 · **Teams:** 452

The competition required robust object detection across a massive, severely class-imbalanced dataset. Winning solutions avoided monolithic training by segmenting data based on class frequency or hierarchy, and implementing advanced post-processing like Soft-NMS. The critical technical insight was that success depended on meticulous dataset curation and ensemble techniques that specifically prioritized the accurate detection of rare classes.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [computer_vision](../../by_domain/computer_vision.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_19](solutions/rank_19/solution.md)
- [rank_26](solutions/rank_26/solution.md)
- [rank_86](solutions/rank_86/solution.md)
- [rank_xx_62895](solutions/rank_xx_62895/solution.md)

The Open Images Object Detection Challenge 2018 demanded robust handling of severe class imbalance, hierarchical annotation gaps, and massive dataset scales. Winning approaches consistently bypassed monolithic training by splitting data into frequency or hierarchy-based subsets, leveraging custom data generators, and applying targeted post-processing like hierarchical label expansion and Soft-NMS. Success hinged on meticulous dataset curation, dynamic learning rate strategies, and ensemble techniques that prioritized rare classes over dominant ones.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_shivamb-objects-bounding-boxes-using-resnet50-imageai](notebooks/votes_01_shivamb-objects-bounding-boxes-using-resnet50-imageai/objects-bounding-boxes-using-resnet50-imageai.ipynb)
- [votes_02_mihaskalic-classifier-as-a-bounding-box-predictor](notebooks/votes_02_mihaskalic-classifier-as-a-bounding-box-predictor/classifier-as-a-bounding-box-predictor.ipynb)
- [votes_03_sajinpgupta-object-detection-using-yolov3](notebooks/votes_03_sajinpgupta-object-detection-using-yolov3/object-detection-using-yolov3.ipynb)
- [votes_04_aldrin644-bounding-box-prediction-using-faster-rcnn-resnet](notebooks/votes_04_aldrin644-bounding-box-prediction-using-faster-rcnn-resnet/bounding-box-prediction-using-faster-rcnn-resnet.ipynb)
- [votes_05_sajinpgupta-object-detection-yolov2](notebooks/votes_05_sajinpgupta-object-detection-yolov2/object-detection-yolov2.ipynb)
- [votes_06_soumikrakshit-yolo-v3-using-tensorflow-2-0](notebooks/votes_06_soumikrakshit-yolo-v3-using-tensorflow-2-0/yolo-v3-using-tensorflow-2-0.ipynb)
- [votes_07_dinuuu-using-keras-inceptionv3-0-016795](notebooks/votes_07_dinuuu-using-keras-inceptionv3-0-016795/using-keras-inceptionv3-0-016795.ipynb)
- [votes_08_vsmolyakov-tensorflow-object-detection-api-apache-spark](notebooks/votes_08_vsmolyakov-tensorflow-object-detection-api-apache-spark/tensorflow-object-detection-api-apache-spark.ipynb)
- [votes_09_moshel-baseline-object-detection-tf-faster-rcnn-pub](notebooks/votes_09_moshel-baseline-object-detection-tf-faster-rcnn-pub/baseline-object-detection-tf-faster-rcnn-pub.ipynb)
- [votes_10_maheshdadhich-detectors-for-object-detection](notebooks/votes_10_maheshdadhich-detectors-for-object-detection/detectors-for-object-detection.ipynb)

The community's top-voted notebooks primarily focus on starter tutorials and baseline inference pipelines for object detection, leveraging pre-trained architectures like YOLOv2/v3, Faster R-CNN, and ResNet/Inception variants. Rather than extensive EDA or complex feature engineering, the analyses emphasize practical implementation details such as weight mapping, aspect-ratio preservation, and post-processing techniques like non-maximum suppression. Several notebooks also explore scaling strategies and framework-specific optimizations to handle large-scale datasets within Kaggle's environment.
