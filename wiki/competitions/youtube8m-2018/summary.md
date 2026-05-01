# The 2nd YouTube-8M Video Understanding Challenge (2018)

**Modality:** video · **Task:** classification · **Metric:** other · **Domain:** video_understanding · **Prize:** $25,000 · **Teams:** 312

This video understanding challenge required maximizing GoogleGlobalAP on the YouTube-8M dataset while adhering to strict model size and efficiency constraints. Winning solutions involved ensembling diverse video representation families, such as NetVLAD and DBoF, often augmented by novel parameter-efficient architectures. The most critical technical insight was the combination of strategic model quantization, weight averaging, and leveraging stable local validation offsets for reliable performance tuning.

---

**Tags:** [video](../../by_modality/video.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [video_understanding](../../by_domain/video_understanding.md) · [2018](../../by_year/2018.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)

This video understanding competition focused on maximizing GAP scores under strict model size and efficiency constraints. Winning approaches predominantly relied on ensembling diverse video representation families (NetVLAD, DBoF, FV, RNNs) alongside novel parameter-efficient architectures like NeXtVLAD. Success was achieved through strategic model quantization, weight averaging, cross-family distillation, and leveraging stable local validation offsets for reliable tuning.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_juliaelliott-starter-kernel-yt8m-2018-sample-data](notebooks/votes_01_juliaelliott-starter-kernel-yt8m-2018-sample-data/starter-kernel-yt8m-2018-sample-data.ipynb)
- [votes_02_ayoubchebbi-youtube-8m-analytics](notebooks/votes_02_ayoubchebbi-youtube-8m-analytics/youtube-8m-analytics.ipynb)
- [votes_03_amansrivastava-exploration-bi-lstm-model](notebooks/votes_03_amansrivastava-exploration-bi-lstm-model/exploration-bi-lstm-model.ipynb)
- [votes_04_mihaskalic-training-video-level-classifier-with-keras](notebooks/votes_04_mihaskalic-training-video-level-classifier-with-keras/training-video-level-classifier-with-keras.ipynb)
- [votes_05_ashishpatel26-youtube-8m-dataset-using-extratreesclassifier](notebooks/votes_05_ashishpatel26-youtube-8m-dataset-using-extratreesclassifier/youtube-8m-dataset-using-extratreesclassifier.ipynb)
- [votes_06_duboviy-starter-kernel-yt8m-2018-sample-data](notebooks/votes_06_duboviy-starter-kernel-yt8m-2018-sample-data/starter-kernel-yt8m-2018-sample-data.ipynb)
- [votes_07_ozlemy-download-training-videos-for-windows](notebooks/votes_07_ozlemy-download-training-videos-for-windows/download-training-videos-for-windows.ipynb)
- [votes_10_anirudh257-exploration-bi-lstm-model-by-aman-srivasthava](notebooks/votes_10_anirudh257-exploration-bi-lstm-model-by-aman-srivasthava/exploration-bi-lstm-model-by-aman-srivasthava.ipynb)

The community's top-voted notebooks primarily focus on foundational exploratory data analysis of the YouTube-8M dataset, emphasizing TFRecord parsing, label co-occurrence graph modeling, and t-SNE visualization. Alongside EDA, contributors provide practical baselines using frequency heuristics and tree-based classifiers, alongside tutorials demonstrating multimodal deep learning pipelines that combine video-level embeddings with frame-level Bi-LSTM sequences. Utility scripts for robust, large-scale dataset downloading and submission formatting round out the collective workflow.
