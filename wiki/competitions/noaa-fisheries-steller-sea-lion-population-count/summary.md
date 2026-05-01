# NOAA Fisheries Steller Sea Lion Population Count (2017)

**Modality:** image · **Task:** detection · **Metric:** rmse · **Domain:** wildlife_conservation · **Prize:** $25,000 · **Teams:** 385

This competition required counting and classifying sea lions from aerial imagery, a task complicated by extreme object scale variation and significant domain shifts. Winning solutions combined segmentation or detection backbones with regression heads, utilizing multi-scale augmentations and heatmap generation to improve robustness. The most critical technical insight was the necessity of advanced test-time augmentation and scale-varied ensembling to stabilize performance against distribution gaps.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [rmse](../../by_metric/rmse.md) · [wildlife_conservation](../../by_domain/wildlife_conservation.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_xx_33900](solutions/rank_xx_33900/solution.md)
- [rank_xx_35415](solutions/rank_xx_35415/solution.md)
- [rank_xx_35422](solutions/rank_xx_35422/solution.md)
- [rank_xx_35448](solutions/rank_xx_35448/solution.md)
- [rank_xx_35462](solutions/rank_xx_35462/solution.md)

This competition focused on counting and classifying sea lions in aerial imagery, characterized by extreme object scale variations and significant train-test distribution shifts. Winning approaches predominantly combined segmentation or detection backbones with regression heads, leveraging multi-scale augmentations, heatmap generation, and iterative scale correction to bridge the domain gap. Final submissions heavily relied on test-time augmentation, scale-varied ensembling, and post-processing adjustments to stabilize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_outrunner-use-keras-to-count-sea-lions](notebooks/votes_01_outrunner-use-keras-to-count-sea-lions/use-keras-to-count-sea-lions.ipynb)
- [votes_02_radustoicescu-use-keras-to-classify-sea-lions-0-91-accuracy](notebooks/votes_02_radustoicescu-use-keras-to-classify-sea-lions-0-91-accuracy/use-keras-to-classify-sea-lions-0-91-accuracy.ipynb)
- [votes_04_philschmidt-sea-lion-correlations-cv2-template-matching](notebooks/votes_04_philschmidt-sea-lion-correlations-cv2-template-matching/sea-lion-correlations-cv2-template-matching.ipynb)
- [votes_05_radustoicescu-get-coordinates-using-blob-detection](notebooks/votes_05_radustoicescu-get-coordinates-using-blob-detection/get-coordinates-using-blob-detection.ipynb)
- [votes_06_asymptote-count-extract-sea-lions](notebooks/votes_06_asymptote-count-extract-sea-lions/count-extract-sea-lions.ipynb)
- [votes_07_radustoicescu-count-the-sea-lions-in-the-first-image](notebooks/votes_07_radustoicescu-count-the-sea-lions-in-the-first-image/count-the-sea-lions-in-the-first-image.ipynb)
- [votes_08_kingburrito666-using-base-tensorlfow-to-count-sea-lions-1-22](notebooks/votes_08_kingburrito666-using-base-tensorlfow-to-count-sea-lions-1-22/using-base-tensorlfow-to-count-sea-lions-1-22.ipynb)
- [votes_09_andraszsom-predict-the-number-of-pups](notebooks/votes_09_andraszsom-predict-the-number-of-pups/predict-the-number-of-pups.ipynb)

The community's top notebooks primarily focus on establishing robust baselines and exploratory data analysis, leveraging color-coded reference annotations to automate object detection and coordinate extraction. Contributors extensively experiment with traditional computer vision techniques like blob detection, contour filtering, and template matching, alongside lightweight CNN architectures and regression models for demographic counting. Key insights highlight the critical impact of JPEG compression artifacts, scale variation, and class imbalance, with several authors demonstrating how heuristic post-processing and statistical heuristics can effectively tune leaderboard scores.
