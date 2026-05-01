# The 3rd YouTube-8M Video Understanding Challenge (2019)

**Modality:** video · **Task:** classification · **Metric:** other · **Domain:** video_understanding · **Prize:** $25,000 · **Teams:** 282

The competition required video classification and temporal localization, challenging participants to bridge the distribution gap between full-video training data and short segment-level testing. Winning solutions employed two-stage candidate generation pipelines, utilizing mixture architectures and strategic ensembling to improve robustness. The most critical technical insight was managing the train/test distribution shift and label scarcity through multi-instance learning or weak supervision.

---

**Tags:** [video](../../by_modality/video.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [video_understanding](../../by_domain/video_understanding.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_21](solutions/rank_21/solution.md)
- [rank_24](solutions/rank_24/solution.md)
- [rank_xx_105867](solutions/rank_xx_105867/solution.md)

This competition focused on video classification and temporal localization, requiring participants to bridge the distribution gap between full-video training data and short segment-level validation/test sets. Winning approaches predominantly utilized a two-stage candidate generation and ranking pipeline, leveraging pre-trained video-level models, mixture architectures (like NeXtVLAD and DBoF variants), and weak supervision or self-training techniques to handle label scarcity. Success heavily depended on strategic ensembling, careful handling of train/test distribution shifts via attention or multi-instance learning, and robust post-processing to filter false positives.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jesucristo-analysis-youtube8m-2019](notebooks/votes_01_jesucristo-analysis-youtube8m-2019/analysis-youtube8m-2019.ipynb)
- [votes_02_inversion-starter-kernel-yt8m-2019-sample-data](notebooks/votes_02_inversion-starter-kernel-yt8m-2019-sample-data/starter-kernel-yt8m-2019-sample-data.ipynb)
- [votes_04_senorcampos-the-peak-muffin-moment](notebooks/votes_04_senorcampos-the-peak-muffin-moment/the-peak-muffin-moment.ipynb)
- [votes_05_frostxu-annotation-analysis-help-to-understand](notebooks/votes_05_frostxu-annotation-analysis-help-to-understand/annotation-analysis-help-to-understand.ipynb)
- [votes_06_aqeelnawaz44-analyse-kernal](notebooks/votes_06_aqeelnawaz44-analyse-kernal/analyse-kernal.ipynb)
- [votes_07_isikkuntay-vid-to-seg-predictions](notebooks/votes_07_isikkuntay-vid-to-seg-predictions/vid-to-seg-predictions.ipynb)
- [votes_08_jagannathrk-analysis-youtube8m-2019](notebooks/votes_08_jagannathrk-analysis-youtube8m-2019/analysis-youtube8m-2019.ipynb)
- [votes_09_isikkuntay-train-set-for-nn-under-construction](notebooks/votes_09_isikkuntay-train-set-for-nn-under-construction/train-set-for-nn-under-construction.ipynb)
- [votes_10_ayoubchebbi-the-3rd-youtube-8m-video-understanding-challenge](notebooks/votes_10_ayoubchebbi-the-3rd-youtube-8m-video-understanding-challenge/the-3rd-youtube-8m-video-understanding-challenge.ipynb)

The community's top-voted notebooks heavily prioritize exploratory data analysis, focusing on parsing TFRecord formats, visualizing multi-label distributions, and modeling category co-occurrences as weighted graphs. Alongside these analytical deep-dives, a few notebooks establish practical baselines using PyTorch MLPs and demonstrate essential post-processing pipelines for segment-based submissions. Collectively, they emphasize efficient I/O handling, dequantization of pre-computed features, and leveraging vocabulary metadata to inform downstream modeling strategies.
