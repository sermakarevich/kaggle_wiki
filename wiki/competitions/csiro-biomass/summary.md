# CSIRO - Image2Biomass Prediction (2025)

**Modality:** image · **Task:** regression · **Metric:** other · **Domain:** agriculture · **Prize:** $75,000 · **Teams:** 3,805

This regression competition required predicting pasture biomass from limited, artifact-prone imagery using self-supervised vision models. Winning solutions leveraged DINOv3 backbones combined with multi-stream processing and visual prompt tuning, often fusing these features with tabular data. The most critical technical insight was that robust data cleaning, careful cross-validation, and strict post-processing constraints were more impactful than complex model architectures.

---

**Tags:** [image](../../by_modality/image.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [agriculture](../../by_domain/agriculture.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_37](solutions/rank_37/solution.md)

This biomass regression competition challenged participants to predict pasture biomass from limited, artifact-prone imagery using self-supervised vision models. Winning approaches predominantly leveraged DINOv3 backbones with innovative architectural adaptations like multi-stream processing, visual prompt tuning, and multi-modal tabular fusion. Success hinged on aggressive data cleaning, synthetic/pseudo-label augmentation, carefully engineered cross-validation splits, and robust post-processing rather than complex loss functions or external data.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_giovannyrodrguez-siglep-dinov3](notebooks/votes_01_giovannyrodrguez-siglep-dinov3/siglep-dinov3.ipynb)
- [votes_02_mayukh18-dinov3-no-tta-postprocess](notebooks/votes_02_mayukh18-dinov3-no-tta-postprocess/dinov3-no-tta-postprocess.ipynb)
- [votes_03_antonoof-0-69-ensemble-3-models-embeddings](notebooks/votes_03_antonoof-0-69-ensemble-3-models-embeddings/0-69-ensemble-3-models-embeddings.ipynb)
- [votes_04_llkh0a-cisro-baseline-train-infer-21-12-dinov3-siglip](notebooks/votes_04_llkh0a-cisro-baseline-train-infer-21-12-dinov3-siglip/cisro-baseline-train-infer-21-12-dinov3-siglip.ipynb)
- [votes_05_jiazhuang-csiro-simple](notebooks/votes_05_jiazhuang-csiro-simple/csiro-simple.ipynb)
- [votes_06_carsoncheng-csiro-dinov2-dense-features-lb-0-66](notebooks/votes_06_carsoncheng-csiro-dinov2-dense-features-lb-0-66/csiro-dinov2-dense-features-lb-0-66.ipynb)
- [votes_07_antonoof-top90-3-models-ensemble-5h-inference](notebooks/votes_07_antonoof-top90-3-models-ensemble-5h-inference/top90-3-models-ensemble-5h-inference.ipynb)
- [votes_08_mattiaangeli-dinov3-baseline-lb-0-70](notebooks/votes_08_mattiaangeli-dinov3-baseline-lb-0-70/dinov3-baseline-lb-0-70.ipynb)
- [votes_09_none00000-lb-0-57-infer-model-code](notebooks/votes_09_none00000-lb-0-57-infer-model-code/lb-0-57-infer-model-code.ipynb)
- [votes_10_antonoof-ensemble-5-models-csiro-0-7-score](notebooks/votes_10_antonoof-ensemble-5-models-csiro-0-7-score/ensemble-5-models-csiro-0-7-score.ipynb)

The top-voted notebooks primarily focus on building robust regression pipelines for biomass estimation, heavily leveraging foundation vision models like DINOv2/v3 and SigLIP alongside custom fusion architectures such as Mamba blocks and FiLM layers. The community emphasizes semantic probing for feature engineering, strict post-processing constraints to enforce biological mass-balance and non-negativity, and extensive test-time augmentation combined with multi-fold averaging to stabilize predictions. A strong focus is placed on managing temporal distribution shifts through group-based cross-validation and optimizing large model training via gradient checkpointing and mixed precision.
