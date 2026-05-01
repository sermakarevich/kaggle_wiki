# CVPR 2018 WAD Video Segmentation Challenge (2018)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** autonomous_driving · **Prize:** $2,500 · **Teams:** 141

The CVPR 2018 WAD challenge required video and image segmentation for autonomous driving, with top solutions utilizing Mask R-CNN variants for high-resolution instance segmentation. Successful submissions prioritized maximizing input resolution and managing computational resources, often favoring extended training over complex ensembling. The most critical technical insight was the necessity of robust data handling and architectural modifications, such as custom data generators and memory-efficient decoders, to manage non-standard mask formats and GPU constraints.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [autonomous_driving](../../by_domain/autonomous_driving.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_21](solutions/rank_21/solution.md)

The competition focused on video and image segmentation, with top approaches leveraging Mask R-CNN architectures for high-resolution processing. Winning and high-ranking solutions emphasized the critical importance of input resolution and computational resource management, while some explored ensembling strategies that ultimately proved less impactful than extended training.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kmader-data-preprocessing-and-unet-segmentation-gpu](notebooks/votes_01_kmader-data-preprocessing-and-unet-segmentation-gpu/data-preprocessing-and-unet-segmentation-gpu.ipynb)
- [votes_02_jpmiller-cvpr-image-classes](notebooks/votes_02_jpmiller-cvpr-image-classes/cvpr-image-classes.ipynb)
- [votes_03_kmader-vehicle-unet-fcl-segmentation](notebooks/votes_03_kmader-vehicle-unet-fcl-segmentation/vehicle-unet-fcl-segmentation.ipynb)
- [votes_04_aakashnain-firstlook](notebooks/votes_04_aakashnain-firstlook/firstlook.ipynb)
- [votes_05_andrewrib-recovering-the-videos](notebooks/votes_05_andrewrib-recovering-the-videos/recovering-the-videos.ipynb)
- [votes_06_ishootlaser-cvrp-2018-starter-kernel-u-net-with-resnet50](notebooks/votes_06_ishootlaser-cvrp-2018-starter-kernel-u-net-with-resnet50/cvrp-2018-starter-kernel-u-net-with-resnet50.ipynb)
- [votes_07_kmader-pretrained-pspnet-on-driving-scenes](notebooks/votes_07_kmader-pretrained-pspnet-on-driving-scenes/pretrained-pspnet-on-driving-scenes.ipynb)
- [votes_08_kjeanclaude-wad-video-full-implementation-atoz-tfkeras](notebooks/votes_08_kjeanclaude-wad-video-full-implementation-atoz-tfkeras/wad-video-full-implementation-atoz-tfkeras.ipynb)
- [votes_09_kmader-label-analysis](notebooks/votes_09_kmader-label-analysis/label-analysis.ipynb)
- [votes_10_kmader-hr-vehicle-spatial-unet-segmentation](notebooks/votes_10_kmader-hr-vehicle-spatial-unet-segmentation/hr-vehicle-spatial-unet-segmentation.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis of custom 16-bit instance segmentation masks and establishing baseline U-Net/ResNet architectures for autonomous driving scenes. Contributors extensively document workarounds for Keras framework limitations, such as patching PIL for non-standard label formats and implementing custom data generators. Additionally, several notebooks introduce architectural innovations like spatial coordinate injection, fully connected bottleneck modules, and memory-efficient decoders to handle class imbalance and GPU constraints.
