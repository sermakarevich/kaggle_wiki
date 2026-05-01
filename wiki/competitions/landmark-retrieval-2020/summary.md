# Google Landmark Retrieval 2020 (2020)

**Modality:** image · **Task:** classification · **Metric:** custom · **Domain:** computer_vision · **Prize:** $25,000 · **Teams:** 541

The Google Landmarks v2 competition required distinguishing between highly similar visual categories through large-scale image retrieval. Winning solutions utilized large-scale CNN and transformer backbones trained with angular margin losses, such as ArcFace, on clean data subsets. The critical technical insight is that maximizing retrieval accuracy depends on robust metric learning and generating high-quality, discriminative embeddings.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [custom](../../by_metric/custom.md) · [computer_vision](../../by_domain/computer_vision.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_163287](solutions/rank_xx_163287/solution.md)

The Google Landmarks v2 competition focused on large-scale image retrieval, requiring models to distinguish between highly similar visual categories. Winning approaches consistently leveraged large-scale CNN and transformer backbones trained with angular margin losses (primarily ArcFace) on clean dataset subsets. Successful pipelines typically employed multi-resolution training strategies, targeted augmentations, and concatenated multi-model embeddings to maximize retrieval accuracy under strict computational constraints.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_sandy1112-create-and-train-resnet50-from-scratch](notebooks/votes_02_sandy1112-create-and-train-resnet50-from-scratch/create-and-train-resnet50-from-scratch.ipynb)
- [votes_03_mayukh18-creating-submission-from-your-own-model](notebooks/votes_03_mayukh18-creating-submission-from-your-own-model/creating-submission-from-your-own-model.ipynb)
- [votes_04_nvnnghia-main-0806](notebooks/votes_04_nvnnghia-main-0806/main-0806.ipynb)
- [votes_05_seriousran-google-landmark-retrieval-2020-eda](notebooks/votes_05_seriousran-google-landmark-retrieval-2020-eda/google-landmark-retrieval-2020-eda.ipynb)
- [votes_06_waelkh-landmark2020-delf-model-submission-code](notebooks/votes_06_waelkh-landmark2020-delf-model-submission-code/landmark2020-delf-model-submission-code.ipynb)
- [votes_07_suruili-arcface-gem-train-on-tpu](notebooks/votes_07_suruili-arcface-gem-train-on-tpu/arcface-gem-train-on-tpu.ipynb)
- [votes_08_vineeth1999-baseline-model-0-271](notebooks/votes_08_vineeth1999-baseline-model-0-271/baseline-model-0-271.ipynb)
- [votes_09_mattbast-google-landmark-retrieval-triplet-loss](notebooks/votes_09_mattbast-google-landmark-retrieval-triplet-loss/google-landmark-retrieval-triplet-loss.ipynb)

The community's top-voted notebooks span a full competition workflow, beginning with foundational EDA that highlights severe class imbalance and nested directory structures, followed by baseline submissions that leverage pre-trained model artifacts. Several tutorials demonstrate custom training pipelines for architectures like ResNet-50, Xception, and DELF, integrating metric learning losses (ArcFace, Triplet) and TPU-optimized data pipelines. Finally, notebooks detail submission packaging, embedding extraction, and inference formatting to meet strict Kaggle evaluation requirements.
