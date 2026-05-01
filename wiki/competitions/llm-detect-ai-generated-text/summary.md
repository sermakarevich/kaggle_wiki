# LLM - Detect AI Generated Text (2023)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** ai_text_detection · **Prize:** $110,000 · **Teams:** 4,358

The competition required classifying text to distinguish between human-written and AI-generated content. Winning solutions focused on creating highly diverse, complex training data by mixing outputs from multiple LLMs and employing advanced domain adaptation techniques, often fine-tuning models like DeBERTa or Mistral. The most critical technical insight was the necessity of robust, rank-based ensembling of heterogeneous models combined with careful management of test-set dependencies to maximize generalization and mitigate data leakage.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [ai_text_detection](../../by_domain/ai_text_detection.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_21](solutions/rank_21/solution.md)
- [rank_xx_452362](solutions/rank_xx_452362/solution.md)
- [rank_xx_465156](solutions/rank_xx_465156/solution.md)
- [rank_xx_465882](solutions/rank_xx_465882/solution.md)

This competition focused on distinguishing AI-generated text from human-written essays, with top solutions achieving high scores through extensive synthetic data generation and domain adaptation strategies. Winning approaches universally prioritized creating diverse, complex training datamixes using multiple LLMs and augmentations, often fine-tuning DeBERTa or Mistral models on these curated datasets. Final submissions heavily relied on rank-based ensembling of heterogeneous models and iterative test-set utilization to bridge distribution gaps and maximize robustness.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_awsaf49-detect-fake-text-kerasnlp-tf-torch-jax-train](notebooks/votes_01_awsaf49-detect-fake-text-kerasnlp-tf-torch-jax-train/detect-fake-text-kerasnlp-tf-torch-jax-train.ipynb)
- [votes_02_batprem-llm-daigt-analyse-edge-cases](notebooks/votes_02_batprem-llm-daigt-analyse-edge-cases/llm-daigt-analyse-edge-cases.ipynb)
- [votes_03_ryanholbrook-detect-llm-text-efficiency-lb](notebooks/votes_03_ryanholbrook-detect-llm-text-efficiency-lb/detect-llm-text-efficiency-lb.ipynb)
- [votes_04_hubert101-0-960-phrases-are-keys](notebooks/votes_04_hubert101-0-960-phrases-are-keys/0-960-phrases-are-keys.ipynb)
- [votes_05_datafan07-train-your-own-tokenizer](notebooks/votes_05_datafan07-train-your-own-tokenizer/train-your-own-tokenizer.ipynb)
- [votes_06_batprem-llm-daigt-excluded-prompts](notebooks/votes_06_batprem-llm-daigt-excluded-prompts/llm-daigt-excluded-prompts.ipynb)
- [votes_07_mfmfmf3-clean-code-detect-ai-generated](notebooks/votes_07_mfmfmf3-clean-code-detect-ai-generated/clean-code-detect-ai-generated.ipynb)
- [votes_08_thedrcat-detectai-transformers-baseline](notebooks/votes_08_thedrcat-detectai-transformers-baseline/detectai-transformers-baseline.ipynb)
- [votes_09_yongsukprasertsuk-llm-daigtext-0-961](notebooks/votes_09_yongsukprasertsuk-llm-daigtext-0-961/llm-daigtext-0-961.ipynb)
- [votes_10_batprem-llm-daigt-cv-0-9983-lb-0-960](notebooks/votes_10_batprem-llm-daigt-cv-0-9983-lb-0-960/llm-daigt-cv-0-9983-lb-0-960.ipynb)

The top-voted notebooks focus on lightweight, highly efficient pipelines for detecting AI-generated text, heavily emphasizing custom BPE tokenizers trained on the test set and TF-IDF n-gram features. They predominantly utilize weighted soft-voting ensembles of classical machine learning models (CatBoost, LightGBM, SGD, Naive Bayes) alongside transformer baselines like DeBERTa. Key community themes include mitigating data leakage, handling test-set-dependent preprocessing, and optimizing inference efficiency over heavy pre-trained architectures.
