# BYU - Locating Bacterial Flagellar Motors 2025 (2025)

**Modality:** image · **Task:** detection · **Metric:** other · **Domain:** biology · **Prize:** $65,000 · **Teams:** 1,136

This competition focused on localizing bacterial flagellar motors within complex 3D cryo-ET tomograms. Top approaches involved adapting 2D object detection architectures (e.g., YOLO variants) or using 3D segmentation networks to identify motor structures. The most critical technical insight was the necessity of robust 3D post-processing, including graph-based clustering and tomogram-level data splitting, to consolidate detections and prevent data leakage.

---

**Tags:** [image](../../by_modality/image.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [biology](../../by_domain/biology.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_20](solutions/rank_20/solution.md)
- [rank_369](solutions/rank_369/solution.md)

This cryo-ET tomography competition focused on localizing bacterial flagellar motors in 3D volumes, where winning approaches heavily relied on GPU-accelerated augmentations, voxel resampling to fixed spacings, and robust post-processing like quantile thresholding or graph-based clustering. Top solutions diverged between dense segmentation/classification pipelines (3D U-Nets, ResNets) and keypoint/detection frameworks (YOLO variants, GraphSAGE), with all authors ultimately abandoning strict local cross-validation in favor of direct leaderboard-driven iteration and model soup or fusion ensembling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sharifi76-eda-visualization-yolov8](notebooks/votes_01_sharifi76-eda-visualization-yolov8/eda-visualization-yolov8.ipynb)
- [votes_02_hideyukizushi-byu-singleyolov10-map-0-948-f1-0-88-onlyinf-lb-762](notebooks/votes_02_hideyukizushi-byu-singleyolov10-map-0-948-f1-0-88-onlyinf-lb-762/byu-singleyolov10-map-0-948-f1-0-88-onlyinf-lb-762.ipynb)
- [votes_03_andrewjdarley-submission-notebook](notebooks/votes_03_andrewjdarley-submission-notebook/submission-notebook.ipynb)
- [votes_04_andrewjdarley-train-yolo](notebooks/votes_04_andrewjdarley-train-yolo/train-yolo.ipynb)
- [votes_05_playwithme-lb0-81-mhafyolo-tta-wbf-submission-notebook](notebooks/votes_05_playwithme-lb0-81-mhafyolo-tta-wbf-submission-notebook/lb0-81-mhafyolo-tta-wbf-submission-notebook.ipynb)
- [votes_06_andrewjdarley-visualize-data](notebooks/votes_06_andrewjdarley-visualize-data/visualize-data.ipynb)
- [votes_07_andrewjdarley-parse-data](notebooks/votes_07_andrewjdarley-parse-data/parse-data.ipynb)
- [votes_08_pondelion-byu-deim-single-model-inference](notebooks/votes_08_pondelion-byu-deim-single-model-inference/byu-deim-single-model-inference.ipynb)
- [votes_09_andrewjdarley-byu-biophysics-group-starter](notebooks/votes_09_andrewjdarley-byu-biophysics-group-starter/byu-biophysics-group-starter.ipynb)
- [votes_10_junkoda-speed-up-inference](notebooks/votes_10_junkoda-speed-up-inference/speed-up-inference.ipynb)

The community's top-voted notebooks focus on adapting 2D object detection architectures (primarily YOLOv8, YOLOv10, DEIM, and ConvNeXt) to locate bacterial flagellar motors in 3D cryo-ET tomograms. They heavily emphasize tomogram-level data splitting to prevent slice-level leakage, percentile-based contrast normalization, and custom 3D post-processing (NMS/clustering) to consolidate redundant slice detections into single 3D coordinates. Inference optimization techniques such as GPU-accelerated preprocessing, FP16 precision, dynamic batching, and TTA/WBF are also widely featured alongside robust validation and checkpointing strategies.
