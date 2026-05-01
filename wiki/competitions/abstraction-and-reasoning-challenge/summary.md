# Abstraction and Reasoning Challenge (2020)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** abstract_reasoning · **Prize:** $20,000 · **Teams:** 913

The Abstraction and Reasoning Challenge requires participants to deduce underlying rules governing transformations between input and output grids. Winning solutions prioritize heuristic, rule-based pipelines and custom Domain-Specific Languages over deep learning, focusing on structural property extraction and combinatorial candidate generation. The critical insight is that success relies less on complex model architectures and more on clever augmentation, strict constraint management, and efficient search space exploration.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [abstract_reasoning](../../by_domain/abstract_reasoning.md) · [2020](../../by_year/2020.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)

The ARC competition challenges participants to solve grid-based reasoning tasks by discovering underlying rules from limited training examples. Winning approaches predominantly favor heuristic, rule-based pipelines and custom Domain-Specific Languages (DSL) over traditional deep learning, focusing on efficient search spaces, structural property extraction, and combinatorial candidate generation. Success hinges on clever augmentation, strict constraint management, and iterative leaderboard-driven tuning rather than complex model architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_arsenynerinovsky-cellular-automata-as-a-language-for-reasoning](notebooks/votes_01_arsenynerinovsky-cellular-automata-as-a-language-for-reasoning/cellular-automata-as-a-language-for-reasoning.ipynb)
- [votes_02_tarunpaparaju-arc-competition-eda-pytorch-cnn](notebooks/votes_02_tarunpaparaju-arc-competition-eda-pytorch-cnn/arc-competition-eda-pytorch-cnn.ipynb)
- [votes_03_inversion-abstraction-and-reasoning-starter-notebook](notebooks/votes_03_inversion-abstraction-and-reasoning-starter-notebook/abstraction-and-reasoning-starter-notebook.ipynb)
- [votes_04_boliu0-visualizing-all-task-pairs-with-gridlines](notebooks/votes_04_boliu0-visualizing-all-task-pairs-with-gridlines/visualizing-all-task-pairs-with-gridlines.ipynb)
- [votes_05_zenol42-dsl-and-genetic-algorithm-applied-to-arc](notebooks/votes_05_zenol42-dsl-and-genetic-algorithm-applied-to-arc/dsl-and-genetic-algorithm-applied-to-arc.ipynb)
- [votes_06_meaninglesslives-using-decision-trees-for-arc](notebooks/votes_06_meaninglesslives-using-decision-trees-for-arc/using-decision-trees-for-arc.ipynb)
- [votes_07_adityaork-decision-tree-smart-data-augmentation](notebooks/votes_07_adityaork-decision-tree-smart-data-augmentation/decision-tree-smart-data-augmentation.ipynb)
- [votes_08_nagiss-manual-coding-for-the-first-10-tasks](notebooks/votes_08_nagiss-manual-coding-for-the-first-10-tasks/manual-coding-for-the-first-10-tasks.ipynb)
- [votes_09_teddykoker-training-cellular-automata-part-ii-learning-tasks](notebooks/votes_09_teddykoker-training-cellular-automata-part-ii-learning-tasks/training-cellular-automata-part-ii-learning-tasks.ipynb)
- [votes_10_yakuben-basic-cnn-approach](notebooks/votes_10_yakuben-basic-cnn-approach/basic-cnn-approach.ipynb)

The community's top-voted notebooks for the ARC competition span a wide spectrum of approaches, ranging from manual rule-based programming and cellular automata to traditional machine learning with hand-crafted spatial features and supervised deep learning baselines. Contributors heavily emphasize per-task training strategies, custom color/geometric augmentations, and pixel-wise or grid-level transformations to overcome the dataset's extreme few-shot nature. While some focus on exploratory visualization and foundational tutorials, others demonstrate how symbolic program synthesis, decision trees, and recurrent CNNs can effectively map input grids to outputs without relying on large-scale pretraining.
