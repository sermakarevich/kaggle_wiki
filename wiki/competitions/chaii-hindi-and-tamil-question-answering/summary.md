# chaii - Hindi and Tamil Question Answering (2021)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** nlp_qa · **Prize:** $10,000 · **Teams:** 943

The ChAII competition required multilingual question answering across Hindi and Tamil, demanding robust handling of distribution shifts and noisy data. Winning solutions utilized multilingual transformer backbones like XLM-Roberta, fine-tuned on curated external datasets and combined with aggressive data recipes. The most critical technical insight was the necessity of custom logit normalization and strict answer formatting heuristics to effectively bridge the public-private leaderboard discrepancy.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [nlp_qa](../../by_domain/nlp_qa.md) · [2021](../../by_year/2021.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_36](solutions/rank_36/solution.md)

This multilingual question-answering competition demanded robust handling of severe distribution shifts, tokenizer incompatibilities, and noisy training data. Winning approaches universally leveraged multilingual transformer backbones (primarily XLM-Roberta, MURIL, and Rembert) fine-tuned on curated external QA datasets, but diverged significantly on validation strategies and post-processing. The top solutions succeeded by combining aggressive data recipes, custom logit normalization for cross-architecture ensembling, and strict answer formatting heuristics to bridge the public-private leaderboard gap.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_tkm2261-reproduction-of-0-792-notebook](notebooks/votes_01_tkm2261-reproduction-of-0-792-notebook/reproduction-of-0-792-notebook.ipynb)
- [votes_02_thedrcat-chaii-eda-baseline](notebooks/votes_02_thedrcat-chaii-eda-baseline/chaii-eda-baseline.ipynb)
- [votes_03_nkitgupta-text-representations](notebooks/votes_03_nkitgupta-text-representations/text-representations.ipynb)
- [votes_04_rhtsingh-chaii-qa-5-fold-xlmroberta-torch-fit](notebooks/votes_04_rhtsingh-chaii-qa-5-fold-xlmroberta-torch-fit/chaii-qa-5-fold-xlmroberta-torch-fit.ipynb)
- [votes_05_kishalmandal-5-folds-infer-combined-model-0-792](notebooks/votes_05_kishalmandal-5-folds-infer-combined-model-0-792/5-folds-infer-combined-model-0-792.ipynb)
- [votes_06_rhtsingh-chaii-qa-5-fold-xlmroberta-torch-infer](notebooks/votes_06_rhtsingh-chaii-qa-5-fold-xlmroberta-torch-infer/chaii-qa-5-fold-xlmroberta-torch-infer.ipynb)
- [votes_07_abhishek-hello-friends-chaii-pi-lo](notebooks/votes_07_abhishek-hello-friends-chaii-pi-lo/hello-friends-chaii-pi-lo.ipynb)
- [votes_08_deeplearning10-chaii-1-starter-notebook](notebooks/votes_08_deeplearning10-chaii-1-starter-notebook/chaii-1-starter-notebook.ipynb)
- [votes_09_jillanisofttech-chaii-pe-lo-g-with-acc-0-792](notebooks/votes_09_jillanisofttech-chaii-pe-lo-g-with-acc-0-792/chaii-pe-lo-g-with-acc-0-792.ipynb)
- [votes_10_nbroad-chaii-qa-torch-5-fold-with-post-processing-765](notebooks/votes_10_nbroad-chaii-qa-torch-5-fold-with-post-processing-765/chaii-qa-torch-5-fold-with-post-processing-765.ipynb)

The community's top notebooks primarily focus on multilingual question-answering baselines, inference pipelines, and logit-level ensembling for the ChAII competition. They heavily leverage XLM-RoBERTa and mBERT architectures, emphasizing sliding-window tokenization for long contexts and language-specific post-processing over complex feature engineering. Educational guides on text representations and low-level PyTorch training loops also provide foundational insights into transformer fine-tuning and optimization constraints.
