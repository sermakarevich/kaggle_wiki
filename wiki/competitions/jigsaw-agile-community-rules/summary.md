# Jigsaw - Agile Community Rules Classification (2025)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** social_networks · **Prize:** $100,000 · **Teams:** 2,445

This competition required binary classification of Reddit comments to determine rule violations within a social network context. Winning solutions utilized instruction-tuned LLMs and embedding models, requiring aggressive data cleaning and test-time training (TTT) to adapt to hidden test distributions. The most critical technical insight was the robust performance achieved by blending heterogeneous model families and stabilizing predictions through sophisticated rank-normalized ensembling.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [social_networks](../../by_domain/social_networks.md) · [2025](../../by_year/2025.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_120](solutions/rank_120/solution.md)
- [rank_18](solutions/rank_18/solution.md)

This competition focused on binary rule-violation classification for Reddit comments, where winning approaches heavily favored instruction-tuned LLMs, embedding models, and lightweight classifiers fine-tuned via parameter-efficient methods. Top solutions converged on aggressive data cleaning (subreddit removal, exact/near-deduplication), test-time training (TTT) or pseudo-labeling to adapt to hidden test distributions, and sophisticated rank-normalized ensembling to stabilize calibration across heterogeneous model families.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_kishanvavdara-test-on-testdataset-qwenemdding-llama-lr](notebooks/votes_01_kishanvavdara-test-on-testdataset-qwenemdding-llama-lr/test-on-testdataset-qwenemdding-llama-lr.ipynb)
- [votes_02_fuumin621-qwen2-5-lora-finetune-baseline-inference](notebooks/votes_02_fuumin621-qwen2-5-lora-finetune-baseline-inference/qwen2-5-lora-finetune-baseline-inference.ipynb)
- [votes_03_sorenj-batch-gemma3-sample-rules-classification](notebooks/votes_03_sorenj-batch-gemma3-sample-rules-classification/batch-gemma3-sample-rules-classification.ipynb)
- [votes_04_itahiro-deberta-large-2epochs-1hr](notebooks/votes_04_itahiro-deberta-large-2epochs-1hr/deberta-large-2epochs-1hr.ipynb)
- [votes_05_fuumin621-qwen2-5-lora-finetune-baseline-training](notebooks/votes_05_fuumin621-qwen2-5-lora-finetune-baseline-training/qwen2-5-lora-finetune-baseline-training.ipynb)
- [votes_06_maverickss26-jigsaw-fine-tuned-solution-v1](notebooks/votes_06_maverickss26-jigsaw-fine-tuned-solution-v1/jigsaw-fine-tuned-solution-v1.ipynb)
- [votes_07_wasupandceacar-jigsaw-pseudo-training-llama-3-2-3b-instruct](notebooks/votes_07_wasupandceacar-jigsaw-pseudo-training-llama-3-2-3b-instruct/jigsaw-pseudo-training-llama-3-2-3b-instruct.ipynb)
- [votes_08_hiranorm-offline-install-vllm-0-10-0-i-qwenemdding-llama](notebooks/votes_08_hiranorm-offline-install-vllm-0-10-0-i-qwenemdding-llama/offline-install-vllm-0-10-0-i-qwenemdding-llama.ipynb)
- [votes_09_bibanh-qptq-awq-qwen2-5-32b-qwen3-embedding](notebooks/votes_09_bibanh-qptq-awq-qwen2-5-32b-qwen3-embedding/qptq-awq-qwen2-5-32b-qwen3-embedding.ipynb)
- [votes_10_neibyr-30-min-just-use-semantic-search-qwen3-emb-0-6b](notebooks/votes_10_neibyr-30-min-just-use-semantic-search-qwen3-emb-0-6b/30-min-just-use-semantic-search-qwen3-emb-0-6b.ipynb)

The community's top-voted notebooks primarily focus on LLM-based binary classification for subreddit rule enforcement, leveraging few-shot prompting, LoRA fine-tuning, and semantic search as core techniques. Authors extensively experiment with quantized large models (Qwen2.5, Qwen3, Gemma, Llama) and traditional transformers (DeBERTa, DistilRoBERTa), emphasizing constrained decoding via logits processors and rank-based ensembling to mitigate model bias. The collective work spans training baselines, test-time adaptation, and efficient inference pipelines, demonstrating that blending heterogeneous generation and embedding models yields the most robust submissions.
