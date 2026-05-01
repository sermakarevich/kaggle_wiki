# Google Cloud & YouTube-8M Video Understanding Challenge (2017)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** video_tagging · **Prize:** $100,000 · **Teams:** 655

The competition involved large-scale video classification, requiring models to tag content from massive video datasets. Top performance was achieved by straightforward ensembling of diverse architectures, such as LSTMs, MoE networks, and MLP-ResNets. The most critical technical insight is that simple weighted aggregation of multiple models consistently outperformed complex data pipelines or advanced validation schemes.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [video_tagging](../../by_domain/video_tagging.md) · [2017](../../by_year/2017.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_66](solutions/rank_66/solution.md)
- [rank_xx_34044](solutions/rank_xx_34044/solution.md)
- [rank_xx_34820](solutions/rank_xx_34820/solution.md)

This competition centers on video classification tasks, with top performers optimizing metrics like GAP@20. Winning approaches consistently prioritize straightforward ensembling of diverse architectures over complex data pipelines or advanced validation schemes. The most successful strategies leverage frame-level features and combine multiple models—such as LSTMs, MoE networks, and MLP-ResNets—through simple averaging or weighted aggregation to maximize performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_wendykan-starter-explore-youtube8m-sample-data](notebooks/votes_01_wendykan-starter-explore-youtube8m-sample-data/starter-explore-youtube8m-sample-data.ipynb)
- [votes_02_philschmidt-youtube8m-eda](notebooks/votes_02_philschmidt-youtube8m-eda/youtube8m-eda.ipynb)
- [votes_05_xpeuler-frame2nparray](notebooks/votes_05_xpeuler-frame2nparray/frame2nparray.ipynb)
- [votes_06_mnds18-eda-explore-youtube8m-sample-data](notebooks/votes_06_mnds18-eda-explore-youtube8m-sample-data/eda-explore-youtube8m-sample-data.ipynb)
- [votes_08_deshwalmahesh-rnn-you-ve-been-reading-it-the-wrong-way](notebooks/votes_08_deshwalmahesh-rnn-you-ve-been-reading-it-the-wrong-way/rnn-you-ve-been-reading-it-the-wrong-way.ipynb)
- [votes_09_evanmiller-basic-eda](notebooks/votes_09_evanmiller-basic-eda/basic-eda.ipynb)

The community's top-voted notebooks for this competition primarily focus on exploratory data analysis (EDA) of multi-label video datasets, establishing baseline models using pre-extracted RGB and audio features, and providing practical utilities for handling TFRecord formats. Several entries emphasize understanding label distributions and co-occurrence patterns, while others demonstrate straightforward multi-input neural architectures and custom evaluation metrics like GAP. The collection also includes conceptual tutorials on recurrent networks and filesystem workarounds for dataset ingestion.
