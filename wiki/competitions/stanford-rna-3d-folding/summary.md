# Stanford RNA 3D Folding (2025)

**Modality:** text · **Task:** regression · **Metric:** other · **Domain:** structural_biology · **Prize:** $75,000 · **Teams:** 1,516

The competition focused on predicting the 3D structure of RNA sequences, evaluated by the Ribonanza TM-Score. Winning approaches employed hybrid pipelines that dynamically combined template-based coordinate inheritance with optimized deep learning architectures like DRfold2. The most critical technical insight is the engineering of robust inference pipelines, utilizing strategies such as test-time averaging and sequence-length splitting to maximize performance under strict resource constraints.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [structural_biology](../../by_domain/structural_biology.md) · [2025](../../by_year/2025.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_xx_566906](solutions/rank_xx_566906/solution.md)

This competition focused on RNA 3D structure prediction, emphasizing the effective use of evolutionary conservation and template-based coordinate inheritance. Winning approaches primarily leveraged hybrid pipelines that dynamically route sequences between template-based modeling and optimized deep learning architectures like DRfold2, while alternative submissions explored lightweight, clustering-based classifiers to maximize accuracy under strict hardware constraints.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_adamlogman-randomness](notebooks/votes_01_adamlogman-randomness/randomness.ipynb)
- [votes_02_shujun717-ribonanzanet-3d-inference](notebooks/votes_02_shujun717-ribonanzanet-3d-inference/ribonanzanet-3d-inference.ipynb)
- [votes_03_hengck23-vfold-baseline-offline](notebooks/votes_03_hengck23-vfold-baseline-offline/vfold-baseline-offline.ipynb)
- [votes_04_shujun717-ribonanzanet-3d-finetune](notebooks/votes_04_shujun717-ribonanzanet-3d-finetune/ribonanzanet-3d-finetune.ipynb)
- [votes_05_youhanlee-boltz-1-inference-submission](notebooks/votes_05_youhanlee-boltz-1-inference-submission/boltz-1-inference-submission.ipynb)
- [votes_06_ogurtsov-rhofold-ribonanzanet-msas-lb-0-215](notebooks/votes_06_ogurtsov-rhofold-ribonanzanet-msas-lb-0-215/rhofold-ribonanzanet-msas-lb-0-215.ipynb)
- [votes_07_fernandosr85-rna-3d-structure](notebooks/votes_07_fernandosr85-rna-3d-structure/rna-3d-structure.ipynb)
- [votes_08_ishgirwan-protenix-inference](notebooks/votes_08_ishgirwan-protenix-inference/protenix-inference.ipynb)
- [votes_09_hengck23-lb0-321-simple-drfold-no-msa](notebooks/votes_09_hengck23-lb0-321-simple-drfold-no-msa/lb0-321-simple-drfold-no-msa.ipynb)
- [votes_10_dolbokostya-lb-0-261-rna-3d-noise-changed](notebooks/votes_10_dolbokostya-lb-0-261-rna-3d-noise-changed/lb-0-261-rna-3d-noise-changed.ipynb)

The community's top-voted notebooks primarily focus on building robust inference pipelines for RNA 3D structure prediction, leveraging pre-trained diffusion models (Protenix, Boltz-1) and sequence-to-structure architectures (RibonanzaNet, RhoFold, MSA2XYZ). Authors emphasize practical engineering strategies such as test-time averaging, sequence-length splitting, CIF/PDB parsing, and adapting scientific models for Kaggle's resource constraints. A smaller subset covers exploratory data analysis, memory optimization, and fine-tuning with rotation-invariant losses to address structural biology blind-testing protocols.
