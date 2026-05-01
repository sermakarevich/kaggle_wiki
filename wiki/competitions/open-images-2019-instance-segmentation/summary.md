# Open Images 2019 - Instance Segmentation (2019)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** computer_vision · **Prize:** $25,000 · **Teams:** 193

This competition required instance segmentation across a massive, highly imbalanced, and hierarchical 300-class dataset. Winning solutions combined robust detection backbones with specialized segmentation heads, utilizing multiscale training and mask-level NMS. The most critical technical insight is the necessity of specialized sampling and dataset splitting strategies to effectively mitigate severe class imbalance and exploit the inherent class hierarchy.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [computer_vision](../../by_domain/computer_vision.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_20](solutions/rank_20/solution.md)

This competition focused on instance segmentation for a highly imbalanced, hierarchical 300-class dataset (Open Images). Winning approaches consistently tackled severe class imbalance and class hierarchy through specialized sampling strategies, dataset splitting, and hierarchical mask expansion. Successful pipelines typically combined robust detection backbones with segmentation heads, leveraging multiscale training, heatmap averaging, and mask-level NMS to maximize final scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_iiyamaiiyama-how-to-submit-prediction](notebooks/votes_01_iiyamaiiyama-how-to-submit-prediction/how-to-submit-prediction.ipynb)
- [votes_02_saravanakumar123-goolge-instance-segmentation-with-sample-intro](notebooks/votes_02_saravanakumar123-goolge-instance-segmentation-with-sample-intro/goolge-instance-segmentation-with-sample-intro.ipynb)
- [votes_03_anshuljdhingra-instance-segmentation](notebooks/votes_03_anshuljdhingra-instance-segmentation/instance-segmentation.ipynb)
- [votes_04_gowrishankarin-basic-eda-with-plotly-and-images](notebooks/votes_04_gowrishankarin-basic-eda-with-plotly-and-images/basic-eda-with-plotly-and-images.ipynb)
- [votes_05_drobchak1988-competitions-open-images2019-instance-segmentation](notebooks/votes_05_drobchak1988-competitions-open-images2019-instance-segmentation/competitions-open-images2019-instance-segmentation.ipynb)
- [votes_06_elvinagammed-segmentation-metrics-object-detection](notebooks/votes_06_elvinagammed-segmentation-metrics-object-detection/segmentation-metrics-object-detection.ipynb)
- [votes_07_tanreinama-training-fasterrnn-in-pytorch](notebooks/votes_07_tanreinama-training-fasterrnn-in-pytorch/training-fasterrnn-in-pytorch.ipynb)
- [votes_08_shivamanhar-oi-image-segmentation](notebooks/votes_08_shivamanhar-oi-image-segmentation/oi-image-segmentation.ipynb)
- [votes_09_volody-threshold-segmentation](notebooks/votes_09_volody-threshold-segmentation/threshold-segmentation.ipynb)
- [votes_10_sudoshivam-segment-anything-model-sam-instance-segmentation](notebooks/votes_10_sudoshivam-segment-anything-model-sam-instance-segmentation/segment-anything-model-sam-instance-segmentation.ipynb)

The community's top-voted notebooks primarily focus on inference pipelines and baseline implementations for instance segmentation, leveraging pre-trained architectures like Mask R-CNN, Faster R-CNN, and SAM. Alongside these deployment-focused guides, the collection includes practical EDA workflows for image metadata exploration, training pipelines for custom data preparation, and conceptual tutorials on segmentation metrics and traditional thresholding techniques. Together, they provide a comprehensive roadmap from data inspection to model deployment for object detection and segmentation tasks.
