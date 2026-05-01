# Google AI Open Images - Visual Relationship Track (2018)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** computer_vision · **Prize:** $20,000 · **Teams:** 231

This competition required detecting object pairs, their attributes, and the spatial relationships connecting them within an image. Winning solutions typically decomposed the problem, utilizing pre-trained object detectors like Faster R-CNN combined with specialized CNNs and gradient boosting for relationship classification. The most critical technical insight was the necessity of sophisticated spatial feature engineering and robust probability fusion to maximize performance.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [computer_vision](../../by_domain/computer_vision.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_45](solutions/rank_45/solution.md)

This competition focused on visual relationship detection, requiring models to identify object pairs, their attributes, and spatial relationships. Winning approaches consistently decomposed the task into object detection and relationship classification stages, leveraging pre-trained detectors (e.g., Faster R-CNN, YOLO, RetinaNet) alongside specialized CNNs and gradient boosting models. Successful pipelines heavily relied on spatial feature engineering, careful handling of class imbalance and unchecked ground-truth labels, and strategic post-processing or probability fusion to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

The analyzed top-voted notebooks focus primarily on utility and submission workflows rather than exploratory data analysis or predictive modeling. They emphasize minimal file I/O patterns and ensuring output structures strictly match competition requirements for automated evaluation. This highlights a foundational aspect of Kaggle competitions where correctly formatted submissions are critical.
