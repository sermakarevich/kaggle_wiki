# Stanford Ribonanza RNA Folding (2023)

**Modality:** text · **Task:** regression · **Metric:** mae · **Domain:** structural_biology · **Prize:** $100,000 · **Teams:** 755

The Stanford Ribonanza competition required predicting nucleotide reactivities and error profiles from RNA sequences and structural priors. Winning solutions utilized transformer architectures, such as ESM2 and custom variants, which were critically augmented by integrating base-pairing probability matrices into the attention mechanisms. The most crucial technical insight was the necessity of rigorous data handling, specifically managing signal-to-noise ratios and employing sequence similarity-based validation splits to prevent data leakage.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [mae](../../by_metric/mae.md) · [structural_biology](../../by_domain/structural_biology.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_21](solutions/rank_21/solution.md)
- [rank_xx_440702](solutions/rank_xx_440702/solution.md)
- [rank_xx_460301](solutions/rank_xx_460301/solution.md)

The Stanford Ribonanza RNA Folding competition focused on predicting nucleotide reactivities and error profiles from RNA sequences and structural priors. Winning approaches predominantly leveraged transformer-based architectures (e.g., Squeezeformer, RNAdegformer, ESM2) augmented with base-pairing probability (BPP) matrices, often integrating structural biases directly into attention mechanisms or using them as auxiliary inputs. Success hinged on careful handling of signal-to-noise ratios, sequence similarity-based validation splits to prevent leakage, and strategic ensembling or synthetic data generation to mitigate experimental noise.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_iafoss-rna-starter-0-186-lb](notebooks/votes_01_iafoss-rna-starter-0-186-lb/rna-starter-0-186-lb.ipynb)
- [votes_02_brainbowrna-rna-science-computational-environment](notebooks/votes_02_brainbowrna-rna-science-computational-environment/rna-science-computational-environment.ipynb)
- [votes_03_iafoss-rna-starter-submission-0-186-lb](notebooks/votes_03_iafoss-rna-starter-submission-0-186-lb/rna-starter-submission-0-186-lb.ipynb)
- [votes_04_shlomoron-srrf-transformer-tpu-inference](notebooks/votes_04_shlomoron-srrf-transformer-tpu-inference/srrf-transformer-tpu-inference.ipynb)
- [votes_05_shlomoron-srrf-transformer-tpu-training](notebooks/votes_05_shlomoron-srrf-transformer-tpu-training/srrf-transformer-tpu-training.ipynb)
- [votes_06_ayushs9020-understanding-the-competition-standford-ribonaza](notebooks/votes_06_ayushs9020-understanding-the-competition-standford-ribonaza/understanding-the-competition-standford-ribonaza.ipynb)
- [votes_07_dschettler8845-sr-rna-reactivity-learn-eda-baseline](notebooks/votes_07_dschettler8845-sr-rna-reactivity-learn-eda-baseline/sr-rna-reactivity-learn-eda-baseline.ipynb)
- [votes_08_rafiko1-standford-ribonanza-rna-theory-short-eda](notebooks/votes_08_rafiko1-standford-ribonanza-rna-theory-short-eda/standford-ribonanza-rna-theory-short-eda.ipynb)
- [votes_09_jocelyndumlao-rna-structure-prediction-performance-analysis](notebooks/votes_09_jocelyndumlao-rna-structure-prediction-performance-analysis/rna-structure-prediction-performance-analysis.ipynb)
- [votes_10_fnands-a-quick-gnn-baseline](notebooks/votes_10_fnands-a-quick-gnn-baseline/a-quick-gnn-baseline.ipynb)

The community's top notebooks span biological EDA and RNA structure visualization, foundational Transformer and GNN baselines, and optimized training/inference pipelines for variable-length sequence modeling. Contributors emphasize rigorous data filtering (SN thresholds), sequence padding/masking, and domain-specific preprocessing like nucleotide mapping and external structural feature integration. Architectural choices lean heavily toward lightweight custom Transformers with sinusoidal positional encoding, alongside graph-based approaches and pre-trained language model embeddings.
