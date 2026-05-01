# RSNA 2022 Cervical Spine Fracture Detection (2022)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $30,000 · **Teams:** 883

This competition required detecting cervical spine fractures from 3D medical images using a weighted log loss metric. Winning solutions utilized decoupled multi-stage pipelines, combining 3D segmentation to isolate vertebrae with sequence models for final study-level classification. The most critical technical insight involves constructing specialized 2.5D inputs and employing pseudo-labeling to effectively manage data scarcity and volumetric data constraints.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_32](solutions/rank_32/solution.md)

This competition focused on cervical spine fracture detection from 3D medical imaging data, where top performers consistently adopted decoupled two- or three-stage pipelines. Winning approaches typically combined 3D or 2.5D segmentation to isolate vertebrae with sequence-based classification models (CNNs, RNNs, or Transformers) to aggregate slice-level signals into study-level predictions, heavily leveraging pseudo-labeling, bounding box annotations, and careful 2.5D input construction to overcome data scarcity and storage constraints.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vslaykovsky-infer-pytorch-effnetv2-single-model-lb-0-49](notebooks/votes_01_vslaykovsky-infer-pytorch-effnetv2-single-model-lb-0-49/infer-pytorch-effnetv2-single-model-lb-0-49.ipynb)
- [votes_02_vslaykovsky-train-pytorch-effnetv2-baseline-cv-0-49](notebooks/votes_02_vslaykovsky-train-pytorch-effnetv2-baseline-cv-0-49/train-pytorch-effnetv2-baseline-cv-0-49.ipynb)
- [votes_03_andradaolteanu-rsna-fracture-detection-dicom-images-explore](notebooks/votes_03_andradaolteanu-rsna-fracture-detection-dicom-images-explore/rsna-fracture-detection-dicom-images-explore.ipynb)
- [votes_04_samuelcortinhas-rsna-fracture-detection-in-depth-eda](notebooks/votes_04_samuelcortinhas-rsna-fracture-detection-in-depth-eda/rsna-fracture-detection-in-depth-eda.ipynb)
- [votes_05_haqishen-rsna-2022-1st-place-solution-train-stage1](notebooks/votes_05_haqishen-rsna-2022-1st-place-solution-train-stage1/rsna-2022-1st-place-solution-train-stage1.ipynb)
- [votes_06_vslaykovsky-pytorch-effnetv2-vertebrae-detection-acc-0-95](notebooks/votes_06_vslaykovsky-pytorch-effnetv2-vertebrae-detection-acc-0-95/pytorch-effnetv2-vertebrae-detection-acc-0-95.ipynb)
- [votes_07_thedevastator-tf-rsna-efficient-net-baseline](notebooks/votes_07_thedevastator-tf-rsna-efficient-net-baseline/tf-rsna-efficient-net-baseline.ipynb)
- [votes_08_cbeaud-rsna-fracture-detection-ensemble-solution](notebooks/votes_08_cbeaud-rsna-fracture-detection-ensemble-solution/rsna-fracture-detection-ensemble-solution.ipynb)
- [votes_09_samuelcortinhas-extracting-vertebrae-c1-c7](notebooks/votes_09_samuelcortinhas-extracting-vertebrae-c1-c7/extracting-vertebrae-c1-c7.ipynb)
- [votes_10_andradaolteanu-rsna-fracture-detect-pytorch-densenet-train](notebooks/votes_10_andradaolteanu-rsna-fracture-detect-pytorch-densenet-train/rsna-fracture-detect-pytorch-densenet-train.ipynb)

The top-voted notebooks collectively span exploratory data analysis, baseline modeling, and advanced training pipelines for cervical spine fracture detection. They predominantly leverage PyTorch and TensorFlow with architectures like EfficientNet-V2, ResNet-18, and DenseNet-121, often adapting 2D CNNs to 3D volumetric inputs. Key community strategies focus on rigorous data leakage prevention via GroupKFold, custom weighted loss functions aligned with the competition metric, and hybrid 2D/3D ensembling techniques.
