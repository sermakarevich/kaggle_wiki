# Open Images 2019 - Visual Relationship (2019)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** visual_relationships · **Prize:** $25,000 · **Teams:** 200

This competition required detecting visual relationships by accurately localizing objects and classifying the relationship triplet between them. Winning solutions utilized robust detection pipelines, often based on Cascade-RCNN, combined with specialized models or gradient boosting for relationship prediction. The most critical technical insight was that robust detection and careful ensembling of component scores outweighed the complexity of the relationship classifier itself.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [visual_relationships](../../by_domain/visual_relationships.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_xx_94332](solutions/rank_xx_94332/solution.md)

This competition focused on visual relationship detection, where success hinged on accurate object localization and precise triplet classification. Top approaches predominantly leveraged Cascade-RCNN architectures for detection, supplemented by specialized models or gradient boosting for relationship prediction. Ultimately, robust detection pipelines, strategic handling of class imbalance, and careful ensembling of component scores proved more critical than complex relationship classifiers alone.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_seriousran-googld-ai-visual-relationship-data-exploration](notebooks/votes_01_seriousran-googld-ai-visual-relationship-data-exploration/googld-ai-visual-relationship-data-exploration.ipynb)
- [votes_05_hli2020-googld-ai-visual-relationship-data-exploration](notebooks/votes_05_hli2020-googld-ai-visual-relationship-data-exploration/googld-ai-visual-relationship-data-exploration.ipynb)

The top-voted notebooks in this competition are primarily focused on foundational data exploration and submission format decoding rather than modeling or training. They emphasize understanding the Open Images V5 dataset structure, visualizing bounding box coordinate distributions, and clarifying the space-separated string format required for relationship triplet predictions. No advanced architectures, loss functions, or feature engineering techniques are present in this sample set.
