# Stanford RNA 3D Folding Part 2 (2026)

**Modality:** text · **Task:** regression · **Metric:** other · **Domain:** structural_biology · **Prize:** $75,000 · **Teams:** 1,867

This competition required predicting the 3D structure of RNA under compute constraints, with the metric rewarding structural diversity across multiple predictions rather than single-model accuracy. Winning solutions employed length-adaptive multi-model ensembles, hybridizing template-based modeling with advanced diffusion and foundation models. The critical technical insight was leveraging robust chunking, geometric refinement, and structural priors to generate diverse, high-quality conformations for stochastic scoring.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [structural_biology](../../by_domain/structural_biology.md) · [2026](../../by_year/2026.md)
**Models:** [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_10](solutions/rank_10/solution.md)

This competition focused on RNA 3D structure prediction under strict compute constraints, where the scoring metric rewarded structural diversity across five predictions per target rather than single-model accuracy. Winning approaches consistently leveraged length-adaptive multi-model ensembles, combining template-based modeling (TBM) with diffusion/foundation models like Protenix and RNAPro. Key success factors included strategic template reranking, injecting structural priors (e.g., base-pair probabilities), and implementing robust chunking/geometry refinement pipelines to handle long sequences and stochastic scoring environments.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_asimandia-stanford-rna-3d-folding](notebooks/votes_01_asimandia-stanford-rna-3d-folding/stanford-rna-3d-folding.ipynb)
- [votes_02_sigmaborov-stanford-rna-3d-folding-top-1-solution](notebooks/votes_02_sigmaborov-stanford-rna-3d-folding-top-1-solution/stanford-rna-3d-folding-top-1-solution.ipynb)
- [votes_03_artemevstafyev-stanford-rna-3d-folding](notebooks/votes_03_artemevstafyev-stanford-rna-3d-folding/stanford-rna-3d-folding.ipynb)
- [votes_04_amirrezaaleyasin-openrnafold-starter3](notebooks/votes_04_amirrezaaleyasin-openrnafold-starter3/openrnafold-starter3.ipynb)
- [votes_05_nihilisticneuralnet-stanford-rna-folding-2-template-based-approach](notebooks/votes_05_nihilisticneuralnet-stanford-rna-folding-2-template-based-approach/stanford-rna-folding-2-template-based-approach.ipynb)
- [votes_06_artemevstafyev-high-score-without-hash](notebooks/votes_06_artemevstafyev-high-score-without-hash/high-score-without-hash.ipynb)
- [votes_07_llkh0a-stanford-rna-3d-folding-part-2-protenix-tbm](notebooks/votes_07_llkh0a-stanford-rna-3d-folding-part-2-protenix-tbm/stanford-rna-3d-folding-part-2-protenix-tbm.ipynb)
- [votes_08_jaejohn-rnapro-inference-with-tbm](notebooks/votes_08_jaejohn-rnapro-inference-with-tbm/rnapro-inference-with-tbm.ipynb)
- [votes_09_datasciencegrad-stanford-rna-3d-tabm-optimized-stable-lb-0-371](notebooks/votes_09_datasciencegrad-stanford-rna-3d-tabm-optimized-stable-lb-0-371/stanford-rna-3d-tabm-optimized-stable-lb-0-371.ipynb)
- [votes_10_nihilisticneuralnet-0-409-stanford-rna-folding-2-protenix-template](notebooks/votes_10_nihilisticneuralnet-0-409-stanford-rna-folding-2-protenix-template/0-409-stanford-rna-folding-2-protenix-template.ipynb)

The community's top notebooks focus almost exclusively on hybrid inference pipelines for RNA 3D structure prediction, combining template-based modeling (TBM), diffusion-based generative models, and geometric fallbacks. Rather than training new architectures, participants leverage classical sequence alignment, coordinate adaptation, and adaptive physical constraints to generate diverse, submission-ready conformations. A recurring theme is robust handling of long sequences via overlapping chunking and Kabsch-aligned stitching, alongside careful stoichiometry parsing for multi-chain complexes.
