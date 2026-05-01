# Lyft 3D Object Detection for Autonomous Vehicles (2019)

**Modality:** multimodal · **Task:** detection · **Metric:** other · **Domain:** autonomous_driving · **Prize:** $25,000 · **Teams:** 546

The competition required 3D object detection for autonomous vehicles using multimodal data from LiDAR point clouds and camera imagery. Winning solutions adapted SECOND-based architectures, often hybridizing them with 2D camera pipelines or advanced post-processing techniques. The most critical technical insight was achieving high performance through architectural simplification, multi-scale voxelization, and robust 3D bounding box fusion rather than complex, heavy models.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [detection](../../by_task/detection.md) · [other](../../by_metric/other.md) · [autonomous_driving](../../by_domain/autonomous_driving.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_19](solutions/rank_19/solution.md)
- [rank_22](solutions/rank_22/solution.md)

This competition focused on 3D object detection using LiDAR point clouds and camera imagery, likely from the Lyft dataset. Winning approaches predominantly adapted SECOND-based architectures (PointPillars, VoxelNet, FHD) and hybridized them with 2D camera pipelines or novel post-processing techniques. Success hinged on architectural simplification, multi-scale voxelization, rigorous test-time augmentation, and custom 3D bounding box fusion strategies rather than heavy reliance on external data or complex sparse convolutions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_tarunpaparaju-lyft-competition-understanding-the-data](notebooks/votes_01_tarunpaparaju-lyft-competition-understanding-the-data/lyft-competition-understanding-the-data.ipynb)
- [votes_02_gzuidhof-reference-model](notebooks/votes_02_gzuidhof-reference-model/reference-model.ipynb)
- [votes_03_meaninglesslives-lyft3d-inference-prediction-visualization](notebooks/votes_03_meaninglesslives-lyft3d-inference-prediction-visualization/lyft3d-inference-prediction-visualization.ipynb)
- [votes_04_meaninglesslives-lyft3d-inference-kernel](notebooks/votes_04_meaninglesslives-lyft3d-inference-kernel/lyft3d-inference-kernel.ipynb)
- [votes_05_rishabhiitbhu-eda-understanding-the-dataset-with-3d-plots](notebooks/votes_05_rishabhiitbhu-eda-understanding-the-dataset-with-3d-plots/eda-understanding-the-dataset-with-3d-plots.ipynb)
- [votes_06_fanconic-yolov3-keras-image-object-detection](notebooks/votes_06_fanconic-yolov3-keras-image-object-detection/yolov3-keras-image-object-detection.ipynb)
- [votes_07_asimandia-lyft3d-inference-kernel](notebooks/votes_07_asimandia-lyft3d-inference-kernel/lyft3d-inference-kernel.ipynb)
- [votes_08_stalkermustang-converting-lyft-dataset-to-kitty-format](notebooks/votes_08_stalkermustang-converting-lyft-dataset-to-kitty-format/converting-lyft-dataset-to-kitty-format.ipynb)
- [votes_09_zikazika-what-is-object-detection-yolo](notebooks/votes_09_zikazika-what-is-object-detection-yolo/what-is-object-detection-yolo.ipynb)
- [votes_10_xhlulu-lyft-eda-animations-generating-csvs](notebooks/votes_10_xhlulu-lyft-eda-animations-generating-csvs/lyft-eda-animations-generating-csvs.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis of the Lyft 3D object detection dataset, tutorials on foundational and modern object detection architectures, and practical inference pipelines that bridge 2D BEV segmentation to 3D bounding box submissions. Contributors emphasize coordinate system transformations, class-specific height priors, morphological filtering, and lightweight U-Net implementations to handle LiDAR point clouds and camera data efficiently. Several notebooks also provide utility workflows for dataset format conversion and rapid baseline generation using pretrained models.
