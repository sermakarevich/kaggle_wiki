#  Eedi - Mining Misconceptions in Mathematics (2024)

**Modality:** text · **Task:** classification · **Metric:** map · **Domain:** education · **Prize:** $55,000 · **Teams:** 1,446

The Eedi competition required classifying mathematical misconceptions from multiple-choice text by diagnosing student errors. Winning solutions utilized staged retrieval and reranking pipelines powered by fine-tuned large language models and synthetic data generation to maximize generalization. The most critical technical insight involved combining efficient LLM inference techniques, such as quantization and vLLM, with multi-stage retrieval to stabilize complex reasoning and prevent hallucination.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [education](../../by_domain/education.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_xx_534317](solutions/rank_xx_534317/solution.md)
- [rank_xx_543519](solutions/rank_xx_543519/solution.md)

This competition focused on diagnosing mathematical misconceptions from multiple-choice questions, with winning approaches heavily relying on staged retrieval and reranking pipelines powered by large language models. Success was driven by generating high-quality synthetic data to address unseen misconceptions, fine-tuning tiered Qwen2.5 models with distilled reasoning, and implementing robust validation strategies that align with private test distributions. Top solutions consistently combined iterative negative mining, quantization-aware calibration, and sophisticated ensembling techniques to maximize recall and generalization.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_anhvth226-eedi-11-21-14b](notebooks/votes_01_anhvth226-eedi-11-21-14b/eedi-11-21-14b.ipynb)
- [votes_02_jagatkiran-qwen14b-retrieval-qwen32b-logits-processor-zoo](notebooks/votes_02_jagatkiran-qwen14b-retrieval-qwen32b-logits-processor-zoo/qwen14b-retrieval-qwen32b-logits-processor-zoo.ipynb)
- [votes_03_takanashihumbert-eedi-qwen-2-5-32b-awq-two-time-retrieval](notebooks/votes_03_takanashihumbert-eedi-qwen-2-5-32b-awq-two-time-retrieval/eedi-qwen-2-5-32b-awq-two-time-retrieval.ipynb)
- [votes_04_aerdem4-eedi-qwen32b-vllm-with-logits-processor-zoo](notebooks/votes_04_aerdem4-eedi-qwen32b-vllm-with-logits-processor-zoo/eedi-qwen32b-vllm-with-logits-processor-zoo.ipynb)
- [votes_05_sinchir0-fine-tuning-bge-train](notebooks/votes_05_sinchir0-fine-tuning-bge-train/fine-tuning-bge-train.ipynb)
- [votes_06_sayoulala-use-llm-embedding-recall-infer](notebooks/votes_06_sayoulala-use-llm-embedding-recall-infer/use-llm-embedding-recall-infer.ipynb)
- [votes_07_songqizhou-eedi-qwen-2-5-32b-awq-two-time-retrieval-0-368](notebooks/votes_07_songqizhou-eedi-qwen-2-5-32b-awq-two-time-retrieval-0-368/eedi-qwen-2-5-32b-awq-two-time-retrieval-0-368.ipynb)
- [votes_08_minhnguyendichnhat-infer-bge-synthetic-data](notebooks/votes_08_minhnguyendichnhat-infer-bge-synthetic-data/infer-bge-synthetic-data.ipynb)
- [votes_09_takaito-eedi-copy-fine-tuning-bge-infer-single-model](notebooks/votes_09_takaito-eedi-copy-fine-tuning-bge-infer-single-model/eedi-copy-fine-tuning-bge-infer-single-model.ipynb)
- [votes_10_sinchir0-fine-tuning-bge-infer](notebooks/votes_10_sinchir0-fine-tuning-bge-infer/fine-tuning-bge-infer.ipynb)

The community's top-voted notebooks focus on retrieval-augmented inference pipelines for the EEDI competition, leveraging quantized LLMs (Qwen, Mistral, Llama) and fine-tuned embedding models (BGE, SFR) to match student answers to mathematical misconceptions via dense vector similarity. Authors heavily emphasize efficient GPU inference techniques (AWQ quantization, vLLM), constrained decoding/logits processing, and iterative two-stage retrieval to stabilize LLM reasoning and prevent hallucination in structured multiple-choice prediction. A single training-focused notebook demonstrates automated triplet generation and fine-tuning of embedding models using Triplet Loss to improve semantic matching.
