# Google AI4Code – Understand Code in Python Notebooks (2022)

**Modality:** text · **Task:** regression · **Metric:** other · **Domain:** code_understanding · **Prize:** $150,000 · **Teams:** 1,135

This competition required models to reconstruct the correct sequence and structure of code and markdown cells within Jupyter notebooks, treating the task as a complex long-range dependency ranking problem. Winning solutions utilized transformer architectures like DeBERTa and CodeBERT, extending sequence lengths and implementing custom loss functions tailored to the Kendall Tau metric. The most critical technical insight was the necessity of optimizing these complex models for practical deployment, specifically through TPU-compatible pipelines and robust ensembling strategies.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [code_understanding](../../by_domain/code_understanding.md) · [2022](../../by_year/2022.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_326970](solutions/rank_xx_326970/solution.md)
- [rank_xx_332646](solutions/rank_xx_332646/solution.md)

This competition focused on sorting and structuring code and markdown cells within Jupyter notebooks, requiring models to capture long-range dependencies and cross-cell relationships. Winning approaches predominantly leveraged transformer-based architectures (notably DeBERTa and CodeBERT variants) with extended sequence lengths, custom loss functions aligned with the ranking metric, and strategic data handling like oversampling large notebooks or using auxiliary training heads. Success hinged on balancing architectural complexity with practical optimizations such as TPU-compatible pipelines, ground-truth-informed post-processing, and targeted ensembling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryanholbrook-getting-started-with-ai4code](notebooks/votes_01_ryanholbrook-getting-started-with-ai4code/getting-started-with-ai4code.ipynb)
- [votes_02_suicaokhoailang-stronger-baseline-with-code-cells](notebooks/votes_02_suicaokhoailang-stronger-baseline-with-code-cells/stronger-baseline-with-code-cells.ipynb)
- [votes_03_vad13irt-optimization-approaches-for-transformers](notebooks/votes_03_vad13irt-optimization-approaches-for-transformers/optimization-approaches-for-transformers.ipynb)
- [votes_04_aerdem4-ai4code-pytorch-distilbert-baseline](notebooks/votes_04_aerdem4-ai4code-pytorch-distilbert-baseline/ai4code-pytorch-distilbert-baseline.ipynb)
- [votes_05_yuanzhezhou-ai4code-pairwise-bertsmall-inference](notebooks/votes_05_yuanzhezhou-ai4code-pairwise-bertsmall-inference/ai4code-pairwise-bertsmall-inference.ipynb)
- [votes_06_thedevastator-codebert-pairwise](notebooks/votes_06_thedevastator-codebert-pairwise/codebert-pairwise.ipynb)
- [votes_07_cbeaud-ai4code-codebert-pairwise-score-0-8470](notebooks/votes_07_cbeaud-ai4code-codebert-pairwise-score-0-8470/ai4code-codebert-pairwise-score-0-8470.ipynb)
- [votes_08_dohuuthieu-ai4code-codebert-pairwise-score-0-8533](notebooks/votes_08_dohuuthieu-ai4code-codebert-pairwise-score-0-8533/ai4code-codebert-pairwise-score-0-8533.ipynb)
- [votes_09_yuanzhezhou-ai4code-distilbert-inference-777](notebooks/votes_09_yuanzhezhou-ai4code-distilbert-inference-777/ai4code-distilbert-inference-777.ipynb)
- [votes_10_yuanzhezhou-ai4code-pairwise-bertsmall-training](notebooks/votes_10_yuanzhezhou-ai4code-pairwise-bertsmall-training/ai4code-pairwise-bertsmall-training.ipynb)

The top-voted notebooks for the AI4Code competition primarily focus on establishing baselines, providing optimization tutorials, and developing ensemble strategies to reconstruct shuffled Jupyter notebook cell orders. They leverage lexical and structural features alongside transformer architectures like CodeBERT and DistilBERT, framing the task as either direct regression or pairwise ranking. A recurring emphasis is placed on preventing data leakage through ancestor-aware validation splits and combining heterogeneous rank predictions via index averaging.
